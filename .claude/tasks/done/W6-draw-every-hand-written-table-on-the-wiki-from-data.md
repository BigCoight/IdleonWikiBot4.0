# Task W6 — Draw every hand-written table on the wiki from data

**Model:** Opus · **Size:** L · **Touches:** `repos/`, `core/wiki/data_pages.py`, `wiki/`, articles across the wiki

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.**

## What and why

Every table of data on the wiki is to be drawn from data rather than typed. A
table typed into an article is correct only while someone remembers to update
it, and drifts from the game with each patch.

**A module reading JSON is the default, and Cargo is not.** A table shown on one
page is `Module:X/data.json` read by `Module:X` with `mw.loadJsonData` and drawn
by `{{#invoke:X|...}}`: no store, no refill, and no Recreate data. **Cargo is
added only where it earns its cost:** rows another page queries (an item's
sources, what it is used in), rows stored from many pages (a note on each
entity's page), or a filter across subjects.

## Measured 2026-09-27, every main-namespace article

Read through the API: **4,014** non-redirect articles, all but one read.

| | Count |
| --- | --- |
| Articles holding a typed wikitable or rows typed as template calls | **174** |
| … of which run no `#cargo_query` | **164** |
| Typed wikitables | **543**, with **6,380** rows |
| Rows typed as template calls (`{{X/row}}` and the like) | **4,686** |

The largest by rows (typed rows plus row-template calls):

| Rows | Tables | Article |
| --- | --- | --- |
| 856 | 46 | The Caverns (**W2**) |
| 505 | 5 | The Button |
| 450 | 15 | Farming (390 `FarmingCrops/row`) |
| 433 | 8 | Sailing (318 row calls; **W2** takes its include size) |
| 356 | 0 | Worlds (352 `Worldtable/row`) |
| 270 | 14 | Breeding |
| 270 | 11 | Events/Giftmas (**W3**) |
| 251 | 8 | Alchemy |
| 251 | 10 | Gem Shop |
| 234 | 4 | Post Office (230 row calls) |
| 217 | 19 | Summoning |
| 212 | 7 | Wind Walker |
| 198 | 12 | Sneaking |
| 150 | 0 | Star Signs (144 `Starsigns/row`) |
| 132 | 12 | Gaming |
| 124 | 11 | Construction |
| 122 | 5 | Cooking |
| 112 | 2 | Arcane Cultist |
| 102 | 3 | Upgrade Vault |

The most-called row templates: `Sources/datarow` 1,128, `Tasks/row` 599,
`Worldtable/row` 352, `FarmingCrops/row` 330, `Sailing/shipsrow` 302,
`Achievements/row` 268, `Compass/row` 171, `Colosseumwave/row` 139.

[`notes/wiki-tables-we-could-generate.md`](../notes/wiki-tables-we-could-generate.md)
(2026-09-06, on 1.21) matched articles against the repositories: **58
repositories kept by hand on 37 articles, 1,923 rows**, with the rows each
article is missing. Start from it and re-measure it.

## Every table falls in one of four kinds

1. **The game holds it.** Published by the bot as `Module:X/data.json` and
   drawn by `Module:X`. A Cargo store is added only when another page queries
   the rows. A subject the bot does not model yet gets a repository first.
2. **The game does not hold it.** Editor-kept data, drawn the same way. Where it
   is kept is decided per subject: a data page editors edit, or a note template
   on each entity's page where the entity has one. Daily Dig locations are this
   kind.
3. **Already a store.** A row template that stores a Cargo row, such as
   `Sources/datarow`, is data already. Leave it, or retire it where bot data
   replaces it: find its readers first.
4. **Not data.** A table used for layout or prose. Leave it.

## Limits a module and its JSON work within

- **A JSON page is capped at 2,097,152 bytes**, the wiki's maximum page size.
  The largest today is `Module:ItemSource/data.json` at 1,401,346. A subject
  that outgrows the cap is split across pages.
- `mw.loadJsonData` returns a read-only proxy: `#rows` is 0. Iterate with
  `ipairs` or `pairs`.
- A page loads a JSON page once, however many times it invokes the module.
- Drawing many rows from one `#invoke` stays under the include-size cap, where
  one template call per row does not (W2).

## How it runs

1. **The inventory.** Every table on every article: its kind, the subject, the
   repository that holds it where one does, rows present and rows missing
   against the game, last edited, and readers. Written to
   `.claude/context/state/wiki-tables.md` on the branch. **A stop**: shown to the
   maintainer with a proposed order before anything is converted.
2. **Batches**, one subject family at a time, in the agreed order. Each batch
   is data, a module that draws it, a sandbox test, then a one-off edit to
   each article that swaps the typed table for the `#invoke`, carrying every
   editor-written fact word for word. Each batch gets the maintainer's go.
3. **Out of scope:** the event pages (W3), the Royal Armory, Sushi Station and
   Pets (W1, done), `Changelog/0.1.20/Items` (excluded by the maintainer), and
   the inventory's "Maps and mechanics" family: the Worlds page,
   `{{AreaSection}}`, `AreaData` and every Area template and module (W11, from
   2026-09-29). Portal Requirements stays unbuilt unless it proves not to read
   `AreaData`.

## The new repositories are part 2's

Tasks 5 and 6 added **67 repositories** (merged at `258791b`), read from the lists
and the code the wiki's hand-written tables are typed from. The wiki uses **14**
(the Caverns, through W9). Of the other 53, the **8 event repositories** are W3
part 2's (`EventBoxRepo`, `EventBoxDropRepo`, `EventMinigamePrizeRepo`,
`EventShopUpgradeRepo`, `EventShopLineupRepo`, `RunningEventRepo`, `DailyDigRepo`,
`CrossoverRewardRepo`). **The remaining 45 are part 2's**, measured on `main`
(`6a97431`):

