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
- **A box's rules beside its table** (`core/wiki/subjects/events/box_rules.py`):
  where it cannot be opened, a once-per-account bonus, an override roll (a
  line, the rows at their true chances), a prize whose chance moves with the
  count opened (a line and its chance at real counts), spawns with the
  monster's HP and EXP formulas, repeats as times x amount, and dead branches
  dropped. `EventBoxOutcome` gains `rare` and `spawned`, read from the box's
  own branch (`core/extract/event_boxes.py`).
- **A box that spawns and gives** is drawn as three tables (which monster, how
  many, the item) where its rolls are independent, and refused otherwise. The
  roll reader states how many monsters a spawning loop makes
  (`RollOutcome.spawn_count`). `Module:Events` takes `part=drops|spawns|number`.
- **Item sources from every event edition and Limited Specials period.**
  `TimelySourceRepo` (new) reads each edition from the build that ran it,
  through a third history file, `event_prizes.json` (`archive history` fills
  it); `ItemSourceRepo` gains it, `ItemUseOutcomeRepo` and
  `RandomEventRewardRepo` as routes, `SourceKind` five kinds and `ItemSource`
  `when` and `available`. On 1.22: 531 more source rows, 93 items with a first
  published source. A code grant a named route states is replaced by it, and
  seven `custom_sources.toml` entries are removed. Box folding moves into
  `EventBoxTableRepo`.
- **Events/Shop** (taken over from W16): `Module:EventShop/data.json` lists
  every edition that sold each upgrade by the wiki's edition name, with its
  price and name there (`core/wiki/subjects/event_shop.py`); no build label or
  server key is published.
- On the wiki (each with the maintainer's go): `Gem Shop/Limited Specials`,
  `Module:LimitedSpecials` and its data, nine pictures, `Module:Events` and
  its data (19 editions), and twelve edition pages. Revisions are in
  `context/decisions/limited_specials_and_event_history.md` (541 to 562).

`format: true`: the export gains `Misc/LimitedSpecialsHistoryRepo`,
`EventShopEdition` gains `edition`, `EventBoxOutcome` gains `rare` and `spawned`,
`RollOutcome` gains `spawn_count`, `ItemSource` gains `when` and `available`,
and the export gains `EventBoxTableRepo` and `TimelySourceRepo` (compared: every registered repository's
model fields, `main` against this branch). `renderer: false`: no rendered logic
text of a current build moved; the rules of the 53 early captures would read in
the minified idiom if their facts were re-derived.

The suite ran in `wt-W20` with `generated/sections` holding 1.22 and the edition
builds copied from the main checkout; builds it lacks were skipped (122 skipped).
`test_wiki_titles` fails on `main` as here (`Template:CompanionTable/price`).
