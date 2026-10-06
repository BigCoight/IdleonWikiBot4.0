# Where repositories overlap, 1.20d

Every pair of the **249 repositories** this build can produce, compared on the keys of the keyed export. **3262 pairs** have at least 90% of the smaller one's keys inside the larger's.

**A shared key is only evidence when the key is a name.** Where a repository is keyed by position, any two of them share every key of the shorter one, and nothing follows from it. That is what most of this report is: **3121 of the 3262 pairs** are positions inside positions.

| Kind | Pairs | What to do with it |
| --- | ---: | --- |
| **same identity** | 5 | one subject, two files -- the merge candidates |
| **already embedded** | 10 | the larger already carries the smaller's rows whole; nothing to build |
| **subset** | 126 | a view of the larger; cross-reference, do not merge |
| **shared input, different subject** | 125 | leave alone |
| **coincidence** | 2996 | positions of equal length; leave alone |

## same identity -- 5 pair(s)

Both repositories key by a name the game gives the thing, and hold
the same set of them. These are the only pairs a merge should be
argued about, and a merge still has to name the consumer it costs.

A pair keyed by *position* reaches this heading only through
`overrides/names/repo_identity.toml`, where the evidence that its
index is a subject is written out in full.

| Smaller | Larger | Shared | Of the smaller | Note |
| --- | --- | ---: | ---: | --- |
| `ItemDetailRepo` (2461) | `ItemRepo` (2461) | 2461 | 100% | identical keys |
| `ItemDetailRepo` (2461) | `SpecificItemRepo` (2461) | 2461 | 100% | identical keys |
| `MapPortalRepo` (327) | `MapSceneRepo` (327) | 327 | 100% | the key is the map |
| `MapNameRepo` (165) | `MapRepo` (165) | 165 | 100% | identical keys |
| `BreedingPetRepo` (68) | `BreedingPetStatRepo` (68) | 68 | 100% | identical keys |

## already embedded -- 10 pair(s)

The larger repository already carries the smaller's rows whole, as
a field. The parent exists and there is nothing to build -- which
is the opposite of what these pairs read as on keys alone, where
they are subsets and a subset says leave it be.

Whether the smaller may stop being published is a different
question, answered by how many of its rows the larger does *not*
reach. The section below gives that count per pair.

| Smaller | Larger | Shared | Of the smaller | Note |
| --- | --- | ---: | ---: | --- |
| `ItemRepo` (2461) | `SpecificItemRepo` (2461) | 2461 | 100% | identical keys |
| `TalentDetailRepo` (680) | `TalentRepo` (680) | 680 | 100% | identical keys |
| `AnvilRecipeRepo` (410) | `ItemRepo` (2461) | 410 | 100% |  |
| `EnemyRepo` (409) | `MonsterRepo` (409) | 409 | 100% | identical keys |
| `MonsterDropRepo` (365) | `EnemyRepo` (409) | 353 | 97% |  |
| `EnemyNavRepo` (146) | `EnemyRepo` (409) | 146 | 100% |  |
| `MonsterMapRepo` (116) | `EnemyRepo` (409) | 115 | 99% |  |
| `FishingToolkitRepo` (30) | `SpecificItemRepo` (2461) | 28 | 93% |  |
| `BossDetailRepo` (18) | `EnemyRepo` (409) | 18 | 100% |  |
| `TrappingTrapBoxRepo` (7) | `SpecificItemRepo` (2461) | 7 | 100% |  |

### Which field carries which -- 15

Measured on the built rows rather than on their keys: a field holding a **whole** row of another repository, in at least 95% of the rows that have the field at all. A field carrying most of another row is a much weaker claim and is not counted.

**`Reader loses` is the column that decides a pair.** 7 of the 15 are complete -- everything the carried repository holds is reachable from the one carrying it. The rest are not, and the number is how many rows somebody going only to the carrier would never see; that is why `ActiveTalentRepo` is published in its own right while `TalentRepo` carries 92 of its 93.

**Counted over the ordered view, not the keyed one**, so these totals differ from the pair tables above -- `MonsterMapRepo` is 327 rows here and 116 there. The ordered view is what a repository publishes in full: placeholders and the repeats a keyed view drops are rows a reader can still read, so they are rows a reader can still lose.

| Carried by | In field | Repository carried | Its rows | Reader loses |
| --- | --- | --- | ---: | ---: |
| `ItemRepo` | `specific` | `SpecificItemRepo` | 2463 | 2 |
| `TalentRepo` | `detail` | `TalentDetailRepo` | 680 | -- |
| `EnemyRepo` | `details` | `MonsterRepo` | 410 | -- |
| `ItemRepo` | `recipe` | `AnvilRecipeRepo` | 412 | 2 |
| `EnemyRepo` | `drops` | `MonsterDropRepo` | 365 | 12 |
| `MonsterMapRepo` | `map` | `MapNameRepo` | 327 | -- |
| `SpecificItemRepo` | `cardData` | `CardRepo` | 312 | 39 |
| `ItemRepo` | `itemSet` | `EquipmentSetMemberRepo` | 192 | 3 |
| `EnemyRepo` | `navigation` | `EnemyNavRepo` | 146 | -- |
| `EnemyRepo` | `mapData` | `MonsterMapRepo` | 327 | 212 |
| `TalentRepo` | `active` | `ActiveTalentRepo` | 93 | 1 |
| `SpecificItemRepo` | `statueData` | `StatueRepo` | 32 | -- |
| `SpecificItemRepo` | `fishingToolkit` | `FishingToolkitRepo` | 30 | 2 |
| `EnemyRepo` | `boss` | `BossDetailRepo` | 18 | -- |
| `SpecificItemRepo` | `trapBox` | `TrappingTrapBoxRepo` | 7 | -- |

## subset -- 126 pair(s)

The smaller repository's subjects are a selection of the larger's.
It is a view, and merging it would give every row the larger holds
and the smaller does not an empty field where the honest answer is
that the question does not apply. A cross-reference is the fix.

