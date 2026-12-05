<p align="center">
  <img src="assets/logo.png" alt="JJ's MW5 Merc Save Editor" width="180">
</p>

<h1 align="center">JJ's MW5 Merc Save Editor</h1>

<p align="center">
  A free save editor for <b>MechWarrior 5: Mercenaries</b> — edit your mechs,
  pilots, inventory, C-Bills and faction standings in a simple Windows app.
</p>

---

Maintained and published by **Jonaex LTD**.

## Download

**[Download the latest version from the Releases page](../../releases/latest)**

Extract the full ZIP and run `JJsaveEditor.exe` from the extracted folder.
No installer or Python is required.

---

## What you can edit

- **Mechs** — add any chassis (full vanilla + DLC roster), swap a mech's chassis,
  repair armor (single or *all* mechs at once), or remove mechs.
- **Pilots** — edit callsign, name, salary, and all skill XP; add or remove
  **traits**; change a pilot's **portrait and voice** (with a male/female filter)
  or copy a whole **persona** (portrait, voice, name, bio) from a scripted
  character; add brand-new pilots or remove them. Arrange the saved roster with
  **Move Up / Down / Top / Bottom**, keeping player/commander slots fixed.
- **Inventory** — add weapons, equipment, and ammo (with searchable lists), set
  counts, or remove items. Use **Add ammo with weapon** to add matching bins.
- **C-Bills** — set your money to anything (one-click max).
- **Factions** — edit saved faction standings and company reputation. Editing
  the ComStar row adds a standing entry when one is missing.
- **Progress** — edit Arena Fame, Rival Intel, and rival encounters. The
  experimental quest log shows in-game objective titles and can move saved
  objectives between Active and Completed. Test quest changes on a Save As copy.
- **Cantina (experimental)** — edit points/tiers for all five built-in career
  paths, including not-started paths, and unlock their corresponding mech
  upgrades. **Sync upgrade unlocks** repairs missing rewards from earlier edits
  without changing points. Existing upgrades are kept when lowering points;
  jobs, offers and campaign unlocks are preserved. Use Save As on a test copy:
  in-game upgrade availability and job progression still need confirmation.

---

## Screenshots

| Mechs | Loadout editor (weapons · equipment · armor) |
|:---:|:---:|
| ![Mechs tab](assets/screenshot-mechs.png) | ![Loadout editor](assets/screenshot-loadout.png) |
| **Pilots** | **Inventory** |
| ![Pilots tab](assets/screenshot-pilots.png) | ![Inventory tab](assets/screenshot-inventory.png) |
| **Factions** | **Set Hardpoints** |
| ![Factions tab](assets/screenshot-factions.png) | ![Set Hardpoints](assets/screenshot-sethardpoints.png) |

---

## How to use

1. **Back up your save first** (seriously — see below).
2. Open `JJsaveEditor.exe`.
3. Click **Open…** — it points straight at your MW5 saves folder
   (`%LOCALAPPDATA%\MW5Mercs\Saved\SaveGames`).
4. Edit what you like across the **Mechs / Pilots / Inventory / Factions /
   Work Orders** tabs.
   In **Pilots**, the move buttons change the saved roster order. Apply/Set any
   field edits before saving. The editor retains the new order after reloading;
   the game's deployment-screen order still needs confirmation.
5. Click **Save**, then load the save in-game.

---

## Languages

The editor interface supports the same six languages listed for MW5:
**English, French, German, Russian, Japanese, and Latin American Spanish**.
Choose your language in **Language (restart)**, save any pending edits, then
restart the editor. Your choice is remembered. On first launch, the editor uses
your Windows display language when supported, otherwise English.

Buttons, tabs, filters, editing dialogs and status messages are translated.
Asset names/IDs, pilot biographies from your save, and technical error details
remain as supplied by the game, catalogs or tools. Language selection changes
only the editor interface; it does not change the game's language or save format.

Translations are an initial, AI-assisted pass; native-speaker corrections are
welcome. See [the translation notes](editor/locales/README.md) to contribute.

---

## Please read — back up your saves

This tool edits your save files directly. **Always keep a backup** before editing.

