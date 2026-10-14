# Table shapes: how the table-backed repositories read their sections

Measured 2026-10-14 on `main` at afc41ebb, on 1.22: every repository whose
`data_source()` is `table` (187), classified
by the `build()` it runs. Each falls in exactly one pattern. The labeller's
preset is named where one exists; a pattern without one stays hand-written.

| Pattern | How `build()` reads it | Repositories | Labeller preset |
|---|---|---:|---|
| Flat rows, keyed by position | `for index, raw in enumerate(self.section())`, `add(str(index), …)` | 19 | flat |
| Flat rows, keyed by a column | one loop over the section, `add(str(row.name), …)` | 37 | flat |
| n-level nesting, keyed per level | one loop per level, `add(f"{group}:{index}", …)` | 15 | nested |
| n-level nesting, flattened and keyed by a column | one loop per level, `add(str(row.id), …)` | 7 | nested |
| n-level nesting, one row per outer group | the inner levels become list fields of the group's row | 4 | — |
| Parallel lists inside one section, zipped | `entries(self, A, B, C)` / `in_step(…)` / `section[A], section[B]`, one row per position | 27 | parallel |
| Parallel sections, zipped | two or more sections of equal length, one row per position | 5 | — |
| One element of a ragged section, a flat list | `section[N]` read as rows (`row_path` without a separator) | 5 | element |
| Packed strings split on a separator | each value is `"a\|b\|c"` or `"a,b,c"`; `row_path = (N, sep)` or `.split(sep)` | 7 | element + separator |
| A flat list cut into fixed-size groups | `range(len(flat) // WIDTH)`, `flat[WIDTH*i : WIDTH*(i+1)]` | 6 | groups |
| Fixed columns plus a repeated group of columns | `for slot in range(SLOTS)` over `(item, quantity)` pairs inside a row | 5 | — |
| Rows of a fixed width with a trailing variable part | `row[FIRST:]` becomes a list field, or the whole row is the list | 2 | — |
| A dict keyed by id | `for key, value in self.section().items()` | 13 | dict |
| Named constants, one row | `listed(self, name)` / `_entry(section, n)` gathered into one `ONLY` row | 11 | — |
| A shared base class | `BonusMapRepo`, `TieredUpgradeRepo`, `NamedListRepo`, `RandoListRepo` hold the `build()` | 8 | — |
| One table joined with order or extras from other sections | rows from one section; a second section orders, names or extends them | 13 | — |
| Custom | nothing above | 3 | — |
| **Total** | | **187** | 136 with a preset |

## Flat rows, keyed by position (19)

`AlchemyVialLevelRepo`, `ArcadeBonusRepo`, `CharacterSlotRepo`, `ConstructionFlagRequirementRepo`, `CoralReefUpgradeRepo`, `DungeonJobRepo`, `DungeonRoomRepo`, `EquinoxChallengeRepo`, `MapPortalRepo`, `PoppyUpgradeRepo`, `ResearchGridBonusRepo`, `RoyalResourceRepo`, `SailingCaptainBonusRepo`, `SaltLickRepo`, `StatueRepo`, `SteamAchievementRewardRepo`, `SummoningUnitRepo`, `WeeklyBossActionRepo`, `WeeklyTaskRepo`

## Flat rows, keyed by a column (37)

`AlchemySigilRepo`, `AnvilProductionRepo`, `AtomColliderRepo`, `BehaviourRepo`, `BreedingGeneRepo`, `BreedingTerritoryFightRepo`, `BreedingUpgradeRepo`, `BribeRepo`, `CardSetRepo`, `CompassTitanRepo`, `ConstructionShrineRepo`, `CookingMealRepo`, `DungeonKeychainBonusRepo`, `DungeonTraitRepo`, `ExoticMarketUpgradeRepo`, `FarmingMarketUpgradeRepo`, `FarmingSeedRepo`, `GameAttributeRepo`, `GamingBoxRepo`, `GamingSuperbitRepo`, `GamingUpgradeRepo`, `GemShopEvolvingBundleRepo`, `GuildBonusRepo`, `GuildTaskRepo`, `JadeEmporiumUpgradeRepo`, `LampWishRepo`, `OccurrenceRepo`, `OrbletMarketUpgradeRepo`, `OrionFeatherRepo`, `SailingArtifactRepo`, `SlabItemOrderRepo`, `SpelunkingUpgradeRepo`, `StarChartConstellationRepo`, `TrappingCritterRepo`, `WorshipPrayerRepo`, `WorshipTowerTraitRepo`, `ZenithMarketUpgradeRepo`

## n-level nesting, keyed per level (15)

`ArcadeRewardRepo`, `BossDetailRepo`, `BraveryLineRepo`, `CosmoUpgradeRepo`, `DungeonEnhancementRepo`, `EquipmentSetMemberRepo`, `FishingPoolRepo`, `FishingToolkitRepo`, `FountainUpgradeRepo`, `GemShopItemRepo`, `LeaderboardHistoryRepo`, `ObolSlotRepo`, `StampBonusIndexRepo`, `TournamentShopHistoryRepo`, `WorshipWaveRepo`