| Smaller | Larger | Shared | Of the smaller | Note |
| --- | --- | ---: | ---: | --- |
| `SlabItemOrderRepo` (1927) | `ItemDetailRepo` (2461) | 1927 | 100% |  |
| `SlabItemOrderRepo` (1927) | `ItemRepo` (2461) | 1927 | 100% |  |
| `SlabItemOrderRepo` (1927) | `SpecificItemRepo` (2461) | 1927 | 100% |  |
| `ItemSourceRepo` (1971) | `ItemDetailRepo` (2461) | 1886 | 96% |  |
| `ItemSourceRepo` (1971) | `ItemRepo` (2461) | 1886 | 96% |  |
| `ItemSourceRepo` (1971) | `SpecificItemRepo` (2461) | 1886 | 96% |  |
| `DetDropsRepo` (826) | `ItemDetailRepo` (2461) | 782 | 95% |  |
| `DetDropsRepo` (826) | `ItemRepo` (2461) | 782 | 95% |  |
| `DetDropsRepo` (826) | `SpecificItemRepo` (2461) | 782 | 95% |  |
| `DetDropsRepo` (826) | `ItemSourceRepo` (1971) | 781 | 95% |  |
| `ItemUsageRepo` (613) | `ItemDetailRepo` (2461) | 613 | 100% |  |
| `ItemUsageRepo` (613) | `ItemRepo` (2461) | 613 | 100% |  |
| `ItemUsageRepo` (613) | `SpecificItemRepo` (2461) | 613 | 100% |  |
| `ItemUsageRepo` (613) | `SlabItemOrderRepo` (1927) | 607 | 99% |  |
| `ItemUsageRepo` (613) | `ItemSourceRepo` (1971) | 575 | 94% |  |
| `AnvilRecipeRepo` (410) | `ItemDetailRepo` (2461) | 410 | 100% |  |
| `AnvilRecipeRepo` (410) | `ItemSourceRepo` (1971) | 410 | 100% |  |
| `AnvilRecipeRepo` (410) | `SlabItemOrderRepo` (1927) | 410 | 100% |  |
| `AnvilRecipeRepo` (410) | `SpecificItemRepo` (2461) | 410 | 100% |  |
| `MonsterDropRepo` (365) | `MonsterRepo` (409) | 353 | 97% |  |
| `ItemCodeGrantRepo` (294) | `ItemDetailRepo` (2461) | 294 | 100% |  |
| `ItemCodeGrantRepo` (294) | `ItemRepo` (2461) | 294 | 100% |  |
| `ItemCodeGrantRepo` (294) | `ItemSourceRepo` (1971) | 294 | 100% |  |
| `ItemCodeGrantRepo` (294) | `SpecificItemRepo` (2461) | 294 | 100% |  |
| `CardDropChanceRepo` (228) | `ItemDetailRepo` (2461) | 228 | 100% |  |
| `CardDropChanceRepo` (228) | `ItemRepo` (2461) | 228 | 100% |  |
| `CardDropChanceRepo` (228) | `ItemSourceRepo` (1971) | 228 | 100% |  |
| `CardDropChanceRepo` (228) | `SpecificItemRepo` (2461) | 228 | 100% |  |
| `CompanionRepo` (174) | `EnemyRepo` (409) | 170 | 98% |  |
| `CompanionRepo` (174) | `MonsterRepo` (409) | 170 | 98% |  |
| `MapLayoutRepo` (161) | `MapNameRepo` (165) | 157 | 98% |  |
| `MapLayoutRepo` (161) | `MapRepo` (165) | 157 | 98% |  |
| `EnemyNavRepo` (146) | `MonsterDropRepo` (365) | 146 | 100% |  |
| `EnemyNavRepo` (146) | `MonsterRepo` (409) | 146 | 100% |  |
| `MonsterMapRepo` (116) | `MonsterDropRepo` (365) | 115 | 99% |  |
| `MonsterMapRepo` (116) | `MonsterRepo` (409) | 115 | 99% |  |
| `NpcHeadRepo` (116) | `NpcRepo` (121) | 115 | 99% |  |
| `MonsterMapRepo` (116) | `EnemyNavRepo` (146) | 105 | 91% |  |
| `DeathNoteMonsterRepo` (99) | `EnemyNavRepo` (146) | 99 | 100% |  |
| `DeathNoteMonsterRepo` (99) | `EnemyRepo` (409) | 99 | 100% |  |
| `DeathNoteMonsterRepo` (99) | `MonsterDropRepo` (365) | 99 | 100% |  |
| `DeathNoteMonsterRepo` (99) | `MonsterMapRepo` (116) | 99 | 100% |  |
| `DeathNoteMonsterRepo` (99) | `MonsterRepo` (409) | 99 | 100% |  |
| `DeathNoteMonsterRepo` (99) | `CompanionRepo` (174) | 92 | 93% |  |
| `StorageOrderRepo` (90) | `ItemDetailRepo` (2461) | 81 | 90% |  |
| `StorageOrderRepo` (90) | `ItemRepo` (2461) | 81 | 90% |  |
| `StorageOrderRepo` (90) | `SpecificItemRepo` (2461) | 81 | 90% |  |
| `BreedingPetRepo` (68) | `EnemyRepo` (409) | 68 | 100% |  |
| `BreedingPetRepo` (68) | `MonsterRepo` (409) | 68 | 100% |  |
| `BreedingPetStatRepo` (68) | `EnemyRepo` (409) | 68 | 100% |  |
| `BreedingPetStatRepo` (68) | `MonsterRepo` (409) | 68 | 100% |  |
| `FountainUpgradeRepo` (60) | `WorshipWaveRepo` (240) | 60 | 100% |  |
| `RiftMonsterRepo` (60) | `EnemyRepo` (409) | 60 | 100% |  |
| `RiftMonsterRepo` (60) | `MonsterDropRepo` (365) | 60 | 100% |  |
| `RiftMonsterRepo` (60) | `MonsterRepo` (409) | 60 | 100% |  |
| `MonumentRewardRepo` (58) | `WorshipWaveRepo` (240) | 58 | 100% |  |
| `MainQuestRepo` (56) | `NpcRepo` (121) | 56 | 100% |  |
| `RiftMonsterRepo` (60) | `CompanionRepo` (174) | 56 | 93% |  |
| `DungeonEnemyRepo` (49) | `EnemyRepo` (409) | 48 | 98% |  |
| `DungeonEnemyRepo` (49) | `MonsterRepo` (409) | 48 | 98% |  |
| _and 66 more of this kind_ | | | | |

## shared input, different subject -- 125 pair(s)

The two read a section in common and key it differently, so the
shared input says nothing about a shared subject.

| Smaller | Larger | Shared | Of the smaller | Note |
| --- | --- | ---: | ---: | --- |
| `JarCollectibleRepo` (40) | `JusticeCaseRepo` (90) | 40 | 100% |  |
| `MineheadOpponentRepo` (32) | `ButtonTaskRepo` (57) | 32 | 100% |  |
| `MeritocracyBonusRepo` (28) | `BallotBonusRepo` (35) | 28 | 100% |  |
| `BraveryEnemyRepo` (25) | `JarCollectibleRepo` (40) | 25 | 100% |  |
| `BraveryEnemyRepo` (25) | `JusticeCaseRepo` (90) | 25 | 100% |  |
| `GambitBonusRepo` (19) | `BraveryEnemyRepo` (25) | 19 | 100% |  |
| `GambitBonusRepo` (19) | `JarCollectibleRepo` (40) | 19 | 100% |  |
| `GambitBonusRepo` (19) | `JusticeCaseRepo` (90) | 19 | 100% |  |
| `BolaiaStudyRepo` (18) | `BraveryEnemyRepo` (25) | 18 | 100% |  |
| `BolaiaStudyRepo` (18) | `GambitBonusRepo` (19) | 18 | 100% |  |
| `BolaiaStudyRepo` (18) | `JarCollectibleRepo` (40) | 18 | 100% |  |
| `BolaiaStudyRepo` (18) | `JusticeCaseRepo` (90) | 18 | 100% |  |
| `HoleMeasurementRepo` (17) | `BolaiaStudyRepo` (18) | 17 | 100% |  |
| `HoleMeasurementRepo` (17) | `BraveryEnemyRepo` (25) | 17 | 100% |  |
| `HoleMeasurementRepo` (17) | `GambitBonusRepo` (19) | 17 | 100% |  |
| `HoleMeasurementRepo` (17) | `JarCollectibleRepo` (40) | 17 | 100% |  |
| `HoleMeasurementRepo` (17) | `JusticeCaseRepo` (90) | 17 | 100% |  |
| `ResearchPostyNoteRepo` (14) | `ButtonTaskRepo` (57) | 14 | 100% |  |
| `ResearchPostyNoteRepo` (14) | `MineheadOpponentRepo` (32) | 14 | 100% |  |
| `EventShopLineupRepo` (12) | `AnvilPointCostRepo` (26) | 12 | 100% |  |
| `SneakingFloorRepo` (12) | `BallotBonusRepo` (35) | 12 | 100% |  |
| `SneakingFloorRepo` (12) | `MeritocracyBonusRepo` (28) | 12 | 100% |  |
| `SneakingFloorRepo` (12) | `SneakingTwinRepo` (12) | 12 | 100% | identical keys |
| `SneakingTwinRepo` (12) | `BallotBonusRepo` (35) | 12 | 100% |  |
| `SneakingTwinRepo` (12) | `MeritocracyBonusRepo` (28) | 12 | 100% |  |
| `CrossoverRewardRepo` (10) | `AnvilPointCostRepo` (26) | 10 | 100% |  |
| `CrossoverRewardRepo` (10) | `EventShopLineupRepo` (12) | 10 | 100% |  |
| `JarTypeRepo` (10) | `BolaiaStudyRepo` (18) | 10 | 100% |  |
| `JarTypeRepo` (10) | `BraveryEnemyRepo` (25) | 10 | 100% |  |
| `JarTypeRepo` (10) | `GambitBonusRepo` (19) | 10 | 100% |  |
| `JarTypeRepo` (10) | `HoleMeasurementRepo` (17) | 10 | 100% |  |
| `JarTypeRepo` (10) | `JarCollectibleRepo` (40) | 10 | 100% |  |
| `JarTypeRepo` (10) | `JusticeCaseRepo` (90) | 10 | 100% |  |
| `JarTypeRepo` (10) | `WellSedimentRepo` (10) | 10 | 100% | identical keys |
| `WellSedimentRepo` (10) | `BolaiaStudyRepo` (18) | 10 | 100% |  |
| `WellSedimentRepo` (10) | `BraveryEnemyRepo` (25) | 10 | 100% |  |
| `WellSedimentRepo` (10) | `GambitBonusRepo` (19) | 10 | 100% |  |
| `WellSedimentRepo` (10) | `HoleMeasurementRepo` (17) | 10 | 100% |  |
| `WellSedimentRepo` (10) | `JarCollectibleRepo` (40) | 10 | 100% |  |
| `WellSedimentRepo` (10) | `JusticeCaseRepo` (90) | 10 | 100% |  |
| `ClamworksPromotionRepo` (9) | `ClamworksUpgradeRepo` (9) | 9 | 100% | identical keys |
| `ClamworksPromotionRepo` (9) | `DancingCoralUpgradeRepo` (9) | 9 | 100% | identical keys |
| `ClamworksPromotionRepo` (9) | `TomeEpilogueBonusRepo` (10) | 9 | 100% |  |
| `ClamworksUpgradeRepo` (9) | `DancingCoralUpgradeRepo` (9) | 9 | 100% | identical keys |
| `ClamworksUpgradeRepo` (9) | `TomeEpilogueBonusRepo` (10) | 9 | 100% |  |
| `DancingCoralUpgradeRepo` (9) | `TomeEpilogueBonusRepo` (10) | 9 | 100% |  |
| `TomeEpilogueBonusRepo` (10) | `SpelunkingElixirRepo` (12) | 9 | 90% |  |
| `DenAmplifierRepo` (8) | `BolaiaStudyRepo` (18) | 8 | 100% |  |
| `DenAmplifierRepo` (8) | `BraveryEnemyRepo` (25) | 8 | 100% |  |
| `DenAmplifierRepo` (8) | `GambitBonusRepo` (19) | 8 | 100% |  |
| `DenAmplifierRepo` (8) | `HoleMeasurementRepo` (17) | 8 | 100% |  |
| `DenAmplifierRepo` (8) | `JarCollectibleRepo` (40) | 8 | 100% |  |
| `DenAmplifierRepo` (8) | `JarTypeRepo` (10) | 8 | 100% |  |
| `DenAmplifierRepo` (8) | `JusticeCaseRepo` (90) | 8 | 100% |  |
| `DenAmplifierRepo` (8) | `WellSedimentRepo` (10) | 8 | 100% |  |
| `GamingPaletteTipRepo` (8) | `ClamworksPromotionRepo` (9) | 8 | 100% |  |
| `GamingPaletteTipRepo` (8) | `ClamworksUpgradeRepo` (9) | 8 | 100% |  |
| `GamingPaletteTipRepo` (8) | `DancingCoralUpgradeRepo` (9) | 8 | 100% |  |
| `GamingPaletteTipRepo` (8) | `TomeEpilogueBonusRepo` (10) | 8 | 100% |  |
| `BellBonusRepo` (7) | `BolaiaStudyRepo` (18) | 7 | 100% |  |
| _and 65 more of this kind_ | | | | |

