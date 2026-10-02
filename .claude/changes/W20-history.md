---
task: W20
bump: minor
format: true
renderer: false
---
- **A committed history of the game's time-limited content.**
  `generated/exported/history/` holds `limited_specials.json` and
  `event_shop.json`: one record per capture of both archives (220), in build
  order, with the capture's manifest and publication. `archive history` fills
  what a file lacks, reading each bundle once (`--workers`); `archive capture`
  adds the build it files. It is the only copy git holds of what the builds
  before the renumbering sold.
- **`LimitedSpecialsHistoryRepo`** (new): 44 Limited Specials periods to 1.22,
  32 of them from the old series. A period ends when an offer leaves, and is
  dated by its first build's Steam manifest (`core/store/published.py`, from
  `docs/steam-manifests.md`, six rows added). **`EventShopHistoryRepo`** reads
  the history: 12 editions (5 old-series), each named as the wiki names it
  (`EventShopEdition.edition`, from `event_editions.toml`).
- **The earlier compiler's output is normalised before any code fact reads
  it** (`core/extract/early_output.py`): eight mechanical rewrites and the
  `this` alias, applied only to the 53 captures to 2023-01-30. On
  2022-04-21, 14 of 86 facts read where 10 did; none lost. The box dispatch
  reads `==` tests only.
- **The wheel's odds before the selector** are its angle slices
  (`event_screen.wheel`); Giftmas 2024 and Valenslimes Day 2025 equal the
  wiki's chances.
- **Events**: `event_editions.toml` gains eight old editions and a `key` per
  edition, and `[[correction]]` for an item id no item carries; Summer Break
  2025 reads O2.40a. `Module:LimitedSpecials` and its data subject are new.
- On the wiki (each with the maintainer's go): `Gem Shop/Limited Specials`,
  `Module:LimitedSpecials` and its data, nine pictures, `Module:Events` and
  its data, and eight edition pages. Revisions are in
  `context/decisions/limited_specials_and_event_history.md` (541 to 546).

`format: true`: the export gains `Misc/LimitedSpecialsHistoryRepo`, and
`EventShopEdition` gains `edition` (compared: every registered repository's
model fields, `main` against this branch). `renderer: false`: no rendered logic
text of a current build moved; the rules of the 53 early captures would read in
the minified idiom if their facts were re-derived.

The suite ran in `wt-W20` with `generated/sections` holding 1.22 and the edition
builds copied from the main checkout; builds it lacks were skipped (122 skipped).
`test_wiki_titles` fails on `main` as here (`Template:CompanionTable/price`).
