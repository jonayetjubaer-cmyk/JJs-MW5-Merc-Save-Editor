"""MW5 Mercs pilot / mech trait catalog (loader).

The trait data lives in `trait_catalog.json.gz` (Scarab's format). This module
loads it through catalog_source -- from an active external Scarab folder if one
is configured (mod support, issue #18), otherwise the built-in bundle -- and
exposes it for the Add-Trait dropdowns.

Pilot traits use MWPilotTraitDataAsset; mech traits use MWMechTraitDataAsset.
Both are added by asset name only, so this catalog needs no type column. The
dropdowns merge these with the traits a loaded save already references, and any
trait can still be typed in by asset name.
"""
import catalog_source
from i18n import tr as _

_d = catalog_source.load_catalog("trait_catalog") or {}

PILOT_TRAITS = [(x["asset_name"],
                 "Oblique Artilleryman" if x["asset_name"] == "ObliqueArtilleryman_PilotTrait"
                 and x["friendly_label"].endswith("_Name") else x["friendly_label"])
                for x in _d.get("pilot_traits", [])]
MECH_TRAITS = [(x["asset_name"], x["friendly_label"]) for x in _d.get("mech_traits", [])]

_SEP = " -- "
_HELP = catalog_source.load_catalog("trait_help") or {}
_LABELS = dict(MECH_TRAITS + PILOT_TRAITS)
_DETAILS = {x["asset_name"]: x for x in _d.get("pilot_traits", [])
            if isinstance(x.get("description"), str) and x["description"].strip()}


def friendly_name(asset: str) -> str:
    return _LABELS.get(asset) or asset


def choice_label(value: str) -> str:
    """Hide the technical suffix without using the label as the asset identity."""
    return friendly_name(resolve(value))


def help_text(value: str) -> str:
    asset = resolve(value)
    title = friendly_name(asset)
    # Newer external catalogs can supply mod-specific descriptions directly.
    if asset in _DETAILS:
        row = _DETAILS[asset]
        return f"{title}\n\n{row['description']}\n\n" + _('Description from the active catalog.')
    row = _HELP.get("traits", {}).get(asset, {})
    if isinstance(row, dict) and isinstance(row.get("description"), str):
        note = _('Community reference; older notes may differ from your game or mods.')
        return f"{title}\n\n{row['description']}\n\n{note}"
    return f"{title}\n\n" + _('No description available for this trait yet. Community contributions are welcome.')


def display(asset: str, label: str | None = None) -> str:
    """Dropdown display string: 'Friendly Label -- Asset' when known."""
    return f"{label}{_SEP}{asset}" if label else asset


def dropdown_values(save_names, catalog) -> list[str]:
    """Merge save and catalog traits into a friendly-first dropdown.

    Cataloged traits sort by their friendly labels. Unknown save-harvested
    assets remain selectable and sort alphabetically after labeled traits.
    """
    labels = dict(catalog)
    names = set(save_names) | set(labels)
    labeled = sorted(
        ((labels[n].casefold(), n.casefold(), display(n, labels[n]))
         for n in names if labels.get(n)),
    )
    unlabeled = sorted(
        ((n.casefold(), n) for n in names if not labels.get(n)),
    )
    return [value for _label, _asset, value in labeled] + [
        value for _asset, value in unlabeled
    ]


def resolve(text: str) -> str:
    """A dropdown display string (or raw typed name) -> bare asset name."""
    return text.rsplit(_SEP, 1)[-1].strip()