## coincidence -- 2996 pair(s)

Both are keyed by position and neither has anything else in common.
Two lists of the same length share every key; two lists of different
lengths share the shorter one's. Nothing follows from either.

Listed rather than dropped so that noticing it again costs nobody a
morning.

### Identical key sets

**75 pairs hold exactly the same keys**, which is where a reader stops. Each one is two tables of equal length and nothing more. Screening them for a same-length table that might name the slots turns up the game's options menu for the arena and its `K`/`M`/`B` number suffixes for the bell -- so that screen is wrong more often than it is right, and only a content test settles one.

A further 1 pair(s) of equal length **did** survive a content test and are under *same identity* above, with the evidence in `overrides/names/repo_identity.toml`.

| Smaller | Larger | Shared | Of the smaller | Note |
| --- | --- | ---: | ---: | --- |
| `MineheadOpponentRepo` (32) | `StatueRepo` (32) | 32 | 100% | identical keys |
| `BraveryEnemyRepo` (25) | `WeeklyTaskRepo` (25) | 25 | 100% | identical keys |
| `BolaiaStudyRepo` (18) | `DungeonJobRepo` (18) | 18 | 100% | identical keys |
| `BreedingArenaBonusRepo` (16) | `RiftTaskRepo` (16) | 16 | 100% | identical keys |
| `AlchemyVialLevelRepo` (14) | `EquinoxUpgradeRepo` (14) | 14 | 100% | identical keys |
| `AlchemyVialLevelRepo` (14) | `ResearchPostyNoteRepo` (14) | 14 | 100% | identical keys |
| `EquinoxUpgradeRepo` (14) | `ResearchPostyNoteRepo` (14) | 14 | 100% | identical keys |
| `EmperorBonusRepo` (12) | `EventShopLineupRepo` (12) | 12 | 100% | identical keys |
| `EmperorBonusRepo` (12) | `SneakingFloorRepo` (12) | 12 | 100% | identical keys |
| `EmperorBonusRepo` (12) | `SneakingTwinRepo` (12) | 12 | 100% | identical keys |
| `EventShopLineupRepo` (12) | `SneakingFloorRepo` (12) | 12 | 100% | identical keys |
| `EventShopLineupRepo` (12) | `SneakingTwinRepo` (12) | 12 | 100% | identical keys |
| `CrossoverRewardRepo` (10) | `HarpNoteRepo` (10) | 10 | 100% | identical keys |
| `CrossoverRewardRepo` (10) | `JarTypeRepo` (10) | 10 | 100% | identical keys |
| `CrossoverRewardRepo` (10) | `TomeEpilogueBonusRepo` (10) | 10 | 100% | identical keys |
| `CrossoverRewardRepo` (10) | `WellSedimentRepo` (10) | 10 | 100% | identical keys |
| `HarpNoteRepo` (10) | `JarTypeRepo` (10) | 10 | 100% | identical keys |
| `HarpNoteRepo` (10) | `TomeEpilogueBonusRepo` (10) | 10 | 100% | identical keys |
| `HarpNoteRepo` (10) | `WellSedimentRepo` (10) | 10 | 100% | identical keys |
| `JarTypeRepo` (10) | `TomeEpilogueBonusRepo` (10) | 10 | 100% | identical keys |
| `TomeEpilogueBonusRepo` (10) | `WellSedimentRepo` (10) | 10 | 100% | identical keys |
| `CarryCapacityRepo` (9) | `ClamworksPromotionRepo` (9) | 9 | 100% | identical keys |
| `CarryCapacityRepo` (9) | `ClamworksUpgradeRepo` (9) | 9 | 100% | identical keys |
| `CarryCapacityRepo` (9) | `DancingCoralUpgradeRepo` (9) | 9 | 100% | identical keys |
| `CarryCapacityRepo` (9) | `GamingMutationRepo` (9) | 9 | 100% | identical keys |
| `CarryCapacityRepo` (9) | `OrionUpgradeRepo` (9) | 9 | 100% | identical keys |
| `CarryCapacityRepo` (9) | `PenPalsBonusRepo` (9) | 9 | 100% | identical keys |
| `ClamworksPromotionRepo` (9) | `GamingMutationRepo` (9) | 9 | 100% | identical keys |
| `ClamworksPromotionRepo` (9) | `OrionUpgradeRepo` (9) | 9 | 100% | identical keys |
| `ClamworksPromotionRepo` (9) | `PenPalsBonusRepo` (9) | 9 | 100% | identical keys |
| `ClamworksUpgradeRepo` (9) | `GamingMutationRepo` (9) | 9 | 100% | identical keys |
| `ClamworksUpgradeRepo` (9) | `OrionUpgradeRepo` (9) | 9 | 100% | identical keys |
| `ClamworksUpgradeRepo` (9) | `PenPalsBonusRepo` (9) | 9 | 100% | identical keys |
| `DancingCoralUpgradeRepo` (9) | `GamingMutationRepo` (9) | 9 | 100% | identical keys |
| `DancingCoralUpgradeRepo` (9) | `OrionUpgradeRepo` (9) | 9 | 100% | identical keys |
| `DancingCoralUpgradeRepo` (9) | `PenPalsBonusRepo` (9) | 9 | 100% | identical keys |
| `GamingMutationRepo` (9) | `OrionUpgradeRepo` (9) | 9 | 100% | identical keys |
| `GamingMutationRepo` (9) | `PenPalsBonusRepo` (9) | 9 | 100% | identical keys |
| `OrionUpgradeRepo` (9) | `PenPalsBonusRepo` (9) | 9 | 100% | identical keys |
| `DenAmplifierRepo` (8) | `GamingPaletteTipRepo` (8) | 8 | 100% | identical keys |
| `DenAmplifierRepo` (8) | `SummoningUnitRepo` (8) | 8 | 100% | identical keys |
| `DenAmplifierRepo` (8) | `WorshipTotemRepo` (8) | 8 | 100% | identical keys |
| `GamingPaletteTipRepo` (8) | `SummoningUnitRepo` (8) | 8 | 100% | identical keys |
| `GamingPaletteTipRepo` (8) | `WorshipTotemRepo` (8) | 8 | 100% | identical keys |
| `SummoningUnitRepo` (8) | `WorshipTotemRepo` (8) | 8 | 100% | identical keys |
| `BellBonusRepo` (7) | `PoppyBonusRepo` (7) | 7 | 100% | identical keys |
| `BellBonusRepo` (7) | `RiftConstructMasteryRepo` (7) | 7 | 100% | identical keys |
| `BellBonusRepo` (7) | `TaskUnlockRepo` (7) | 7 | 100% | identical keys |
| `HarpStringRepo` (7) | `PoppyBonusRepo` (7) | 7 | 100% | identical keys |
| `HarpStringRepo` (7) | `RiftConstructMasteryRepo` (7) | 7 | 100% | identical keys |
| `HarpStringRepo` (7) | `TaskUnlockRepo` (7) | 7 | 100% | identical keys |
| `PoppyBonusRepo` (7) | `RiftConstructMasteryRepo` (7) | 7 | 100% | identical keys |
| `PoppyBonusRepo` (7) | `TaskUnlockRepo` (7) | 7 | 100% | identical keys |
| `RiftConstructMasteryRepo` (7) | `TaskUnlockRepo` (7) | 7 | 100% | identical keys |
| `BellMethodRepo` (6) | `CoralKidUpgradeRepo` (6) | 6 | 100% | identical keys |
| `BellMethodRepo` (6) | `CoralReefUpgradeRepo` (6) | 6 | 100% | identical keys |
| `BellMethodRepo` (6) | `ForgeUpgradeRepo` (6) | 6 | 100% | identical keys |
| `BellMethodRepo` (6) | `OrionBonusRepo` (6) | 6 | 100% | identical keys |
| `BellMethodRepo` (6) | `TomeBonusRepo` (6) | 6 | 100% | identical keys |
| `CoralKidUpgradeRepo` (6) | `CoralReefUpgradeRepo` (6) | 6 | 100% | identical keys |
| `CoralKidUpgradeRepo` (6) | `ForgeUpgradeRepo` (6) | 6 | 100% | identical keys |
| `CoralKidUpgradeRepo` (6) | `OrionBonusRepo` (6) | 6 | 100% | identical keys |
| `CoralKidUpgradeRepo` (6) | `TomeBonusRepo` (6) | 6 | 100% | identical keys |
| `CoralReefUpgradeRepo` (6) | `ForgeUpgradeRepo` (6) | 6 | 100% | identical keys |
| `CoralReefUpgradeRepo` (6) | `OrionBonusRepo` (6) | 6 | 100% | identical keys |
| `CoralReefUpgradeRepo` (6) | `TomeBonusRepo` (6) | 6 | 100% | identical keys |
| `ForgeUpgradeRepo` (6) | `OrionBonusRepo` (6) | 6 | 100% | identical keys |
| `ForgeUpgradeRepo` (6) | `TomeBonusRepo` (6) | 6 | 100% | identical keys |
| `OrionBonusRepo` (6) | `TomeBonusRepo` (6) | 6 | 100% | identical keys |
| `CompanionPoolRepo` (5) | `DailyDigRepo` (5) | 5 | 100% | identical keys |
| `CompanionPoolRepo` (5) | `SailingCaptainBonusRepo` (5) | 5 | 100% | identical keys |
| `CompanionPoolRepo` (5) | `SpelunkingAmberRepo` (5) | 5 | 100% | identical keys |
| `DailyDigRepo` (5) | `SailingCaptainBonusRepo` (5) | 5 | 100% | identical keys |
| `DailyDigRepo` (5) | `SpelunkingAmberRepo` (5) | 5 | 100% | identical keys |
| `SailingCaptainBonusRepo` (5) | `SpelunkingAmberRepo` (5) | 5 | 100% | identical keys |