| Area | Repositories |
| --- | --- |
| Account and misc | `BallotBonusRepo`, `CardPackRepo`, `CharacterSlotRepo`, `DialogueLineRepo`, `ForgeUpgradeRepo`, `ItemUseOutcomeRepo`, `MeritocracyBonusRepo`, `ObolSlotRepo`, `PenPalsBonusRepo`, `RandomEventRewardRepo`, `SneakingMasteryRepo`, `TomeBonusRepo`, `TalentLibraryVipRepo` |
| Dungeons | `DungeonJobRepo`, `DungeonRoomRepo` |
| World 1–3 | `AnvilPointCostRepo`, `AlchemyVialLevelRepo`, `ConstructionCogBoostAreaRepo`, `ConstructionFlagRequirementRepo`, `WorshipWaveRepo` |
| World 4–5 | `RiftConstructMasteryRepo`, `RiftSkillMasteryRepo`, `BogLogGuessRepo`, `GamingImportRepo`, `GamingMutationRepo`, `GamingPaletteTipRepo`, `JusticeCaseRepo` |
| World 6 | `FarmingLandRankUpgradeRepo`, `SneakingTwinRepo`, `SneakingFloorRepo`, `FarmingStickerRepo`, `SummoningBattleRepo` |
| World 7 | `BubbaBonusRepo`, `BubbaGiftRepo`, `ClamworksPromotionRepo`, `ClamworksUpgradeRepo`, `CoralKidUpgradeRepo`, `CoralReefFishRepo`, `DancingCoralUpgradeRepo`, `MineheadOpponentRepo`, `OrionBonusRepo`, `PoppyBonusRepo`, `ResearchPostyNoteRepo`, `ResearchShapeRepo`, `TomeEpilogueBonusRepo` |

Each gets the data layer before its article is touched: a `Module:X/data.json`
from its own subject module, a `Module:X` drawing it, and a table template,
matched to the article tables the inventory maps it to so the swap is a drop-in.
Each is shown on `User:<account>/sandbox/<Subject>` beside the live table, row
for row, before any article changes. A repository with no hand-written table is
listed for the maintainer: published ready for an editor, or left until a page
wants it.

## Sailing and The Caverns are in part 2

W2 took Sailing under the include limit and split The Caverns; the tables it
left typed are **part 2's**, although part 1's inventory marks them "done in
W2". On 2026-09-28:

- **Sailing, 9 typed tables** that no module draws: Artifacts (74 rows,
  `SailingArtifactRepo`, 4 game rows absent), islands (16, `SailingIslandRepo`), captains
  (2 + 6, `SailingCaptainBonusRepo`), chests (6), slot costs (2), ships (1), skill
  mastery (7), and one empty table. Build on `Module:SailingShips` and
  `core/wiki/subjects/sailing.py`, which W2 wrote.
- **The Caverns, 5 hand-kept tables** across its subpages. The first table on
  `The Caverns/Shallow Caverns` (4 rows) is the game's (`BellActionRepo`): draw it
  through `Module:Caverns`. The other four are the wiki's own (kind 2).

## Open questions

0. **Grouping**: one data page per repository, or one per wiki subject (Clamworks
   upgrades and promotions as one `Module:Clamworks`)? A page may hold several
   repositories' rows; one Python file builds it.

1. **Order.** By rows missing against the game (the note puts Spelunking first,
   then SlabOrder), by page size, or by readers?
2. **Kind 2 data, kept by editors.** A JSON page editors edit, a Lua data
   module, or a `Data:X` wikitext page of template calls? JSON is easy to break
   by hand, and a template page is what editors already know.
3. **The existing row templates** (`Tasks/row`, `Worldtable/row`,
   `Achievements/row`, …) have many callers. Replace each article's run of
   calls with one `#invoke` over data, or keep the calls and feed them from
   data?

## Acceptance

- The inventory is complete: every one of the 174 articles is classified, and
  every table is given a kind.
- Each converted batch: the article renders the same rows as before, plus
  those the game adds; every editor-written fact is carried word for word; no
  store call is lost; `action=parse` shows no errors. Every number goes through
  `{{Numdisplay}}` and every chance through `{{Chancedisplay}}`, chosen per field
  as the guide's Numbers section says.
- Cargo only where another page queries the rows, and each use of it named in
  the batch's report with the reader that needs it.
- The count of articles holding a typed data table falls from 174, and the board
  records it after each batch.
