# Task W10 — Publish every new repository as a data page and a module

**Model:** Opus · **Size:** L · **Touches:** `core/wiki/subjects/`, `core/wiki/data_pages.py` (the registry), `wiki/`, new `Module:`, `Template:` and `Module:X/data.json` pages

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.**

## What and why

Tasks 5 and 6 added **67 repositories**, read from the lists and the code that
the wiki's hand-written tables are typed from. The wiki uses **14** of them:
the Caverns repositories, through W9. The other **53** reach no page.

This task gives each of those repositories the **data layer**: a
`Module:X/data.json` built by its own subject module, a `Module:X` that draws
it, and a table template. Each is tested on the maintainer's sandbox. **No
article is edited.** W6 part 2 then swaps each article's typed table for the
call this task builds. Separating the two lets the data layer start now, while
part 2 waits on its order.

## Which repositories, measured on `main` (`6a97431`)

**45 are this task's.** The 8 event repositories (`EventBoxRepo`,
`EventBoxDropRepo`, `EventMinigamePrizeRepo`, `EventShopRepo`,
`EventShopLineupRepo`, `RunningEventRepo`, `DailyDigRepo`,
`CrossoverRewardRepo`) are **W3 part 2's**, which builds the event pages.

| Area | Repositories |
| --- | --- |
| Account and misc | `BallotBonusRepo`, `CardPackRepo`, `CharacterSlotRepo`, `DialogueLineRepo`, `ForgeUpgradeRepo`, `ItemUseRepo`, `MeritocracyBonusRepo`, `ObolSlotRepo`, `PenPalsBonusRepo`, `RandomEventRewardRepo`, `SneakMasteryRepo`, `TomeBonusRepo`, `VipBookRepo` |
| Dungeons | `DungeonJobRepo`, `DungeonRoomRepo` |
| World 1–3 | `AnvilPointCostRepo`, `VialLevelRepo`, `CogBoostAreaRepo`, `FlagRequirementRepo`, `WorshipWaveRepo` |
| World 4–5 | `ConstructMasteryRepo`, `SkillMasteryRepo`, `BogLogGuessRepo`, `GamingImportRepo`, `GamingMutationRepo`, `PaletteTipRepo`, `JusticeCaseRepo` |
| World 6 | `LandRankUpgradeRepo`, `NinjaTwinRepo`, `SneakingFloorRepo`, `StickerRepo`, `SummoningBattleRepo` |
| World 7 | `BubbaBonusRepo`, `BubbaGiftRepo`, `ClamworksPromotionRepo`, `ClamworksUpgradeRepo`, `CoralKidUpgradeRepo`, `CoralReefFishRepo`, `DancingCoralRepo`, `MineheadOpponentRepo`, `OrionBonusRepo`, `PoppyBonusRepo`, `PostyNoteRepo`, `ResearchShapeRepo`, `TomeEpilogueBonusRepo` |

The repositories an existing page already reads, and Task 5's extensions to
older repositories (`VialRepo`, `MapPortalsRepo`, `NinjaUpgradeRepo`, …), are
not in this list. Where W6's inventory maps an article table to one of them, it
is in scope too.

## How each is built

- **The table it serves.** W6's inventory
  (`context/state/wiki-tables.json`) and the mapping in
  `context/state/wiki-table-sources.md` say which article tables each
  repository is for. The module draws those columns, in the article's order,
  so that W6 part 2's swap is a drop-in. What the article shows that the game
  does not is carried as the table's own call arguments or an editor-kept
  note, as W2 did for The Caverns.
- **The guide's rules**: one subject module per `data.json` page, game data
  read only through repositories, a module and its JSON first, Cargo only
  where another page queries the rows, every amount through `{{Numdisplay}}`
  and every chance through `{{Chancedisplay}}`.
- **Sandbox first.** Each module is shown on
  `User:<account>/sandbox/<Subject>` beside the live article's hand-written
  table, row for row. A value that differs is a finding, reported, not
  smoothed over.
- **Pages are written with the maintainer's go**, in batches by area.

## Open questions

1. **Grouping**: one data page per repository, or one per wiki subject?
   Clamworks upgrades and promotions could be one `Module:Clamworks` page. The
   rule is one Python file per `.json`; a page may hold several repositories'
   rows.
2. **A repository with no hand-written table** on the wiki (the inventory
   will say which): publish its data page and module anyway, ready for an
   editor, or leave it until a page wants it?
3. **The order of the areas**, or the order W6's inventory proposed.

## Acceptance

- Every one of the 45 repositories has a data page and a module, or a stated
  reason for none, agreed with the maintainer.
- Each module renders on the sandbox with no errors, no `<BAD NUMBER>` and no
  `1 in INF`. Its rows are compared with the live article's table, and the
  differences are listed.
- No article is edited. A test per subject pins its page's rows on 1.22.
- A list for W6 part 2: each article table and the call that replaces it.