### The rest, longest overlap first

| Smaller | Larger | Shared | Of the smaller | Note |
| --- | --- | ---: | ---: | --- |
| `MapPortalRepo` (327) | `TalentDetailRepo` (680) | 327 | 100% |  |
| `MapPortalRepo` (327) | `TalentRepo` (680) | 327 | 100% |  |
| `MapSceneRepo` (327) | `TalentDetailRepo` (680) | 327 | 100% |  |
| `MapSceneRepo` (327) | `TalentRepo` (680) | 327 | 100% |  |
| `ResearchGridBonusRepo` (240) | `MapPortalRepo` (327) | 240 | 100% |  |
| `ResearchGridBonusRepo` (240) | `MapSceneRepo` (327) | 240 | 100% |  |
| `ResearchGridBonusRepo` (240) | `TalentDetailRepo` (680) | 240 | 100% |  |
| `ResearchGridBonusRepo` (240) | `TalentRepo` (680) | 240 | 100% |  |
| `SteamAchievementRepo` (130) | `MapPortalRepo` (327) | 130 | 100% |  |
| `SteamAchievementRepo` (130) | `MapSceneRepo` (327) | 130 | 100% |  |
| `SteamAchievementRepo` (130) | `ResearchGridBonusRepo` (240) | 130 | 100% |  |
| `SteamAchievementRepo` (130) | `TalentDetailRepo` (680) | 130 | 100% |  |
| `SteamAchievementRepo` (130) | `TalentRepo` (680) | 130 | 100% |  |
| `GuildIconRepo` (123) | `MapPortalRepo` (327) | 123 | 100% |  |
| `GuildIconRepo` (123) | `MapSceneRepo` (327) | 123 | 100% |  |
| `GuildIconRepo` (123) | `ResearchGridBonusRepo` (240) | 123 | 100% |  |
| `GuildIconRepo` (123) | `SteamAchievementRepo` (130) | 123 | 100% |  |
| `GuildIconRepo` (123) | `TalentDetailRepo` (680) | 123 | 100% |  |
| `GuildIconRepo` (123) | `TalentRepo` (680) | 123 | 100% |  |
| `EtcBonusRepo` (107) | `GuildIconRepo` (123) | 107 | 100% |  |
| `EtcBonusRepo` (107) | `MapPortalRepo` (327) | 107 | 100% |  |
| `EtcBonusRepo` (107) | `MapSceneRepo` (327) | 107 | 100% |  |
| `EtcBonusRepo` (107) | `ResearchGridBonusRepo` (240) | 107 | 100% |  |
| `EtcBonusRepo` (107) | `SteamAchievementRepo` (130) | 107 | 100% |  |
| `EtcBonusRepo` (107) | `TalentDetailRepo` (680) | 107 | 100% |  |
| `EtcBonusRepo` (107) | `TalentRepo` (680) | 107 | 100% |  |
| `CardBonusRepo` (101) | `EtcBonusRepo` (107) | 101 | 100% |  |
| `CardBonusRepo` (101) | `GuildIconRepo` (123) | 101 | 100% |  |
| `CardBonusRepo` (101) | `MapPortalRepo` (327) | 101 | 100% |  |
| `CardBonusRepo` (101) | `MapSceneRepo` (327) | 101 | 100% |  |
| `CardBonusRepo` (101) | `ResearchGridBonusRepo` (240) | 101 | 100% |  |
| `CardBonusRepo` (101) | `SteamAchievementRepo` (130) | 101 | 100% |  |
| `CardBonusRepo` (101) | `TalentDetailRepo` (680) | 101 | 100% |  |
| `CardBonusRepo` (101) | `TalentRepo` (680) | 101 | 100% |  |
| `ConstructionFlagRequirementRepo` (96) | `GuildIconRepo` (123) | 96 | 100% |  |
| `ConstructionFlagRequirementRepo` (96) | `MapPortalRepo` (327) | 96 | 100% |  |
| `ConstructionFlagRequirementRepo` (96) | `MapSceneRepo` (327) | 96 | 100% |  |
| `ConstructionFlagRequirementRepo` (96) | `ResearchGridBonusRepo` (240) | 96 | 100% |  |
| `ConstructionFlagRequirementRepo` (96) | `SteamAchievementRepo` (130) | 96 | 100% |  |
| `ConstructionFlagRequirementRepo` (96) | `TalentDetailRepo` (680) | 96 | 100% |  |
| `ConstructionFlagRequirementRepo` (96) | `TalentRepo` (680) | 96 | 100% |  |
| `ConstructionFlagRequirementRepo` (96) | `CardBonusRepo` (101) | 95 | 99% |  |
| `ConstructionFlagRequirementRepo` (96) | `EtcBonusRepo` (107) | 95 | 99% |  |
| `JusticeCaseRepo` (90) | `ConstructionFlagRequirementRepo` (96) | 90 | 100% |  |
| `JusticeCaseRepo` (90) | `GuildIconRepo` (123) | 90 | 100% |  |
| `JusticeCaseRepo` (90) | `MapPortalRepo` (327) | 90 | 100% |  |
| `JusticeCaseRepo` (90) | `MapSceneRepo` (327) | 90 | 100% |  |
| `JusticeCaseRepo` (90) | `ResearchGridBonusRepo` (240) | 90 | 100% |  |
| `JusticeCaseRepo` (90) | `SteamAchievementRepo` (130) | 90 | 100% |  |
| `JusticeCaseRepo` (90) | `TalentDetailRepo` (680) | 90 | 100% |  |
| `JusticeCaseRepo` (90) | `TalentRepo` (680) | 90 | 100% |  |
| `JusticeCaseRepo` (90) | `CardBonusRepo` (101) | 89 | 99% |  |
| `JusticeCaseRepo` (90) | `EtcBonusRepo` (107) | 89 | 99% |  |
| `RoyalResourceRepo` (80) | `ConstructionFlagRequirementRepo` (96) | 80 | 100% |  |
| `RoyalResourceRepo` (80) | `GuildIconRepo` (123) | 80 | 100% |  |
| `RoyalResourceRepo` (80) | `JusticeCaseRepo` (90) | 80 | 100% |  |
| `RoyalResourceRepo` (80) | `MapPortalRepo` (327) | 80 | 100% |  |
| `RoyalResourceRepo` (80) | `MapSceneRepo` (327) | 80 | 100% |  |
| `RoyalResourceRepo` (80) | `ResearchGridBonusRepo` (240) | 80 | 100% |  |
| `RoyalResourceRepo` (80) | `SteamAchievementRepo` (130) | 80 | 100% |  |
| _and 2936 more of this kind_ | | | | |