## n-level nesting, flattened and keyed by a column (7)

`BreedingPetStatRepo`, `CardRepo`, `DeathNoteMonsterRepo`, `SpelunkingDiscoveryRepo`, `StorageOrderRepo`, `TaskRepo`, `WeeklyBossShopRepo`

## n-level nesting, one row per outer group (4)

`PostOfficeOrderRepo`, `StampDescriptionRepo`, `TaskUnlockRepo`, `TrappingTrapBoxRepo`

## Parallel lists inside one section, zipped (27)

`BellMethodRepo`, `BolaiaStudyRepo`, `BraveryEnemyRepo`, `BubbaBonusRepo`, `BubbaCharismaRepo`, `BubbaGiftRepo`, `BubbaMegafleshRepo`, `EmperorBonusRepo`, `FarmingCropScientistRepo`, `HarpStringRepo`, `HoleMeasurementRepo`, `JarTypeRepo`, `JellyObstructionRepo`, `MineheadGlimboTradeRepo`, `MineheadOpponentRepo`, `MonumentRewardRepo`, `MonumentUnlockRepo`, `ResearchMagnifierRepo`, `RiftMonsterRepo`, `RiftTaskRepo`, `SpelunkingElixirRepo`, `SpelunkingHaulRepo`, `SpelunkingToolRepo`, `SummoningBattleRepo`, `SummoningEndlessRoundRepo`, `SummoningWinBonusRepo`, `SushiRepo`

## Parallel sections, zipped (5)

`MapNameRepo`, `QuestNameRepo`, `SkillRepo`, `TalentDetailRepo`, `VendorRepo`

## One element of a ragged section, a flat list (5)

`ClamworksPromotionRepo`, `GamingPaletteTipRepo`, `SneakingTwinRepo`, `TomeBonusRepo`, `WellSedimentRepo`

## Packed strings split on a separator (7)

`BigFishBonusRepo`, `CompanionPoolRepo`, `CoralReefFishRepo`, `GambitBonusRepo`, `JarCollectibleRepo`, `JusticeCaseRepo`, `TomeEpilogueBonusRepo`

## A flat list cut into fixed-size groups (6)

`BallotBonusRepo`, `BellBonusRepo`, `DenAmplifierRepo`, `EventShopUpgradeRepo`, `MeritocracyBonusRepo`, `RiftBonusRepo`

## Fixed columns plus a repeated group of columns (5)

`ConstructionBuildingRepo`, `LabChipRepo`, `LabJewelRepo`, `PostOfficeBoxUpgradeRepo`, `RefineryCostRepo`

## Rows of a fixed width with a trailing variable part (2)

`CarryCapacityRepo`, `GuildIconRepo`

## A dict keyed by id (13)

`AccountWideQuestRepo`, `ActiveTalentRepo`, `CompanionBundleRepo`, `DropTableRepo`, `DungeonEnemyRepo`, `ForgeOilRepo`, `ForgeOreRepo`, `ItemDetailRepo`, `ItemEquipNoteRepo`, `MainQuestRepo`, `MapLayoutRepo`, `MonsterRepo`, `TalentEnhancementRepo`

## Named constants, one row (11)

`CompassRulesRepo`, `ConstructionRulesRepo`, `CookingRulesRepo`, `DungeonRulesRepo`, `HoleRulesRepo`, `JadeEmporiumRulesRepo`, `RandomEventRulesRepo`, `RefineryRulesRepo`, `SlabRulesRepo`, `SpelunkingRulesRepo`, `WorshipRulesRepo`

## A shared base class (8)

`CardBonusRepo`, `CardSetBonusRepo`, `EtcBonusRepo`, `GrimoireUpgradeRepo`, `ObolRarityRepo`, `ObolShapeRepo`, `RandoListo2Repo`, `TesseractUpgradeRepo`

## One table joined with order or extras from other sections (13)

`AchievementRepo`, `AlchemyBubbleRepo`, `AlchemyVialRepo`, `ButtonTaskRepo`, `ColosseumRepo`, `DancingCoralUpgradeRepo`, `GameClassRepo`, `HoleBuildingRepo`, `JellyUpgradeRepo`, `LabBonusRepo`, `MapSceneRepo`, `SailingIslandRepo`, `TomeLineRepo`

## Custom (3)

`LimitedSpecialsHistoryRepo`, `RandoListRepo`, `TextMarkReadoutRepo`

## Section depths on 1.22

List levels from the section's top to a cell, over the 325 sections of 1.22:
0: 14, 1: 71, 2: 176, 3: 47, 4: 10, 5: 2, 7: 2, 8: 1, 10: 1.

Unread sections with three or more list levels: `Hints` (4 worlds x 10-26 x
`[title, text]`), `CauldronP2Wbonuses` (4 x 2-3 x 3), `AlchemyCoords` (5 x 35-88
x 2), `BossAttackSequences` (1 x 5 x 3-7), `BossLinks`, and the translation
tables `BubbleLANG`, `GemshopEtcLANG`, `TalentDescLANG`, `gemshopDescLANG`
(5 x 3 x 6 x 8 x 2). No section is named `HintDesc`.
