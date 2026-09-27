# Task 5 — Add the repositories the wiki's hand-written tables need

## What and why

W6 converts the wiki's hand-written tables to bot data. Of the 407 kind-1 tables
with no repository, the source mapping
[`context/state/wiki-table-sources.md`](../context/state/wiki-table-sources.md)
traces 46 to a custom list on 1.22 and 9 to a list an existing repository already
reads. This task adds those repositories, **except the 14 Caverns lists**: W2
reads `HolesInfo` directly in `core/wiki/subjects/caverns/` and its tables are
live.

## What to build

Three parts, one per area. Each part owns its files and touches no other.

| Part | New repositories | Existing files it owns |
| --- | --- | --- |
| **A** World 3, account, dungeons | `FlagRequirementRepo`, `CogBoostAreaRepo`, `WorshipWaveRepo`, `CharacterSlotRepo`, `ObolSlotRepo`, `RandomEventRewardRepo`, `VipBookRepo`, `TomeBonusRepo`, `BallotBonusRepo`, `MeritocracyBonusRepo`, `EventShopRepo`, `DungeonRoomRepo`, `DungeonJobRepo` (13) | `VialRepo`, `RandoListRepo`, `MapPortalsRepo` (`MapInfo`), `GameClassRepo`, and their models |
| **B** Worlds 5–6 | `GamingMutationRepo`, `GamingImportRepo`, `PaletteTipRepo`, `LandRankUpgradeRepo`, `StickerRepo`, `SneakingFloorRepo`, `NinjaTwinRepo`, `SummoningBattleRepo` (8) | `InfiniteTerritoryRepo`, `RandoListo2Repo`, `NinjaUpgradeRepo`, and their models |
| **C** World 7 | `MineheadOpponentRepo`, `TomeEpilogueBonusRepo`, `CoralReefFishRepo`, `CoralKidUpgradeRepo`, `DancingCoralRepo`, `ClamworksUpgradeRepo`, `ClamworksPromotionRepo`, `PostyNoteRepo`, `ResearchShapeRepo`, `BubbaGiftRepo`, `BubbaBonusRepo` (11) | `OrionUpgradeRepo`, `PoppyUpgradeRepo`, `BubbleRepo`, and their models |

For each repository: the list, key, category, columns and evidence are in the
mapping's summary table and in its appendices A–C. The extensions are in its
"Extend an existing repository" table. The mapping gives each repository's
evidence row and game-row count, and those are what its tests check.

- **`GameClassRepo`'s `NAME_OFFSET = 1` is a defect.** `ClassNames[7]` is
  `WARRIOR` and `ClassFamilyBonuses[7]` is `+{_TOTAL_STR`, Warrior's bonus on the
  wiki. The tables share one index. Fixing it moves exported data.
- A composite list is addressed by entry, `Research[39]`, the way
  `world7/button_task_repo.py` does. `new-repo` writes plain sections only.
- A list absent from an older build (1.20a, 1.20d) is handled as existing
  repositories handle it; the repository-wide tests load every repository on
  those builds.
- The Orion, Poppy, `InfiniteTerritoryRepo` defects are reported by the mapping and
  unverified: confirm from the bundle before changing.

## Already decided

The mapping's repository, model and field names stand (the maintainer,
2026-09-28). A position whose meaning the mapping marks unlabelled keeps a
neutral name and goes to `idleonwikibot/reports/questions-for-the-developer.md`,
naming its section. Code literals and formulas are out of scope.

## Acceptance

- 32 new repositories and the 9 changes load on 1.22 with the mapping's row
  counts and pass the evidence row.
- `tests/test_export.py`, `test_display_names.py`, `test_number_templates.py`,
  `test_port_coverage.py`, `test_changelog_hiding.py`, `test_unread_sections.py`,
  `test_app_crossref.py` pass; then the full suite, `ruff` and `mypy`.
- `GameClassRepo` pairs every class with its own bonus; `format: true` in the
  change fragment if the exported shape moved, measured.

## If you need more

`docs/adding-a-data-type.md`; `wiki-table-sources.md` appendices A–C (evidence and
columns); the unpacked 1.22 bundle is `archive/bundles/49a106e5ea60.js.gz`.