## Shared by name and not by key -- 76 pair(s)

**Everything above compares keys, and a key comparison cannot see two repositories that describe the same things and key them differently.** The talent tables are the case that matters: the talent list keys by position, the attack moves key by the move's name, and 92 of the 93 moves are a talent -- while the two share not one key. On keys alone that family reads as unrelated.

So the same sweep runs again over every name a row goes by -- its key and its `internalName`, `displayName`, `name` or `petId` -- with numbers refused for the same reason as before. Listed here are the pairs that reach the threshold on names and do not reach it on keys.

**31 of the 76 are `AssetRepo`**, and those are a reference rather than a shared subject: a picture is named after the thing it depicts, so the art catalogue names most of the game without being about any of it. They are listed rather than filtered, because the rule that would drop them is the kind of special case that later drops something real.

| Smaller | Larger | Shared | Of the smaller | Note |
| --- | --- | ---: | ---: | --- |
| `ItemRepo` (4770) | `DisplayNameRepo` (9021) | 4763 | 100% |  |
| `SpecificItemRepo` (4772) | `DisplayNameRepo` (9021) | 4763 | 100% |  |
| `SpecificItemRepo` (4772) | `AssetRepo` (39955) | 4703 | 99% |  |
| `ItemRepo` (4770) | `AssetRepo` (39955) | 4701 | 99% |  |
| `ItemDetailRepo` (4500) | `DisplayNameRepo` (9021) | 4490 | 100% |  |
| `ItemDetailRepo` (4500) | `AssetRepo` (39955) | 4430 | 98% |  |
| `SlabItemOrderRepo` (3837) | `DisplayNameRepo` (9021) | 3837 | 100% |  |
| `SlabItemOrderRepo` (3837) | `AssetRepo` (39955) | 3795 | 99% |  |
| `ItemSourceRepo` (3817) | `AssetRepo` (39955) | 3778 | 99% |  |
| `ItemSourceRepo` (3817) | `DisplayNameRepo` (9021) | 3744 | 98% |  |
| `DetDropsRepo` (1608) | `DisplayNameRepo` (9021) | 1564 | 97% |  |
| `DetDropsRepo` (1608) | `AssetRepo` (39955) | 1563 | 97% |  |
| `ItemUsageRepo` (1217) | `DisplayNameRepo` (9021) | 1217 | 100% |  |
| `ItemUsageRepo` (1217) | `AssetRepo` (39955) | 1213 | 100% |  |
| `AnvilRecipeRepo` (818) | `AssetRepo` (39955) | 818 | 100% |  |
| `AnvilRecipeRepo` (818) | `DisplayNameRepo` (9021) | 818 | 100% |  |
| `EnemyRepo` (770) | `DisplayNameRepo` (9021) | 769 | 100% |  |
| `MonsterRepo` (770) | `DisplayNameRepo` (9021) | 769 | 100% |  |
| `MonsterDropRepo` (678) | `DisplayNameRepo` (9021) | 666 | 98% |  |
| `ItemCodeGrantRepo` (585) | `DisplayNameRepo` (9021) | 585 | 100% |  |
| `ItemCodeGrantRepo` (585) | `AssetRepo` (39955) | 552 | 94% |  |
| `CardRepo` (546) | `DisplayNameRepo` (9021) | 546 | 100% |  |
| `CardDropChanceRepo` (456) | `AssetRepo` (39955) | 456 | 100% |  |
| `CardDropChanceRepo` (456) | `DisplayNameRepo` (9021) | 456 | 100% |  |
| `TalentDetailRepo` (389) | `AssetRepo` (39955) | 388 | 100% |  |
| `TalentRepo` (389) | `AssetRepo` (39955) | 388 | 100% |  |
| `CompanionRepo` (339) | `DisplayNameRepo` (9021) | 336 | 99% |  |
| `EnemyNavRepo` (287) | `DisplayNameRepo` (9021) | 287 | 100% |  |
| `MonsterMapRepo` (221) | `DisplayNameRepo` (9021) | 220 | 100% |  |
| `DeathNoteMonsterRepo` (194) | `DisplayNameRepo` (9021) | 194 | 100% |  |
| `StorageOrderRepo` (171) | `AssetRepo` (39955) | 162 | 95% |  |
| `StorageOrderRepo` (171) | `DisplayNameRepo` (9021) | 162 | 95% |  |
| `MapLayoutRepo` (161) | `AssetRepo` (39955) | 161 | 100% |  |
| `BreedingPetRepo` (133) | `DisplayNameRepo` (9021) | 132 | 99% |  |
| `BreedingPetStatRepo` (133) | `DisplayNameRepo` (9021) | 132 | 99% |  |
| `GuildIconRepo` (123) | `AssetRepo` (39955) | 123 | 100% |  |
| `NpcRepo` (122) | `DisplayNameRepo` (9021) | 121 | 99% |  |
| `RiftMonsterRepo` (117) | `DisplayNameRepo` (9021) | 117 | 100% |  |
| `NpcHeadRepo` (116) | `DisplayNameRepo` (9021) | 115 | 99% |  |
| `AccountWideQuestRepo` (95) | `QuestNameRepo` (952) | 95 | 100% |  |
| `ActiveTalentRepo` (93) | `AssetRepo` (39955) | 92 | 99% |  |
| `ActiveTalentRepo` (93) | `TalentDetailRepo` (389) | 92 | 99% |  |
| `ActiveTalentRepo` (93) | `TalentRepo` (389) | 92 | 99% |  |
| `DungeonEnemyRepo` (90) | `DisplayNameRepo` (9021) | 89 | 99% |  |
| `AlchemyVialRepo` (86) | `AlchemyBubbleRepo` (463) | 86 | 100% |  |
| `SteamAchievementRepo` (60) | `AchievementRepo` (269) | 60 | 100% |  |
| `MainQuestRepo` (56) | `DisplayNameRepo` (9021) | 56 | 100% |  |
| `DungeonKeychainBonusRepo` (50) | `AssetRepo` (39955) | 50 | 100% |  |
| `DungeonKeychainBonusRepo` (50) | `DisplayNameRepo` (9021) | 50 | 100% |  |
| `DungeonItemRepo` (48) | `AssetRepo` (39955) | 48 | 100% |  |
| `JadeEmporiumUpgradeRepo` (48) | `AssetRepo` (39955) | 47 | 98% |  |
| `BossDetailRepo` (36) | `AssetRepo` (39955) | 36 | 100% |  |
| `BossDetailRepo` (36) | `DisplayNameRepo` (9021) | 36 | 100% |  |
| `CompassTitanRepo` (35) | `AssetRepo` (39955) | 35 | 100% |  |
| `ConstructionBuildingRepo` (27) | `AssetRepo` (39955) | 27 | 100% |  |
| `AnvilProductionRepo` (26) | `DisplayNameRepo` (9021) | 26 | 100% |  |
| `AnvilProductionRepo` (26) | `AssetRepo` (39955) | 25 | 96% |  |
| `TrappingCritterRepo` (22) | `AssetRepo` (39955) | 22 | 100% |  |
| `TrappingCritterRepo` (22) | `DisplayNameRepo` (9021) | 22 | 100% |  |
| `PoppyUpgradeRepo` (20) | `OrionFeatherRepo` (29) | 20 | 100% |  |
| _and 16 more_ | | | | |

## Sections more than one repository reads -- 59

Shared input is the weakest signal here, and this is the measurement of how weak. **57 of the 59 sections below are read by repositories that do not have one key in common**: they take different rows, or different columns of the same rows, and mean different things by them.

