# Changes from upstream v1.9.8

Base: `FiendishDrWu/Scarab@d230c158a0ddedc573f1a4fd894778b2299ffca9` (MIT).

Local version: **1.9.8-jonaex.1**, maintained by Jonaex LTD.

- `src/lib.rs`: apply an optional custom deserializer to `defaultLoadOrder`.
- `src/load_order.rs`: accept decimal and exponent notation only when the exact
  mathematical value is an integer in the i32 range. JSON `36`, `36.0`, `32.0`
  and `3.6e1` are accepted. Fractions, overflow, strings, booleans, arrays and
  objects are rejected. Missing/null fields retain the upstream missing-value
  behaviour. No rounding or truncation and no changes to source precedence.
- `Cargo.toml`: enable serde_json's `raw_value` feature so conversion can inspect
  the original number spelling without an intermediate f64. No new dependency
  packages or updated dependency versions; the lockfile changes only Scarab's
  own package version.
- Package/build metadata distinguishes this locally compiled, unsigned
  derivative from the upstream signed release. Upstream copyright is retained.
- Four Rust tests cover 35 input cases, including i32 limits and fractions too
  small for f64 to preserve. The save-editor repository adds actual CLI and
  wrapper tests for manual/Workshop metadata, sorting and catalog preservation.

Game files and mod metadata are never rewritten to work around the error.
