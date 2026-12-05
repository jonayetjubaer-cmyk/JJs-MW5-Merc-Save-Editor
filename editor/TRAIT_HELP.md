# Contributing trait descriptions

The pilot trait browser shows readable names by default. **Show asset IDs**
reveals the exact identity when names overlap. Selection always returns that
identity, even if two rows have identical display names. Search accepts both
names and IDs. Hover help and the selected-row description explain known traits.

`trait_help.json` is a small, editable data file. The initial descriptions
summarise factual observations in the older
[community reference supplied by xCav8r](https://docs.google.com/spreadsheets/d/1X9K0V2EaCKTVbW_ld-XlYgh-imMhN_pplbK9xYmy5so/edit#gid=0).
They are labelled **Community reference** in the UI and have not been verified
against every current game or mod version. Missing entries say that no
description is available; the editor does not infer an effect from an asset ID.
Descriptions currently remain in the language supplied by their source.

To contribute, identify the exact asset using **Show asset IDs** and add a row:

```json
{
  "schema": 1,
  "sources": {
    "your-source": {"title": "Reference", "url": "https://example.com", "note": "Game/mod version tested"}
  },
  "traits": {
    "Example_PilotTrait": {
      "description": "Describe the effect and conditions, with verified amounts if known.",
      "source": "your-source"
    }
  }
}
```

Keep existing entries when adding to the bundled file. A catalog author can put
an optional `trait_help.json` beside the other external Scarab catalogs, or
include `description` directly in the relevant `pilot_traits` entry in
`trait_catalog.json(.gz)`. An active catalog's description takes precedence over
community notes. These descriptions affect presentation only, never save data.