| Section | Read by | Keys they all hold |
| --- | --- | ---: |
| `HolesInfo` | `BellBonusRepo`, `BellMethodRepo`, `BolaiaStudyRepo`, `BraveryEnemyRepo`, `BraveryLineRepo`, `CosmoUpgradeRepo`, `DenAmplifierRepo`, `GambitBonusRepo`, `HarpStringRepo`, `HoleBuildingRepo`, `HoleMeasurementRepo`, `JarCollectibleRepo`, `JarTypeRepo`, `JusticeCaseRepo`, `MonumentRewardRepo`, `MonumentUnlockRepo`, `WellSedimentRepo` | 0 |
| `Spelunky` | `BigFishBonusRepo`, `BubbaBonusRepo`, `BubbaGiftRepo`, `ClamworksPromotionRepo`, `ClamworksUpgradeRepo`, `CoralKidUpgradeRepo`, `CoralReefFishRepo`, `DancingCoralUpgradeRepo`, `GamingPaletteTipRepo`, `SpelunkingElixirRepo`, `SpelunkingHaulRepo`, `SpelunkingTunnelRepo`, `TextMarkReadoutRepo`, `TomeEpilogueBonusRepo` | 0 |
| `_customblocks` | `AnvilPointCostRepo`, `CardPackRepo`, `CompanionLegacyOddsFacts`, `CompanionOddsRepo`, `CrossoverRewardRepo`, `DailyDigRepo`, `EventBoxDropRepo`, `EventBoxRepo`, `EventMinigamePrizeRepo`, `EventShopLineupRepo`, `ItemUseOutcomeRepo`, `RiftConstructMasteryRepo`, `RiftSkillMasteryRepo`, `RunningEventRepo` | 0 |
| `NinjaInfo` | `BallotBonusRepo`, `EventShopUpgradeRepo`, `FarmingLandRankUpgradeRepo`, `LabBonusRepo`, `MeritocracyBonusRepo`, `SneakingFloorRepo`, `SneakingTwinRepo`, `TextMarkReadoutRepo`, `TomeBonusRepo`, `TomeLineRepo` | 0 |
| `Research` | `ArmoryUpgradeRepo`, `ButtonTaskRepo`, `FarmingStickerRepo`, `MineheadOpponentRepo`, `ResearchPostyNoteRepo`, `ResearchShapeRepo`, `SushiRepo`, `SushiStationUpgradeRepo`, `TextMarkReadoutRepo` | 0 |
| `Owlz` | `OrionBonusRepo`, `OrionFeatherRepo`, `OrionUpgradeRepo`, `PoppyBonusRepo`, `PoppyUpgradeRepo`, `TextMarkReadoutRepo` | 0 |
| `AlchemyDescription` | `AlchemyBubbleRepo`, `AlchemyVialRepo`, `TextMarkReadoutRepo` | 0 |
| `AlchemyVialQTYreq` | `AlchemyBubbleRepo`, `AlchemyVialLevelRepo`, `AlchemyVialRepo` | 0 |
| `RiftStuff` | `RiftBonusRepo`, `RiftMonsterRepo`, `RiftTaskRepo` | 0 |
| `SpelunkUpg` | `SpelunkingAmberRepo`, `SpelunkingUpgradeRepo`, `TextMarkReadoutRepo` | 0 |
| `TowerInfo` | `ConstructionBuildingRepo`, `DancingCoralUpgradeRepo`, `TextMarkReadoutRepo` | 0 |
| `AlchemyVialItemsPCT` | `AlchemyBubbleRepo`, `AlchemyVialRepo` | 0 |
| `ArcaneUpg` | `TesseractUpgradeRepo`, `TextMarkReadoutRepo` | 0 |
| `ArmoryUpg` | `ArmoryUpgradeRepo`, `TextMarkReadoutRepo` | 0 |
| `ArtifactInfo` | `SailingArtifactRepo`, `TextMarkReadoutRepo` | 0 |
| `AtomInfo` | `AtomColliderRepo`, `TextMarkReadoutRepo` | 0 |
| `BubbaUpg` | `BubbaUpgradeRepo`, `TextMarkReadoutRepo` | 0 |
| `ClassNames` | `GameClassRepo`, `TalentTreeRepo` | 28 |
| `CompassUpg` | `CompassUpgradeRepo`, `TextMarkReadoutRepo` | 0 |
| `CoralReef` | `CoralReefUpgradeRepo`, `TextMarkReadoutRepo` | 0 |
| `CosmoUpgrades` | `CosmoUpgradeRepo`, `TextMarkReadoutRepo` | 0 |
| `DreamUpg` | `EquinoxUpgradeRepo`, `TextMarkReadoutRepo` | 0 |
| `DungMobs` | `CardDropChanceRepo`, `DungeonEnemyRepo` | 0 |
| `EmperorBon` | `EmperorBonusRepo`, `TextMarkReadoutRepo` | 0 |
| `EquipmentSets` | `EquipmentSetMemberRepo`, `EquipmentSetRepo` | 0 |
| `FishPools` | `CardDropChanceRepo`, `FishingPoolRepo` | 0 |
| `GamingBoxes` | `GamingBoxRepo`, `GamingImportRepo` | 0 |
| `GamingPalette` | `GamingPaletteRepo`, `TextMarkReadoutRepo` | 0 |
| `GamingUpg` | `GamingSuperbitRepo`, `TextMarkReadoutRepo` | 0 |
| `GodsInfo` | `DivinityGodRepo`, `TextMarkReadoutRepo` | 0 |
| `GrimoireUpg` | `GrimoireUpgradeRepo`, `TextMarkReadoutRepo` | 0 |
| `GuildBonuses` | `GuildBonusRepo`, `TextMarkReadoutRepo` | 0 |
| `HolesBuildings` | `HoleBuildingRepo`, `TextMarkReadoutRepo` | 0 |
| `JewelDesc` | `LabJewelRepo`, `TextMarkReadoutRepo` | 0 |
| `LampWishes` | `LampWishRepo`, `TextMarkReadoutRepo` | 0 |
| `LegendTalents` | `LegendTalentRepo`, `TextMarkReadoutRepo` | 0 |
| `MapAFKtarget` | `MapRepo`, `MonsterMapRepo` | 1 |
| `MarketExoticInfo` | `ExoticMarketUpgradeRepo`, `TextMarkReadoutRepo` | 0 |
| `MarketInfo` | `FarmingMarketUpgradeRepo`, `TextMarkReadoutRepo` | 0 |
| `MineheadUPG` | `MineheadUpgradeRepo`, `TextMarkReadoutRepo` | 0 |
| `MonsterDrops` | `CardDropChanceRepo`, `MonsterDropRepo` | 0 |
| `NinjaUpg` | `SneakingUpgradeRepo`, `TextMarkReadoutRepo` | 0 |
| `OrbletMarket` | `OrbletMarketUpgradeRepo`, `TextMarkReadoutRepo` | 0 |
| `PetUpgradeINFO` | `BreedingUpgradeRepo`, `TextMarkReadoutRepo` | 0 |
| `RANDOlist` | `NpcHeadRepo`, `RandoListRepo` | 0 |
| `RandoListo2` | `CoveUpgradeRepo`, `RandoListo2Repo` | 0 |
| `ResGridSquares` | `ResearchGridBonusRepo`, `TextMarkReadoutRepo` | 0 |
| `ShrineInfo` | `ConstructionShrineRepo`, `TextMarkReadoutRepo` | 0 |
| `SpelunkChapters` | `SpelunkingChapterRepo`, `TextMarkReadoutRepo` | 0 |
| `StarQuests` | `StarChartConstellationRepo`, `TextMarkReadoutRepo` | 0 |
| `SummonUPG` | `SummoningUpgradeRepo`, `TextMarkReadoutRepo` | 0 |
| `SushiUPG` | `SushiStationUpgradeRepo`, `TextMarkReadoutRepo` | 0 |
| `TalentDescriptions` | `TalentDetailRepo`, `TextMarkReadoutRepo` | 0 |
| `TalentIconNames` | `TalentDetailRepo`, `TalentLibraryVipRepo` | 0 |
| `TalentOrder` | `TalentLibraryVipRepo`, `TalentTreeRepo` | 0 |
| `TaskShopDesc` | `TaskShopUpgradeRepo`, `TextMarkReadoutRepo` | 0 |
| `TraitDescriptions` | `DungeonTraitRepo`, `TextMarkReadoutRepo` | 0 |
| `UpgradeVault` | `TextMarkReadoutRepo`, `VaultUpgradeRepo` | 0 |
| `ZenithMarket` | `TextMarkReadoutRepo`, `ZenithMarketUpgradeRepo` | 0 |

## Export folders holding more than one repository -- 20

`category` says which folder a repository's JSON is written to. It is an output folder and not a statement that the files in it are about one thing, and that is the easiest confusion to fall into here: **4 of the 20 folders below hold repositories that do not share a single key.**

