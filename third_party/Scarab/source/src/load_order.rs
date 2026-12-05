//! Jonaex patch for Scarab #7: accept integral JSON decimals without rounding.
// Copyright (c) 2026 Jonaex LTD. Distributed under the MIT license in ../LICENSE.
use serde::{Deserialize, Deserializer, de::Error};
use serde_json::value::RawValue;

pub(crate) fn deserialize_optional<'de, D>(deserializer: D) -> Result<Option<i32>, D::Error>
where
    D: Deserializer<'de>,
{
    let raw = Option::<Box<RawValue>>::deserialize(deserializer)?;
    raw.map(|value| {
        exact_i32(value.get()).ok_or_else(|| {
            D::Error::custom("defaultLoadOrder must be an integer-valued JSON number between -2147483648 and 2147483647")
        })
    })
    .transpose()
}

/// Parse the decimal spelling, rather than an f64 which could round a fraction
/// onto an integer. RawValue has already validated JSON syntax; strings, bools,
/// arrays and objects fail the digit check below.
fn exact_i32(raw: &str) -> Option<i32> {
    let raw = raw.trim();
    let (mantissa, exponent) = raw.split_once(['e', 'E']).unwrap_or((raw, "0"));
    let negative = mantissa.starts_with('-');
    let magnitude = mantissa.strip_prefix('-').unwrap_or(mantissa);
    let (whole, fraction) = magnitude.split_once('.').unwrap_or((magnitude, ""));
    let digits = format!("{whole}{fraction}");
    if digits.is_empty() || !digits.bytes().all(|byte| byte.is_ascii_digit()) {
        return None;
    }
    let significant = digits.trim_start_matches('0');
    if significant.is_empty() {
        return Some(0);
    }
    let exponent = exponent.parse::<i64>().ok()?;
    let scale = exponent.checked_sub(i64::try_from(fraction.len()).ok()?)?;
    let integer_digits = if scale < 0 {
        let drop = usize::try_from(scale.unsigned_abs()).ok()?;
        let keep = significant.len().checked_sub(drop)?;
        if !significant[keep..].bytes().all(|byte| byte == b'0') {
            return None;
        }
        significant[..keep].to_owned()
    } else {
        let zeros = usize::try_from(scale).ok()?;
        if significant.len().checked_add(zeros)? > 10 {
            return None;
        }
        format!("{significant}{}", "0".repeat(zeros))
    };
    if integer_digits.len() > 10 {
        return None;
    }
    let value = integer_digits.parse::<i64>().ok()?;
    i32::try_from(if negative { -value } else { value }).ok()
}

#[cfg(test)]
mod tests {
    use super::*;

    #[derive(Deserialize)]
    struct Metadata {
        #[serde(rename = "defaultLoadOrder", default, deserialize_with = "deserialize_optional")]
        load_order: Option<i32>,
    }

    fn read(value: &str) -> Result<Metadata, serde_json::Error> {
        serde_json::from_str(&format!(r#"{{"defaultLoadOrder":{value}}}"#))
    }

    #[test]
    fn accepts_integers_integral_decimals_and_exponents() {
        for (input, expected) in [
            ("36", 36), ("36.0", 36), ("32.0", 32), ("36.000", 36),
            ("3.6e1", 36), ("360e-1", 36), ("36e+0", 36),
            ("-36.0", -36), ("0.0", 0), ("-0.0", 0), ("0e10000", 0),
            ("2147483647", i32::MAX), ("2147483647.0", i32::MAX),
            ("-2147483648", i32::MIN), ("-2147483648.0", i32::MIN),
        ] {
            assert_eq!(read(input).unwrap().load_order, Some(expected), "{input}");
        }
    }

    #[test]
    fn rejects_fractions_even_if_f64_would_round_them_to_an_integer() {
        for input in ["36.5", "-36.5", "3.6", "36e-1", "1e-10000",
                      "36.000000000000000000000000000000001",
                      "2147483647.0000000000000001"] {
            assert!(read(input).is_err(), "accepted fraction {input}");
        }
    }

    #[test]
    fn rejects_overflow_and_non_numeric_types() {
        for input in ["2147483648", "2147483648.0", "-2147483649.0",
                      "1e10000", "1e9223372036854775808", "18446744073709551615",
                      r#""36.0""#, "true", "false", "[]", "{}"] {
            assert!(read(input).is_err(), "accepted {input}");
        }
    }

    #[test]
    fn missing_and_null_retain_existing_optional_semantics() {
        assert_eq!(read("null").unwrap().load_order, None);
        assert_eq!(serde_json::from_str::<Metadata>("{}").unwrap().load_order, None);
    }
}