- The editor creates a `.sav.bak` when opening a valid save and before replacing
  an existing Save As destination. It preserves an existing backup; keep your
  own copy too. The status bar reports if a backup cannot be created.
- Use at your own risk. Save editing is not supported by the game's developers.

---

## "Windows protected your PC" / antivirus / "malware" flag

Because this is a small indie tool that isn't code-signed (signing costs money),
Windows SmartScreen or your antivirus may warn you the first time you run it,
especially right after a new release. This is normal for tools like this and does
**not** mean there's anything wrong. To run it: click **More info**, then **Run anyway**.

**About virus detections like `Trojan:Script/Wacatac.B!ml` (or `W32.Malware.*`): these are
false positives.** The app is compiled with [Nuitka](https://nuitka.net/) into a native
binary, and every release is built in the open by GitHub Actions, so you can see exactly
what goes into it. A detection ending in `!ml` comes from a scanner's machine-learning
heuristic rather than a real signature match. New, unsigned, low-prevalence executables
set these heuristics off until they build up reputation, and `Wacatac.B!ml` is one of the
most commonly reported false positives against legitimate indie software.

To be sure and carry on:

- **Verify your download.** Every release lists the SHA-256 hashes of its `.zip` and
  `JJsaveEditor.exe` at the bottom of the [release notes](../../releases/latest). A genuine
  copy matches those. If your hash matches, it's the real release. If it doesn't, delete it
  and re-download from the official [Releases page](../../releases/latest) or Nexus, not a
  mirror.
- **Second-opinion scan.** Upload the file to [VirusTotal](https://www.virustotal.com/).
  A few heuristic engines flagging it while the rest come back clean is what a false
  positive looks like.
- **Allow it** in Windows Security under Virus & threat protection → Protection history →
  Allow / Restore, or add a folder exclusion.

> Maintainer note: report flagged builds to the
> [Microsoft false-positive portal](https://www.microsoft.com/en-us/wdsi/filesubmission) so
> Defender pushes a cloud correction for all users (submit the actual `JJsaveEditor.exe`;
> per-release SHA-256 hashes are auto-published in the release notes). Proper code signing is
> the durable fix; [SignPath](https://signpath.io/) offers free certificates for open-source
> projects, and [Azure Trusted Signing](https://learn.microsoft.com/azure/trusted-signing/)
> is a low-cost alternative that doesn't depend on project popularity.

---

## FAQ

**Does it work with all the DLC?**
Yes — the mech and item lists include vanilla + DLC content. The game safely
ignores anything from a DLC you don't own.

**Does it support modded items, mechs, or traits?**
Version 1.22.0 includes
[Scarab v1.9.8-jonaex.1](third_party/Scarab/README.md), a locally patched build
of FiendishDrWu's MIT-licensed catalog generator. It fixes integral decimal
load orders such as `36.0` in mod metadata (Scarab #7). Open **Catalogs...**,
select your MW5 game folder and click **Generate with Scarab** to scan enabled
mods. No separate Scarab download is needed in this build. Custom Scarab
executables and existing catalog folders are still supported.
The generated `.json.gz` catalogs load on the next editor launch. The normal
built-in catalogs remain active unless you explicitly generate or choose a
Scarab catalog folder.

**Can I edit Pilot Overhaul pilots?**
Pilot caps now accept 0–255, including saved caps above the vanilla limit of
10. **Fill caps to 10** raises lower caps and keeps higher ones. Values are
saved as supplied; the game and enabled mods determine their effect.

**What do the pilot traits mean?**
Browse shows friendly names, hover help and selected-trait descriptions. Use
**Show asset IDs** to distinguish traits with the same name. The initial help
uses an older community reference, marked in the UI; it may differ from your
current game or mods. [Description contributions are welcome](editor/TRAIT_HELP.md).

**What's the difference between an "exact" and "approximate" added mech?**
If you already own a mech of that chassis, Add Mech makes a perfect duplicate.
If you don't, a mech's true layout (engine, hardpoints, max armor) lives in the
*game's* files, not the save — so it can't be built perfectly. In that case you
get an **approximate** clone with its weapons stripped: open it in the Mech Lab
and refit it, and everything (including weapon groups) works correctly.

**My added mech's weapon groups won't stick / weapons won't fire.**
Two things: (1) In the Mech Lab's **Weapon Groups** tab, make sure each weapon is
assigned to a group (1–6) — unassigned weapons don't fire. (2) For an
*approximate* added mech, **strip and refit it** first; it ships with no weapons
so you start from a clean, correct loadout.

**Will this corrupt my save?**
It's built around a lossless save format — saving without making changes produces
a byte-for-byte identical file. Still: **keep a backup.**

---

## Build / run from source

The editor is pure Python + Tkinter (Tkinter ships with Python on Windows), so
there are no dependencies to run it from source:

```bash
python editor/gui.py
```

To include the verified Scarab backend when running from source, first run
`python tools/bundle_scarab.py`. Build and attribution details are in
[third_party/Scarab/README.md](third_party/Scarab/README.md).

To rebuild the standalone EXE, install [Nuitka](https://nuitka.net/) (it will offer to
download a C compiler on first run):

```bash
pip install nuitka
python -m nuitka --standalone --enable-plugin=tk-inter \
  --windows-console-mode=disable \
  --windows-icon-from-ico=editor/app_icon.ico \
  --include-data-files=editor/app_icon.ico=app_icon.ico \
  --include-data-files=editor/app_icon.png=app_icon.png \
  --assume-yes-for-downloads \
  --output-dir=build_out --output-filename=JJsaveEditor.exe \
  editor/gui.py
```

This produces a `JJsaveEditor` folder; run `JJsaveEditor.exe` inside it. The released
builds are produced exactly this way by `.github/workflows/release.yml`. The project moved
from PyInstaller to Nuitka because PyInstaller's self-extracting launcher tripped more
antivirus false positives.

### Project layout

| Path | What it is |
|---|---|
| `editor/ue_property.py` | Generic, lossless Unreal Engine tagged-property reader/writer |
| `editor/savefile.py` | High-level save API (`SaveFile`, `Mech`, `Pilot`, inventory, factions) |
| `editor/gui.py` | The Tkinter GUI |
| `editor/mech_catalog.py` / `item_catalog.py` | Chassis + item asset-name catalogs |
| `editor/inject_mech.py` | Standalone CLI proof-of-concept for adding a mech |
| `editor/test_roundtrip.py` | Round-trip validation harness |
| `tools/diff_saves.py` | Binary diff helper used while reverse-engineering |
| `notes/format_notes.md` | Reverse-engineered save format notes (the two big gotchas live here) |

## Contributing

PRs and issues welcome! Good first contributions:

- **More mech / weapon / equipment asset names** — the catalogs are seeded from
  real save data + community lists but aren't exhaustive.
- **A "Mech Cold Storage" tab** (stored/mothballed mechs).
- **Per-chassis max armor values** so added/swapped mechs spawn fully armored
  instead of needing an in-game refit.

The golden rule of this codebase: **a no-op save must stay byte-for-byte
identical to the original.** `editor/test_roundtrip.py` and the model sweep in
`notes/format_notes.md` are how that's validated — please keep it lossless.

## Acknowledgments

Huge thanks to everyone who has tested the editor and filed reports — this tool is
better because of you:

- **FiendishDrWu** — contributed the game's full asset list and clean-room save-format
  notes (cold storage, campaign date, DLC tables) in [issue #2](../../issues/2), the stock
  mech data in [issue #6](../../issues/6), and the updated item catalog in
  [issue #9](../../issues/9) — which drove the expanded catalogs and the Add Mech cleanup.
- **TimeDiver0** — reported the hidden equipment-slot options ([issue #5](../../issues/5))
  and the AMS hardpoint editing and per-group chain-fire work ([issue #7](../../issues/7)).
- **eXFDA** — reported the missing DLC and Clan chassis in the Add Mech list
  ([issue #8](../../issues/8)).
- **Volt-Ampere** — reported cold-storage mechs being left out of export/import
  ([issue #10](../../issues/10)).
- **DallasSukerkin** — reported the Add Mech and AMS issues fixed in v1.11.2.
- Everyone on Nexus and GitHub who has filed reports and suggestions.

## Changelog

**v1.19.1**
- **Cantina fix (#43):** edit not-started paths; points/tier changes now also
  write the separate mech-upgrade unlock list. Max all includes the 50 stock
  career rewards; Sync upgrade unlocks repairs saves edited with older releases.
- Preserves existing/mod upgrades and jobs. Verified against the reporter's save
  and 15 other real saves; in-game confirmation remains outstanding.

**v1.19.0**
- **Pilot appearance:** searchable portrait/voice pickers, editable biography,
  and persona templates, contributed by altNightHawk in PR #41.
- **Saved pilot order:** Move Up/Down/Top/Bottom while keeping player slots fixed
  and pending edits on the selected pilot (#42). Deployment-screen behaviour
  still needs in-game confirmation.
- **Pending edits:** Apply and persona changes preserve unrelated typed fields.

**v1.18.2**
- **Searchable pickers:** pilot traits and inventory items use Browse windows
  with filtering and scrollbars. Faction dialogs belong to the editor and target
  the double-clicked row.
- **Backups and safer saves:** a `.sav.bak` is created on Open, existing Save As
  destinations are backed up, and saves are written atomically.
- **Stability:** background results stay on Tk's main thread; scrolling stays
  within its window. Callback errors are logged locally for diagnosis.
- **Experimental Cantina progress:** edit existing path points/tiers or max
  existing built-in paths. Jobs, offers, reward claims and campaign unlocks stay
  unchanged. In-game behaviour is unverified; use Save As on a test copy.

**v1.18.1**
- **Pilot editing fixes:** Apply keeps the selected pilot and preserves unchanged
  localized/formatted names. Invalid input is validated before any edits.
- **Scrollable pilot form:** trait controls remain reachable in smaller windows
  and at higher display scaling.

**v1.18.0**
- **DLC9 — Ashes & Ascension and free update:** refreshed mech, weapon,
  equipment, ammo, trait, and stock-loadout catalogs from game assets. Includes
  639 mech variants, 1,085 inventory items, and 241 traits.
- **A–Z / Z–A sorting:** explicit sort dropdowns beside the mech and inventory
  filters; mech Save order and inventory column sorting are also available.

**v1.17.4**
- **Missing inventory recovery** - saves that omit an empty weapon or equipment
  inventory now open normally, and adding an item safely rebuilds the missing
  framework. Unreadable non-empty inventory data is left untouched. Older
  exports can also import items without a saved donor template. (issue #35,
  PR #36, TheSwedishNash)

**v1.17.3**
- **Safer mech storage** - added mechs reuse vacant active-bay slots and removed
  mechs vacate their slots without continually growing the save's storage array.
- **Correct ownership filtering** - sold buyback mechs no longer appear in the
  owned roster or exports, and legacy imports skip market/buyback wrappers.
- **Correct names for added mechs** - exact clones and stock rebuilds use the
  target variant's stock name instead of inheriting the donor's custom name.
  (issue #32, PR #33, FiendishDrWu)

**v1.17.2**
- **Friendlier trait dropdowns** - pilot and mech trait pickers now show friendly
  names first, expand for long stock or mod-added entries, and place unlabeled
  assets at the bottom in alphabetical order. (issue #27)
- **Correct left/right arm grouping** - arm hardpoints are separated by side and
  keep their detailed mount regions; melee and actuator mounts have dedicated
  hand panels. (issue #29, PR #30, FiendishDrWu)
- **Scarab catalog refresh** - adds the missing Clan Endo Steel and Ferro-Fibrous
  Armor entries and corrects several Clan chassis and hero-name records.
  (issue #26, PR #28, FiendishDrWu)

**v1.17.1**
- **Empty inventory import** - new exports include safe weapon/equipment donor
  structures, so they can be imported into saves with no inventory entries. (issue #21)
- **Pilot transfer fix** - imported commanders become regular pilots instead of
  creating duplicate protected `Player1` records. (issue #17)
- **Readable loadout dropdowns** - longer stock and mod-added item names now fit in
  expanded loadout pickers. (issue #22)
- **Duncan's Warhammer display fix restored** - both campaign asset names resolve to
  Warhammer, 70t, Heavy without appearing in Add Mech. (issue #24)

**v1.17.0**
- **Experimental mod catalogs through Scarab** - the new **Catalogs...** dialog
  can quietly generate catalogs for enabled mods using Scarab v1.7.4 or newer.
  Scarab remains a separate, optional download. (issue #18)
- **Armor semantics fixed** - current, installed, and MDA chassis maximum armor
  are now shown separately; repair and validation use the installed allocation.
  (PR #19, FiendishDrWu)
- **Campaign date editing** - edit the current campaign date directly while the
  editor updates elapsed campaign days correctly. (PR #20, FiendishDrWu)

**v1.16.1**
- **Catalog refresh + fixes** (FiendishDrWu): Bullshark corrected from Berserker to 95t
  Assault, and the KGC-001's large pulse laser moved to its correct EH3 hardpoint.

**v1.16.0**
- **Full trait catalog** — the Add-Trait dropdowns now list all 224 pilot/mech traits
  (167 pilot + 57 mech) with friendly names, not just the ones your save had seen. Mod
  traits your save references still merge in. (issue #15, data by FiendishDrWu)

**v1.15.2**
- **Fix: added mechs now come out at the correct tonnage.** Stock-built adds weren't
  applying the chassis's stock rear armor (a location-key mismatch), so they kept the
  donor's rear armor and came out slightly under/over weight. Now fixed. (issues #12, #14)

**v1.15.1**
- **Update notifications** — checks GitHub for a newer release on startup and shows a
  dismissible banner with GitHub/Nexus download links; plus a **Check for Updates** button.
  Background, silent when offline, no telemetry.

**v1.15.0**
- **Dark mode** — Theme selector (System / Light / Dark) in the toolbar; System follows
  the Windows theme and your choice is remembered.
- **Stock structure/armor type** shown on mech cards (Endo-Steel / Ferro-Fibrous, incl.
  Clan) when not Standard. Merged armor/structure type data for all 552 chassis from
  FiendishDrWu. (issue #12)

**v1.14.10**
- **Fix:** an exact-copy added mech no longer inherits a damaged donor's
  under-repair look — the repair step now restores internal structure too, so the
  copy always arrives fully patched up. (issue #13)

**v1.14.9**
- **Fix:** Duncan Fisher's hero Warhammer now shows its weight and class instead of
  `?t` / `?`. (issue #11)

**v1.14.8**
- **Fix:** cold-storage mechs are now included in `.mw5export` export/import. (issue #10)

**v1.14.7**
- **Updated item catalog** — DLC8 items, targeting computers, Clan Active Probe,
  X-Pulse lasers, Arrow IV, MRM and more. (issue #9)

**v1.14.6**
- **Mech list filter** — Show: All / Active Bay / Cold Storage on the Mechs tab.
- **Chain fire toggle** per fire group in Edit Loadout (on = chain fire, off =
  salvo); saved, restored, and included in exported loadouts. (issue #7)

**v1.14.5**
- **Fix:** AMS (Anti-Missile System) hardpoints are now editable in Edit Loadout —
  they previously showed nothing selectable. (issue #7)
- **Fix:** all DLC mechs now appear in the Add Mech list, including Chaos Reign and
  the Clan rebuilds (Ebon Jaguar, Kodiak, Incubus, Sunder, etc.) that an older
  catalog filter had dropped. (issue #8)

**v1.14.4**
- **Fix:** Edit Loadout now lists every equipment type in every equipment slot
  (jump jets, Active Probe, ECM, MASC, heat sinks, ammo, armor/structure upgrades).
  Slot-type filtering had been hiding gear like jump jets and Active Probes on
  modded mechs. (issue #5)

**v1.14.3**
- **Reset to Stock** — reset any mech to its chassis's factory-stock loadout (armor,
  weapons, weapon groups, equipment).
- **Export / Import Loadout** — save a single mech's loadout to a `.mw5loadout` file
  and apply it to another mech (best on the same chassis).

**v1.14.0**
- **Added mechs are now real stock variants.** Add a chassis you don't own and the
  editor builds it from the game's actual data — correct armor, structure, weapons,
  weapon groups, and equipment (heat sinks, the right jump-jet class, ammo, ECM) —
  instead of an approximate clone. Fixes the wrong armor, phantom jump jets, and
  wrong tonnage. Works for the active bay and cold storage, all 554 chassis. (Stock
  mech data contributed by **FiendishDrWu** in issue #6 — thank you!)
- More equipment types recognised: Beagle Active Probe and Targeting Computer.

**v1.13.1**
- **Fix:** Edit Loadout no longer hides hardpoints/equipment outside the 8 standard
  body locations (a 1.13.0 regression that hid weapons and fire groups on heavily
  modded mechs). Every hardpoint now shows, with non-standard ones grouped under
  "Other hardpoints".
- **New:** a **Body / List** view toggle in Edit Loadout — List shows every
  hardpoint in one dense column with inline fire groups, ideal for slot-heavy mechs.
- **Fix:** ECM (`MWECMDataAsset`) is now recognised in the equipment lists.

**v1.13.0**
- **Mechs tab redesigned as cards** — each mech shows a weight-class icon, name,
  tonnage, Active Bay / Cold Storage location, and a colour-coded class badge.
- **Edit Loadout is now a body-location layout** — weapons and equipment on a
  paper-doll of the mech (head, torsos, arms, legs) like the in-game Mech Lab, with
  fire groups in a table below. The dialog also scrolls now, so nothing gets cut off.

**v1.12.2**
- **Add Mech → choose Active Bay or Cold Storage.** Adding to Cold Storage always works,
  even when your active bay is full (which previously made added mechs vanish or throw an
  "invalid loadout" warning). You can move it to the bay in-game later.
- **Fix:** approximate added mechs (a chassis you don't own) no longer inherit the
  template mech's equipment, which had shown up as "invisible" jump jets eating tonnage.
  They now come through clean for you to refit.

**v1.12.1**
- Renamed the app executable to `JJsaveEditor.exe` (folder `JJsaveEditor`). No
  functional changes from v1.12.0.

**v1.12.0**
- **Active Bay vs Cold Storage** are now shown separately in the Mechs tab — a new
  **Location** column plus a count summary (e.g. *Active bay: 4 · Cold storage: 9*),
  with cold-storage mechs dimmed. Makes it clear where each mech lives, including
  ones the game moved to cold storage because the active bay was full. All mech
  actions work on cold-storage mechs too.

**v1.11.2**
- **Much bigger item lists** — the weapon/equipment/ammo catalogs now cover the
  game's full asset list (weapons go from ~70 to **712**, every tier variant),
  so far more gear is selectable in the Inventory and Loadout pickers without
  having to encounter it first. (Asset data contributed by **FiendishDrWu** in
  issue #2 — thank you!)
- **Fix: Add Mech** now only lists chassis the game actually has. The picker used
  to include 74 tabletop-only variants that aren't in MW5; adding one wrote a mech
  the game silently dropped on load (it "didn't appear"). Those are removed, and a
  mis-cased Kintaro (KTO-19b) is fixed. A mech that still won't appear is from a
  DLC you don't own. (Reported by **DallasSukerkin**.)
- **Fix: AMS** (Anti-Missile System) now shows up in the item lists — it's a
  weapon-type asset, so look for it under weapons. (Reported by **DallasSukerkin**.)
- **Fix:** mechs listed in a **market** no longer appear as your **owned** mechs.
  They share the same internal list as your bay but are now correctly filtered
  out by loadout type (cold-storage mechs too; a proper Cold Storage view is on
  the roadmap).

**v1.11.0**
- **Pilot traits** are now editable! The Pilots tab has a **Traits** panel — add a
  trait from a dropdown of every trait your save has encountered (or type an asset
  name), or remove one. No more save-scumming to roll the traits you want.
- **Mech traits (experimental).** The **Edit Loadout** dialog can add/remove
  Cantina-style mech quirks (e.g. *Faster Cooling*). This is best-effort and
  **untested in-game** — it's clearly labelled experimental in the app, so back up
  your save before relying on it.

**v1.10.0**
- Inventory quality-of-life: **filter/search box**, **click column headers to
  sort**, **multi-select rows** (shift/ctrl-click) to set count or remove in
  bulk, and **double-click an item** to set its count.

**v1.9.0**
- **Export / Import** — transfer mechs, pilots, inventory, C-Bills and faction
  standings *between saves*. Use **Export…** to write a portable `.mw5export`
  file from one save, then **Import…** to add it all into another (e.g. moving a
  career-mode lineup into a fresh campaign). Imported mechs/pilots get fresh IDs
  so they coexist with what's already there.

**v1.8.0**
- **Rare / DLC weapons & gear** now appear in the dropdowns. When a save loads,
  the editor harvests every weapon/equipment/ammo your save references (from
  markets, missions, enemy mechs, your own gear) and adds them to the Inventory
  and Loadout pickers — so anything you've encountered (Clan ER PPCs, pulse
  lasers, chem lasers, Inferno/Hotloaded ammo, etc.) is selectable, with
  guaranteed-valid names.

**v1.7.0**
- **Pilot skill caps** are now editable! Each skill in the Pilots tab has a
  **Cap (1–10)** field next to its XP, plus a **Max caps (10)** button — set a
  pilot to full potential, then train them up in-game. (Gunnery/Piloting don't
  use the cap system, so those fields are disabled.)

**v1.6.0**
- Builds and releases are now **automated via GitHub Actions** — a version tag
  compiles the Nuitka EXE and publishes it to the GitHub release (and Nexus).
  No functional changes from v1.5.0.

**v1.5.0**
- Now built with **Nuitka** (compiled to a native binary) instead of PyInstaller.
  Same app, but it no longer trips antivirus/"malware" false positives the way
  the PyInstaller build did. (v1.4.0 remains available as the PyInstaller build.)

**v1.4.0**
- **Edit Loadout** now also edits **equipment** — heat sinks, **ammo**, jump
  jets, MASC — per slot, alongside weapons, fire groups, and armor. The options
  are filtered to each slot's type (e.g. ammo/heat sinks go in general slots,
  jump jets in jump-jet slots).

**v1.3.0**
- New **Set Hardpoints…** button: apply a real hardpoint layout to a mech, then
  fit weapons in Edit Loadout. Layouts are harvested from your save (owned mechs,
  market, mission records) — a same-chassis layout is exact; others are
  "borrowed".
- **Add Mech** now uses a chassis's *real* hardpoint layout automatically when
  your save has one on record (e.g. a mech you've seen in a mission), so added
  mechs come out with correct, ready-to-fit hardpoints.

> A chassis's true hardpoints live in the game's files, not the save, so the
> editor can only show/apply layouts it has actually seen. To get a chassis's
> real hardpoints when none exist in your save, fit that mech once in the in-game
> Mech Lab and save — the editor will then show them all.

**v1.2.0**
- You can now build a loadout on a mech that has **no hardpoints** (an
  approximate added mech). Hit **Edit Loadout…** on an empty mech and pick a mech
  to copy a hardpoint layout from — then fit weapons and set groups as usual.
- Approximate added mechs now keep their (emptied) hardpoints instead of being
  fully stripped, so they're editable right away.

**v1.1.0**
- **Mech loadout editor!** Select a mech → **Edit Loadout…** to:
  - Swap, remove, or fill weapons per hardpoint (the list is filtered to each
    slot's class — energy/ballistic/missile/melee — so you can't put an
    autocannon in a laser slot).
  - Set each weapon's **fire group** (1–6) directly — no Mech Lab needed.
  - Edit **armor** per location, with a one-click "Max armor" button.

**v1.0.2**
- **Smarter Add Mech.** If you already own a mech of the chosen chassis, it now
  adds an **exact, fully-working duplicate** (weapons + weapon groups intact).
  For a chassis you don't own, it adds an **approximate** clone with its weapons
  stripped — so it no longer carries stale weapon groups (which caused added
  mechs' fire groups to reset to 1). Refit it in the Mech Lab and groups stick.

**v1.0.1**
- Mech list and the Add-Mech picker now show **friendly names** (e.g. *Javelin
  (JVN-10F)*) and **hero nicknames** (*Atlas "Boar's Head"*, *Centurion
  "Yen-Lo-Wang"*, …) instead of raw asset codes.
- Version now shown in the window title.

**v1.0.0**
- Initial release: Mechs, Pilots, Inventory, C-Bills, and Faction Standings.

## License

[MIT](LICENSE) — do whatever you like, just keep the copyright notice.

---

<p align="center"><i>Not affiliated with Piranha Games or Microsoft. MechWarrior is a registered trademark of its respective owners.</i></p>