`Talents` is the one to know. Four repositories are written there and a fifth, `LegendTalentRepo`, is written under `Worlds/7`. The five read four different sections, and the only pair with any subject in common is `TalentEnhancementRepo` inside `TalentRepo` -- eleven rows, keyed by the talent id the game itself puts on them. They share a subject and not an array, so somebody after everything known about one talent still opens five files, and the fix for that is a cross-reference rather than a merge.

| Folder | Repositories | Pairs sharing a key | Largest shared |
| --- | ---: | ---: | ---: |
| `Arcade` | 2 | 0 | 0 |
| `Cards` | 3 | 0 | 0 |
| `Dungeon` | 9 | 1 | 18 |
| `Enemies` | 9 | 15 | 409 |
| `Events` | 8 | 3 | 10 |
| `Item` | 21 | 64 | 2461 |
| `Misc` | 50 | 106 | 327 |
| `Misc/BonusMap` | 3 | 3 | 101 |
| `Misc/Equinox` | 2 | 1 | 14 |
| `Misc/WeeklyBoss` | 3 | 0 | 0 |
| `Npc` | 5 | 4 | 115 |
| `Talents` | 5 | 3 | 680 |
| `Worlds/1` | 4 | 1 | 6 |
| `Worlds/2` | 7 | 0 | 0 |
| `Worlds/3` | 12 | 8 | 11 |
| `Worlds/4` | 16 | 9 | 68 |
| `Worlds/5` | 15 | 6 | 8 |
| `Worlds/5/Hole` | 22 | 97 | 46 |
| `Worlds/6` | 16 | 15 | 12 |
| `Worlds/7` | 35 | 144 | 57 |

## Every repository compared -- 249

**140 appear in a pair above and 109 do not.** A repository that overlaps nothing is the ordinary case and the one this table exists to show: without it, a repository the sweep never reached would read exactly like one that reached it and found nothing.

| Repository | Rows | Key | In pairs |
| --- | ---: | --- | ---: |
| `AccountWideQuestRepo` | 95 | name | 0 |
| `AchievementRepo` | 268 | name | 0 |
| `ActiveTalentRepo` | 93 | name | 0 |
| `AlchemyBubbleRepo` | 232 | name | 0 |
| `AlchemySigilRepo` | 24 | name | 0 |
| `AlchemyVialLevelRepo` | 14 | position | 80 |
| `AlchemyVialRepo` | 86 | name | 0 |
| `AnvilPointCostRepo` | 26 | position | 80 |
| `AnvilProductionRepo` | 14 | name | 4 |
| `AnvilRecipeRepo` | 410 | name | 5 |
| `ArcadeBonusRepo` | 72 | name | 0 |
| `ArcadeRewardRepo` | 44 | name | 0 |
| `ArmoryUpgradeRepo` | 83 | name | 0 |
| `AssetRepo` | 18390 | name | 0 |
| `AtomColliderRepo` | 15 | name | 0 |
| `BallotBonusRepo` | 35 | position | 81 |
| `BehaviourRepo` | 248 | name | 0 |
| `BellActionRepo` | 4 | name | 0 |
| `BellBonusRepo` | 7 | position | 74 |
| `BellMethodRepo` | 6 | position | 74 |
| `BigFishBonusRepo` | 7 | name | 0 |
| `BogLogGuessRepo` | 13 | position | 52 |
| `BolaiaStudyRepo` | 18 | position | 80 |
| `BossDetailRepo` | 18 | name | 4 |
| `BraveryEnemyRepo` | 25 | position | 80 |
| `BraveryLineRepo` | 30 | name | 0 |
| `BreedingArenaBonusRepo` | 16 | position | 80 |
| `BreedingGeneRepo` | 34 | name | 0 |
| `BreedingInfiniteTerritoryRepo` | 50 | position | 81 |
| `BreedingPetRepo` | 68 | name | 3 |
| `BreedingPetStatRepo` | 68 | name | 3 |
| `BreedingTerritoryFightRepo` | 27 | name | 0 |
| `BreedingUpgradeRepo` | 13 | name | 0 |
| `BribeRepo` | 41 | name | 0 |
| `BubbaBonusRepo` | 7 | position | 63 |
| `BubbaGiftRepo` | 6 | name | 0 |
| `BubbaUpgradeRepo` | 28 | name | 0 |
| `ButtonTaskRepo` | 57 | position | 81 |
| `CardBonusRepo` | 101 | position | 53 |
| `CardDropChanceRepo` | 228 | name | 4 |
| `CardPackRepo` | 920 | name | 0 |
| `CardRepo` | 273 | name | 1 |
| `CardSetBonusRepo` | 13 | position | 80 |
| `CardSetRepo` | 13 | name | 0 |
| `CarryCapacityRepo` | 9 | position | 76 |
| `CharacterSlotRepo` | 38 | position | 81 |
| `ClamworksPromotionRepo` | 9 | position | 76 |
| `ClamworksUpgradeRepo` | 9 | position | 76 |
| `ColosseumRepo` | 6 | name | 0 |
| `CompanionBundleRepo` | 19 | position | 5 |
| `CompanionLegacyOddsFacts` | 1 | name | 0 |
| `CompanionOddsRepo` | 4 | position | 73 |
| `CompanionPoolRepo` | 5 | position | 74 |
| `CompanionRepo` | 174 | name | 4 |
| `CompassTitanRepo` | 35 | name | 0 |
| `CompassUpgradeRepo` | 173 | name | 0 |
| `ConstructionBuildingRepo` | 27 | name | 1 |
| `ConstructionCogBoostAreaRepo` | 11 | position | 80 |
| `ConstructionFlagRequirementRepo` | 96 | position | 81 |
| `ConstructionShrineRepo` | 9 | name | 1 |
| `CookingMealRepo` | 74 | name | 0 |
| `CoralKidUpgradeRepo` | 6 | position | 74 |
| `CoralReefFishRepo` | 4 | position | 73 |
| `CoralReefUpgradeRepo` | 6 | position | 74 |
| `CosmoUpgradeRepo` | 33 | name | 2 |
| `CoveUpgradeRepo` | 24 | position | 80 |
| `CrossoverRewardRepo` | 10 | position | 80 |
| `DailyDigRepo` | 5 | position | 74 |
| `DancingCoralUpgradeRepo` | 9 | position | 76 |
| `DeathNoteMonsterRepo` | 99 | name | 6 |
| `DenAmplifierRepo` | 8 | position | 75 |
| `DetDropsRepo` | 826 | name | 5 |
| `DialogueLineRepo` | 326 | name | 0 |
| `DisplayNameRepo` | 3257 | name | 0 |
| `DivinityGodRepo` | 10 | name | 0 |
| `DivinityStyleRepo` | 8 | name | 0 |
| `DropTableRepo` | 49 | name | 1 |
| `DropTableSourceRepo` | 44 | name | 2 |
| `DungeonEnemyRepo` | 49 | name | 3 |
| `DungeonEnhancementRepo` | 14 | name | 0 |
| `DungeonFlurboShopRepo` | 15 | name | 5 |
| `DungeonItemRepo` | 48 | name | 0 |
| `DungeonJobRepo` | 18 | position | 80 |
| `DungeonKeychainBonusRepo` | 25 | name | 4 |
| `DungeonPassiveRepo` | 2 | name | 0 |
| `DungeonRoomRepo` | 42 | position | 81 |
| `DungeonTraitRepo` | 9 | name | 0 |
| `EmperorBonusRepo` | 12 | position | 80 |
| `EnemyNavRepo` | 146 | name | 6 |
| `EnemyRepo` | 409 | name | 11 |
| `EquinoxChallengeRepo` | 77 | position | 81 |
| `EquinoxUpgradeRepo` | 14 | position | 80 |
| `EquipmentSetMemberRepo` | 192 | name | 0 |
| `EquipmentSetRepo` | 19 | name | 0 |
| `EtcBonusRepo` | 107 | position | 53 |
| `EventBoxDropRepo` | 1 | name | 0 |
| `EventBoxRepo` | 726 | name | 0 |
| `EventMinigamePrizeRepo` | 30 | name | 0 |
| `EventShopLineupRepo` | 12 | position | 80 |
| `EventShopUpgradeRepo` | 56 | name | 0 |
| `ExoticMarketUpgradeRepo` | 60 | name | 0 |
| `FarmingLandRankUpgradeRepo` | 20 | name | 0 |
| `FarmingMarketUpgradeRepo` | 16 | name | 0 |
| `FarmingSeedRepo` | 7 | name | 0 |
| `FarmingStickerRepo` | 7 | name | 0 |
| `FishingPoolRepo` | 20 | name | 0 |
| `FishingToolkitRepo` | 30 | name | 5 |
| `ForgeUpgradeRepo` | 6 | position | 74 |
| `FountainUpgradeRepo` | 60 | name | 2 |
| `GambitBonusRepo` | 19 | position | 80 |
| `GameAttributeRepo` | 254 | name | 0 |
| `GameClassRepo` | 28 | name | 1 |
| `GamingBoxRepo` | 10 | name | 0 |
| `GamingImportRepo` | 9 | name | 0 |
| `GamingMutationRepo` | 9 | position | 76 |
| `GamingPaletteRepo` | 37 | name | 0 |
| `GamingPaletteTipRepo` | 8 | position | 75 |
| `GamingSuperbitRepo` | 71 | name | 0 |
| `GamingUpgradeRepo` | 3 | name | 0 |
| `GemShopItemRepo` | 111 | name | 0 |
| `GrimoireUpgradeRepo` | 53 | name | 0 |
| `GuildBonusRepo` | 18 | name | 0 |
| `GuildIconRepo` | 123 | position | 81 |
| `GuildTaskRepo` | 20 | name | 0 |
| `HarpNoteRepo` | 10 | position | 80 |
| `HarpStringRepo` | 7 | position | 74 |
| `HoleBuildingRepo` | 107 | name | 0 |
| `HoleMeasurementRepo` | 17 | position | 80 |
| `ItemCodeGrantRepo` | 294 | name | 4 |
| `ItemDetailRepo` | 2461 | name | 20 |
| `ItemEquipNoteRepo` | 7 | name | 5 |
| `ItemRepo` | 2461 | name | 20 |
| `ItemSourceRepo` | 1971 | name | 16 |
| `ItemUsageRepo` | 613 | name | 7 |
| `ItemUseOutcomeRepo` | 31 | name | 0 |
| `JadeEmporiumUpgradeRepo` | 47 | name | 0 |
| `JarCollectibleRepo` | 40 | position | 81 |
| `JarTypeRepo` | 10 | position | 80 |
| `JusticeCaseRepo` | 90 | position | 81 |
| `LabBonusRepo` | 18 | name | 0 |
| `LabChipRepo` | 22 | name | 0 |
| `LabJewelRepo` | 24 | name | 0 |
| `LampWishRepo` | 12 | name | 0 |
| `LegendTalentRepo` | 40 | name | 0 |
| `MainQuestRepo` | 56 | name | 1 |
| `MapLayoutRepo` | 161 | name | 2 |
| `MapNameRepo` | 165 | name | 2 |
| `MapPortalRepo` | 327 | position | 83 |
| `MapRepo` | 165 | name | 2 |
| `MapSceneRepo` | 327 | position | 83 |
| `MeritocracyBonusRepo` | 28 | position | 81 |
| `MineheadOpponentRepo` | 32 | position | 81 |
| `MineheadUpgradeRepo` | 30 | name | 0 |
| `MonsterDropRepo` | 365 | name | 8 |
| `MonsterMapRepo` | 116 | name | 5 |
| `MonsterRepo` | 409 | name | 11 |
| `MonumentRewardRepo` | 58 | name | 3 |
| `MonumentUnlockRepo` | 46 | name | 3 |
| `NpcHeadRepo` | 116 | name | 1 |
| `NpcRepo` | 121 | name | 2 |
| `ObolRarityRepo` | 6 | name | 0 |
| `ObolShapeRepo` | 4 | name | 0 |
| `ObolSlotRepo` | 45 | name | 1 |
| `OccurrenceRepo` | 43 | name | 0 |
| `OrbletMarketUpgradeRepo` | 10 | name | 0 |
| `OrionBonusRepo` | 6 | position | 74 |
| `OrionFeatherRepo` | 29 | name | 0 |
| `OrionUpgradeRepo` | 9 | position | 76 |
| `PenPalsBonusRepo` | 9 | position | 76 |
| `PoppyBonusRepo` | 7 | position | 74 |
| `PoppyUpgradeRepo` | 20 | position | 23 |
| `PostOfficeBoxUpgradeRepo` | 24 | name | 0 |
| `PostOfficeOrderRepo` | 6 | name | 0 |
| `QuestNameRepo` | 348 | name | 0 |
| `RandoListRepo` | 100 | name | 0 |
| `RandoListo2Repo` | 12 | name | 0 |
| `RandomEventRewardRepo` | 7 | name | 4 |
| `RefineryCostRepo` | 9 | name | 6 |
| `ResearchGridBonusRepo` | 240 | position | 82 |
| `ResearchPostyNoteRepo` | 14 | position | 80 |
| `ResearchShapeRepo` | 10 | name | 0 |
| `RiftBonusRepo` | 13 | name | 0 |
| `RiftConstructMasteryRepo` | 7 | position | 74 |
| `RiftMonsterRepo` | 60 | name | 4 |
| `RiftSkillMasteryRepo` | 133 | name | 1 |
| `RiftTaskRepo` | 16 | position | 80 |
| `RoyalResourceRepo` | 80 | position | 81 |
| `RunningEventRepo` | 1 | name | 0 |
| `SailingArtifactRepo` | 41 | name | 0 |
| `SailingCaptainBonusRepo` | 5 | position | 74 |
| `SailingIslandRepo` | 17 | name | 0 |
| `SaltLickRepo` | 6 | name | 7 |
| `SkillRepo` | 20 | name | 0 |
| `SkullShopItemRepo` | 20 | position | 80 |
| `SlabItemOrderRepo` | 1927 | name | 14 |
| `SneakingFloorRepo` | 12 | position | 80 |
| `SneakingItemRepo` | 86 | name | 0 |
| `SneakingMasteryRepo` | 8 | position | 59 |
| `SneakingTwinRepo` | 12 | position | 80 |
| `SneakingUpgradeRepo` | 28 | name | 0 |
| `SpecificItemRepo` | 2461 | name | 20 |
| `SpelunkingAmberRepo` | 5 | position | 74 |
| `SpelunkingChapterRepo` | 6 | name | 0 |
| `SpelunkingDiscoveryRepo` | 115 | name | 0 |
| `SpelunkingElixirRepo` | 12 | position | 52 |
| `SpelunkingHaulRepo` | 12 | name | 0 |
| `SpelunkingTunnelRepo` | 15 | name | 0 |
| `SpelunkingUpgradeRepo` | 68 | name | 0 |
| `StampBonusIndexRepo` | 105 | name | 0 |
| `StampDescriptionRepo` | 3 | name | 0 |
| `StarChartConstellationRepo` | 49 | name | 1 |
| `StarSignRepo` | 94 | name | 0 |
| `StatBonusRepo` | 33 | name | 0 |
| `StatueRepo` | 32 | position | 81 |
| `SteamAchievementRepo` | 130 | position | 81 |
| `SteamAchievementRewardRepo` | 61 | position | 81 |
| `StorageOrderRepo` | 90 | name | 3 |
| `SummoningBattleRepo` | 128 | name | 0 |
| `SummoningUnitRepo` | 8 | position | 75 |
| `SummoningUpgradeRepo` | 81 | name | 0 |
| `SushiRepo` | 63 | name | 0 |
| `SushiStationUpgradeRepo` | 45 | name | 0 |
| `TalentDetailRepo` | 680 | position | 84 |
| `TalentEnhancementRepo` | 11 | position | 2 |
| `TalentLibraryVipRepo` | 7 | name | 0 |
| `TalentRepo` | 680 | position | 84 |
| `TalentTreeRepo` | 33 | name | 1 |
| `TaskRepo` | 113 | name | 0 |
| `TaskShopUpgradeRepo` | 43 | name | 4 |
| `TaskUnlockRepo` | 7 | position | 74 |
| `TesseractUpgradeRepo` | 60 | name | 0 |
| `TextMarkReadoutRepo` | 75 | name | 0 |
| `TomeBonusRepo` | 6 | position | 74 |
| `TomeEpilogueBonusRepo` | 10 | position | 80 |
| `TomeLineRepo` | 121 | name | 0 |
| `TrappingCritterRepo` | 11 | name | 6 |
| `TrappingTrapBoxRepo` | 7 | name | 5 |
| `VaultUpgradeRepo` | 90 | name | 0 |
| `VendorRepo` | 9 | position | 4 |
| `WeeklyBossActionRepo` | 22 | position | 80 |
| `WeeklyBossRepo` | 9 | name | 0 |
| `WeeklyBossShopRepo` | 21 | name | 0 |
| `WeeklyTaskRepo` | 25 | position | 80 |
| `WellSedimentRepo` | 10 | position | 80 |
| `WorshipPrayerRepo` | 19 | name | 0 |
| `WorshipTotemRepo` | 8 | position | 75 |
| `WorshipTowerTraitRepo` | 9 | name | 0 |
| `WorshipWaveRepo` | 240 | name | 6 |
| `ZenithMarketUpgradeRepo` | 11 | name | 0 |

