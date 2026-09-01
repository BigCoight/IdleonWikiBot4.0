# Where repositories overlap, 1.20d

Every pair of the **170 repositories** this build can produce, compared on the keys of the keyed export. **620 pairs** have at least 90% of the smaller one's keys inside the larger's.

**A shared key is only evidence when the key is a name.** Where a repository is keyed by position, any two of them share every key of the shorter one, and nothing follows from it. That is what most of this report is: **499 of the 620 pairs** are positions inside positions.

| Kind | Pairs | What to do with it |
| --- | ---: | --- |
| **same identity** | 6 | one subject, two files -- the merge candidates |
| **already embedded** | 10 | the larger already carries the smaller's rows whole; nothing to build |
| **subset** | 105 | a view of the larger; cross-reference, do not merge |
| **shared input, different subject** | 0 | leave alone |
| **coincidence** | 499 | positions of equal length; leave alone |

## same identity -- 6 pair(s)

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
| `ItemRepo` (2461) | `SpecificItemRepo` (2461) | 2461 | 100% | identical keys |
| `MapPortalsRepo` (327) | `MapSceneRepo` (327) | 327 | 100% | the key is the map |
| `MapNameRepo` (165) | `MapRepo` (165) | 165 | 100% | identical keys |
| `PetRepo` (68) | `PetStatRepo` (68) | 68 | 100% | identical keys |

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
| `TalentDetailRepo` (680) | `TalentRepo` (680) | 680 | 100% | identical keys |
| `RecipeRepo` (410) | `ItemRepo` (2461) | 410 | 100% |  |
| `EnemyRepo` (409) | `MonsterRepo` (409) | 409 | 100% | identical keys |
| `EnemyTableRepo` (365) | `EnemyRepo` (409) | 353 | 97% |  |
| `EnemyNavRepo` (146) | `EnemyRepo` (409) | 146 | 100% |  |
| `MapDataRepo` (116) | `EnemyRepo` (409) | 115 | 99% |  |
| `NpcHeadRepo` (100) | `NpcRepo` (121) | 100 | 100% |  |
| `FishingToolkitRepo` (30) | `SpecificItemRepo` (2461) | 28 | 93% |  |
| `BossDetailRepo` (18) | `EnemyRepo` (409) | 18 | 100% |  |
| `TrapBoxRepo` (7) | `SpecificItemRepo` (2461) | 7 | 100% |  |

### Which field carries which -- 14

Measured on the built rows rather than on their keys: a field holding a **whole** row of another repository, in at least 95% of the rows that have the field at all. A field carrying most of another row is a much weaker claim and is not counted.

**`Reader loses` is the column that decides a pair.** 7 of the 14 are complete -- everything the carried repository holds is reachable from the one carrying it. The rest are not, and the number is how many rows somebody going only to the carrier would never see; that is why `ActiveTalentRepo` is published in its own right while `TalentRepo` carries 92 of its 93.

**Counted over the ordered view, not the keyed one**, so these totals differ from the pair tables above -- `MapDataRepo` is 327 rows here and 116 there. The ordered view is what a repository publishes in full: placeholders and the repeats a keyed view drops are rows a reader can still read, so they are rows a reader can still lose.

| Carried by | In field | Repository carried | Its rows | Reader loses |
| --- | --- | --- | ---: | ---: |
| `TalentRepo` | `detail` | `TalentDetailRepo` | 680 | -- |
| `EnemyRepo` | `details` | `MonsterRepo` | 410 | -- |
| `ItemRepo` | `recipe` | `RecipeRepo` | 412 | 2 |
| `EnemyRepo` | `drops` | `EnemyTableRepo` | 365 | 12 |
| `MapDataRepo` | `map` | `MapNameRepo` | 327 | -- |
| `SpecificItemRepo` | `cardData` | `CardRepo` | 312 | 39 |
| `EnemyRepo` | `navigation` | `EnemyNavRepo` | 146 | -- |
| `EnemyRepo` | `mapData` | `MapDataRepo` | 327 | 212 |
| `NpcRepo` | `head` | `NpcHeadRepo` | 101 | 1 |
| `TalentRepo` | `active` | `ActiveTalentRepo` | 93 | 1 |
| `SpecificItemRepo` | `statueData` | `StatueRepo` | 32 | -- |
| `SpecificItemRepo` | `fishingToolkit` | `FishingToolkitRepo` | 30 | 2 |
| `EnemyRepo` | `boss` | `BossDetailRepo` | 18 | -- |
| `SpecificItemRepo` | `trapBox` | `TrapBoxRepo` | 7 | -- |

## subset -- 105 pair(s)

The smaller repository's subjects are a selection of the larger's.
It is a view, and merging it would give every row the larger holds
and the smaller does not an empty field where the honest answer is
that the question does not apply. A cross-reference is the fix.

| Smaller | Larger | Shared | Of the smaller | Note |
| --- | --- | ---: | ---: | --- |
| `SlabItemSortRepo` (1927) | `ItemDetailRepo` (2461) | 1927 | 100% |  |
| `SlabItemSortRepo` (1927) | `ItemRepo` (2461) | 1927 | 100% |  |
| `SlabItemSortRepo` (1927) | `SpecificItemRepo` (2461) | 1927 | 100% |  |
| `SourceRepo` (1684) | `ItemDetailRepo` (2461) | 1633 | 97% |  |
| `SourceRepo` (1684) | `ItemRepo` (2461) | 1633 | 97% |  |
| `SourceRepo` (1684) | `SpecificItemRepo` (2461) | 1633 | 97% |  |
| `DetDropsRepo` (826) | `ItemDetailRepo` (2461) | 782 | 95% |  |
| `DetDropsRepo` (826) | `ItemRepo` (2461) | 782 | 95% |  |
| `DetDropsRepo` (826) | `SpecificItemRepo` (2461) | 782 | 95% |  |
| `UsesRepo` (608) | `ItemDetailRepo` (2461) | 608 | 100% |  |
| `UsesRepo` (608) | `ItemRepo` (2461) | 608 | 100% |  |
| `UsesRepo` (608) | `SpecificItemRepo` (2461) | 608 | 100% |  |
| `UsesRepo` (608) | `SlabItemSortRepo` (1927) | 602 | 99% |  |
| `ItemSetRepo` (420) | `ItemDetailRepo` (2461) | 420 | 100% |  |
| `ItemSetRepo` (420) | `ItemRepo` (2461) | 420 | 100% |  |
| `ItemSetRepo` (420) | `SpecificItemRepo` (2461) | 420 | 100% |  |
| `RecipeRepo` (410) | `ItemDetailRepo` (2461) | 410 | 100% |  |
| `RecipeRepo` (410) | `SlabItemSortRepo` (1927) | 410 | 100% |  |
| `RecipeRepo` (410) | `SourceRepo` (1684) | 410 | 100% |  |
| `RecipeRepo` (410) | `SpecificItemRepo` (2461) | 410 | 100% |  |
| `ItemSetRepo` (420) | `SlabItemSortRepo` (1927) | 386 | 92% |  |
| `EnemyTableRepo` (365) | `MonsterRepo` (409) | 353 | 97% |  |
| `CardDropChanceRepo` (228) | `ItemDetailRepo` (2461) | 228 | 100% |  |
| `CardDropChanceRepo` (228) | `ItemRepo` (2461) | 228 | 100% |  |
| `CardDropChanceRepo` (228) | `SpecificItemRepo` (2461) | 228 | 100% |  |
| `CardDropChanceRepo` (228) | `SourceRepo` (1684) | 215 | 94% |  |
| `CompanionRepo` (174) | `EnemyRepo` (409) | 170 | 98% |  |
| `CompanionRepo` (174) | `MonsterRepo` (409) | 170 | 98% |  |
| `MapLayoutRepo` (161) | `MapNameRepo` (165) | 157 | 98% |  |
| `MapLayoutRepo` (161) | `MapRepo` (165) | 157 | 98% |  |
| `EnemyNavRepo` (146) | `EnemyTableRepo` (365) | 146 | 100% |  |
| `EnemyNavRepo` (146) | `MonsterRepo` (409) | 146 | 100% |  |
| `MapDataRepo` (116) | `EnemyTableRepo` (365) | 115 | 99% |  |
| `MapDataRepo` (116) | `MonsterRepo` (409) | 115 | 99% |  |
| `MapDataRepo` (116) | `EnemyNavRepo` (146) | 105 | 91% |  |
| `DeathNoteRepo` (99) | `EnemyNavRepo` (146) | 99 | 100% |  |
| `DeathNoteRepo` (99) | `EnemyRepo` (409) | 99 | 100% |  |
| `DeathNoteRepo` (99) | `EnemyTableRepo` (365) | 99 | 100% |  |
| `DeathNoteRepo` (99) | `MapDataRepo` (116) | 99 | 100% |  |
| `DeathNoteRepo` (99) | `MonsterRepo` (409) | 99 | 100% |  |
| `DeathNoteRepo` (99) | `CompanionRepo` (174) | 92 | 93% |  |
| `StorageOrderRepo` (90) | `ItemDetailRepo` (2461) | 81 | 90% |  |
| `StorageOrderRepo` (90) | `ItemRepo` (2461) | 81 | 90% |  |
| `StorageOrderRepo` (90) | `SpecificItemRepo` (2461) | 81 | 90% |  |
| `PetRepo` (68) | `EnemyRepo` (409) | 68 | 100% |  |
| `PetRepo` (68) | `MonsterRepo` (409) | 68 | 100% |  |
| `PetStatRepo` (68) | `EnemyRepo` (409) | 68 | 100% |  |
| `PetStatRepo` (68) | `MonsterRepo` (409) | 68 | 100% |  |
| `RiftMonsterRepo` (60) | `EnemyRepo` (409) | 60 | 100% |  |
| `RiftMonsterRepo` (60) | `EnemyTableRepo` (365) | 60 | 100% |  |
| `RiftMonsterRepo` (60) | `MonsterRepo` (409) | 60 | 100% |  |
| `MainQuestRepo` (56) | `NpcRepo` (121) | 56 | 100% |  |
| `RiftMonsterRepo` (60) | `CompanionRepo` (174) | 56 | 93% |  |
| `ConstellationRepo` (49) | `CardRepo` (273) | 48 | 98% |  |
| `DungeonEnemyRepo` (49) | `EnemyRepo` (409) | 48 | 98% |  |
| `DungeonEnemyRepo` (49) | `MonsterRepo` (409) | 48 | 98% |  |
| `DungeonEnemyRepo` (49) | `EnemyTableRepo` (365) | 45 | 92% |  |
| `SubTableRepo` (44) | `DetDropsRepo` (826) | 44 | 100% |  |
| `SubTableRepo` (44) | `DropTableRepo` (49) | 44 | 100% |  |
| `CosmoUpgradeRepo` (33) | `FountainUpgradeRepo` (60) | 33 | 100% |  |
| _and 45 more of this kind_ | | | | |

## shared input, different subject -- 0 pair(s)

The two read a section in common and key it differently, so the
shared input says nothing about a shared subject.

None. Every pair that reaches the threshold does so on its keys, and
the pairs that share a section share no keys -- see the last section.

## coincidence -- 499 pair(s)

Both are keyed by position and neither has anything else in common.
Two lists of the same length share every key; two lists of different
lengths share the shorter one's. Nothing follows from either.

Listed rather than dropped so that noticing it again costs nobody a
morning.

### Identical key sets

**4 pairs hold exactly the same keys**, which is where a reader stops. Each one is two tables of equal length and nothing more. Screening them for a same-length table that might name the slots turns up the game's options menu for the arena and its `K`/`M`/`B` number suffixes for the bell -- so that screen is wrong more often than it is right, and only a content test settles one.

A further 1 pair(s) of equal length **did** survive a content test and are under *same identity* above, with the evidence in `overrides/names/repo_identity.toml`.

| Smaller | Larger | Shared | Of the smaller | Note |
| --- | --- | ---: | ---: | --- |
| `ArenaBonusRepo` (16) | `RiftTaskRepo` (16) | 16 | 100% | identical keys |
| `CarryCapacityRepo` (9) | `OrionUpgradeRepo` (9) | 9 | 100% | identical keys |
| `SummonUnitRepo` (8) | `WorshipRepo` (8) | 8 | 100% | identical keys |
| `BellBonusRepo` (7) | `TaskUnlocksRepo` (7) | 7 | 100% | identical keys |

### The rest, longest overlap first

| Smaller | Larger | Shared | Of the smaller | Note |
| --- | --- | ---: | ---: | --- |
| `MapPortalsRepo` (327) | `TalentDetailRepo` (680) | 327 | 100% |  |
| `MapPortalsRepo` (327) | `TalentRepo` (680) | 327 | 100% |  |
| `MapSceneRepo` (327) | `TalentDetailRepo` (680) | 327 | 100% |  |
| `MapSceneRepo` (327) | `TalentRepo` (680) | 327 | 100% |  |
| `ResearchGridBonusRepo` (240) | `MapPortalsRepo` (327) | 240 | 100% |  |
| `ResearchGridBonusRepo` (240) | `MapSceneRepo` (327) | 240 | 100% |  |
| `ResearchGridBonusRepo` (240) | `TalentDetailRepo` (680) | 240 | 100% |  |
| `ResearchGridBonusRepo` (240) | `TalentRepo` (680) | 240 | 100% |  |
| `SteamAchievementRepo` (130) | `MapPortalsRepo` (327) | 130 | 100% |  |
| `SteamAchievementRepo` (130) | `MapSceneRepo` (327) | 130 | 100% |  |
| `SteamAchievementRepo` (130) | `ResearchGridBonusRepo` (240) | 130 | 100% |  |
| `SteamAchievementRepo` (130) | `TalentDetailRepo` (680) | 130 | 100% |  |
| `SteamAchievementRepo` (130) | `TalentRepo` (680) | 130 | 100% |  |
| `GuildIconRepo` (123) | `MapPortalsRepo` (327) | 123 | 100% |  |
| `GuildIconRepo` (123) | `MapSceneRepo` (327) | 123 | 100% |  |
| `GuildIconRepo` (123) | `ResearchGridBonusRepo` (240) | 123 | 100% |  |
| `GuildIconRepo` (123) | `SteamAchievementRepo` (130) | 123 | 100% |  |
| `GuildIconRepo` (123) | `TalentDetailRepo` (680) | 123 | 100% |  |
| `GuildIconRepo` (123) | `TalentRepo` (680) | 123 | 100% |  |
| `EtcBonusRepo` (107) | `GuildIconRepo` (123) | 107 | 100% |  |
| `EtcBonusRepo` (107) | `MapPortalsRepo` (327) | 107 | 100% |  |
| `EtcBonusRepo` (107) | `MapSceneRepo` (327) | 107 | 100% |  |
| `EtcBonusRepo` (107) | `ResearchGridBonusRepo` (240) | 107 | 100% |  |
| `EtcBonusRepo` (107) | `SteamAchievementRepo` (130) | 107 | 100% |  |
| `EtcBonusRepo` (107) | `TalentDetailRepo` (680) | 107 | 100% |  |
| `EtcBonusRepo` (107) | `TalentRepo` (680) | 107 | 100% |  |
| `CardBonusRepo` (101) | `EtcBonusRepo` (107) | 101 | 100% |  |
| `CardBonusRepo` (101) | `GuildIconRepo` (123) | 101 | 100% |  |
| `CardBonusRepo` (101) | `MapPortalsRepo` (327) | 101 | 100% |  |
| `CardBonusRepo` (101) | `MapSceneRepo` (327) | 101 | 100% |  |
| `CardBonusRepo` (101) | `ResearchGridBonusRepo` (240) | 101 | 100% |  |
| `CardBonusRepo` (101) | `SteamAchievementRepo` (130) | 101 | 100% |  |
| `CardBonusRepo` (101) | `TalentDetailRepo` (680) | 101 | 100% |  |
| `CardBonusRepo` (101) | `TalentRepo` (680) | 101 | 100% |  |
| `RoyalResourceRepo` (80) | `GuildIconRepo` (123) | 80 | 100% |  |
| `RoyalResourceRepo` (80) | `MapPortalsRepo` (327) | 80 | 100% |  |
| `RoyalResourceRepo` (80) | `MapSceneRepo` (327) | 80 | 100% |  |
| `RoyalResourceRepo` (80) | `ResearchGridBonusRepo` (240) | 80 | 100% |  |
| `RoyalResourceRepo` (80) | `SteamAchievementRepo` (130) | 80 | 100% |  |
| `RoyalResourceRepo` (80) | `TalentDetailRepo` (680) | 80 | 100% |  |
| `RoyalResourceRepo` (80) | `TalentRepo` (680) | 80 | 100% |  |
| `RoyalResourceRepo` (80) | `CardBonusRepo` (101) | 79 | 99% |  |
| `RoyalResourceRepo` (80) | `EtcBonusRepo` (107) | 79 | 99% |  |
| `DreamChallengeRepo` (77) | `GuildIconRepo` (123) | 77 | 100% |  |
| `DreamChallengeRepo` (77) | `MapPortalsRepo` (327) | 77 | 100% |  |
| `DreamChallengeRepo` (77) | `MapSceneRepo` (327) | 77 | 100% |  |
| `DreamChallengeRepo` (77) | `ResearchGridBonusRepo` (240) | 77 | 100% |  |
| `DreamChallengeRepo` (77) | `RoyalResourceRepo` (80) | 77 | 100% |  |
| `DreamChallengeRepo` (77) | `SteamAchievementRepo` (130) | 77 | 100% |  |
| `DreamChallengeRepo` (77) | `TalentDetailRepo` (680) | 77 | 100% |  |
| `DreamChallengeRepo` (77) | `TalentRepo` (680) | 77 | 100% |  |
| `DreamChallengeRepo` (77) | `CardBonusRepo` (101) | 76 | 99% |  |
| `DreamChallengeRepo` (77) | `EtcBonusRepo` (107) | 76 | 99% |  |
| `SteamAchieveRepo` (61) | `DreamChallengeRepo` (77) | 61 | 100% |  |
| `SteamAchieveRepo` (61) | `GuildIconRepo` (123) | 61 | 100% |  |
| `SteamAchieveRepo` (61) | `MapPortalsRepo` (327) | 61 | 100% |  |
| `SteamAchieveRepo` (61) | `MapSceneRepo` (327) | 61 | 100% |  |
| `SteamAchieveRepo` (61) | `ResearchGridBonusRepo` (240) | 61 | 100% |  |
| `SteamAchieveRepo` (61) | `RoyalResourceRepo` (80) | 61 | 100% |  |
| `SteamAchieveRepo` (61) | `SteamAchievementRepo` (130) | 61 | 100% |  |
| _and 439 more of this kind_ | | | | |

## Shared by name and not by key -- 36 pair(s)

**Everything above compares keys, and a key comparison cannot see two repositories that describe the same things and key them differently.** The talent tables are the case that matters: the talent list keys by position, the attack moves key by the move's name, and 92 of the 93 moves are a talent -- while the two share not one key. On keys alone that family reads as unrelated.

So the same sweep runs again over every name a row goes by -- its key and its `internalName`, `displayName`, `name` or `petId` -- with numbers refused for the same reason as before. Listed here are the pairs that reach the threshold on names and do not reach it on keys.

**29 of the 36 are `AssetRepo`**, and those are a reference rather than a shared subject: a picture is named after the thing it depicts, so the art catalogue names most of the game without being about any of it. They are listed rather than filtered, because the rule that would drop them is the kind of special case that later drops something real.

| Smaller | Larger | Shared | Of the smaller | Note |
| --- | --- | ---: | ---: | --- |
| `SpecificItemRepo` (4772) | `AssetRepo` (39950) | 4703 | 99% |  |
| `ItemDetailRepo` (4500) | `AssetRepo` (39950) | 4430 | 98% |  |
| `ItemRepo` (4498) | `AssetRepo` (39950) | 4428 | 98% |  |
| `SlabItemSortRepo` (3837) | `AssetRepo` (39950) | 3795 | 99% |  |
| `SourceRepo` (3058) | `AssetRepo` (39950) | 3053 | 100% |  |
| `DetDropsRepo` (1410) | `AssetRepo` (39950) | 1364 | 97% |  |
| `UsesRepo` (1207) | `AssetRepo` (39950) | 1203 | 100% |  |
| `RecipeRepo` (818) | `AssetRepo` (39950) | 818 | 100% |  |
| `ItemSetRepo` (420) | `AssetRepo` (39950) | 419 | 100% |  |
| `TalentDetailRepo` (389) | `AssetRepo` (39950) | 388 | 100% |  |
| `TalentRepo` (389) | `AssetRepo` (39950) | 388 | 100% |  |
| `CardDropChanceRepo` (229) | `AssetRepo` (39950) | 228 | 100% |  |
| `StorageOrderRepo` (171) | `AssetRepo` (39950) | 162 | 95% |  |
| `MapLayoutRepo` (161) | `AssetRepo` (39950) | 161 | 100% |  |
| `GuildIconRepo` (123) | `AssetRepo` (39950) | 123 | 100% |  |
| `AccountWideQuestRepo` (95) | `QuestNameRepo` (952) | 95 | 100% |  |
| `ActiveTalentRepo` (93) | `AssetRepo` (39950) | 92 | 99% |  |
| `ActiveTalentRepo` (93) | `TalentDetailRepo` (389) | 92 | 99% |  |
| `ActiveTalentRepo` (93) | `TalentRepo` (389) | 92 | 99% |  |
| `VialRepo` (86) | `BubbleRepo` (463) | 86 | 100% |  |
| `SteamAchievementRepo` (60) | `AchievementRepo` (269) | 60 | 100% |  |
| `KeychainBonusRepo` (50) | `AssetRepo` (39950) | 50 | 100% |  |
| `DungeonItemRepo` (48) | `AssetRepo` (39950) | 48 | 100% |  |
| `JadeUpgradeRepo` (48) | `AssetRepo` (39950) | 47 | 98% |  |
| `BossDetailRepo` (36) | `AssetRepo` (39950) | 36 | 100% |  |
| `TitanRepo` (35) | `AssetRepo` (39950) | 35 | 100% |  |
| `BuildingRepo` (27) | `AssetRepo` (39950) | 27 | 100% |  |
| `AnvilRepo` (26) | `AssetRepo` (39950) | 25 | 96% |  |
| `CritterRepo` (22) | `AssetRepo` (39950) | 22 | 100% |  |
| `PoppyUpgradeRepo` (20) | `FeatherRepo` (29) | 20 | 100% |  |
| `RefineryCostRepo` (18) | `AssetRepo` (39950) | 18 | 100% |  |
| `ItemEquipNoteRepo` (14) | `AssetRepo` (39950) | 14 | 100% |  |
| `TrapBoxRepo` (14) | `AssetRepo` (39950) | 14 | 100% |  |
| `SaltLickRepo` (12) | `AssetRepo` (39950) | 12 | 100% |  |
| `ShrineRepo` (9) | `AssetRepo` (39950) | 9 | 100% |  |
| `OrionUpgradeRepo` (9) | `FeatherRepo` (29) | 9 | 100% |  |

## Sections more than one repository reads -- 15

Shared input is the weakest signal here, and this is the measurement of how weak. **13 of the 15 sections below are read by repositories that do not have one key in common**: they take different rows, or different columns of the same rows, and mean different things by them.

| Section | Read by | Keys they all hold |
| --- | --- | ---: |
| `Owlz` | `FeatherRepo`, `OrionUpgradeRepo`, `PoppyUpgradeRepo` | 0 |
| `Research` | `ButtonTaskRepo`, `SushiRepo`, `SushiStationUpgradeRepo` | 0 |
| `RiftStuff` | `RiftBonusRepo`, `RiftMonsterRepo`, `RiftTaskRepo` | 0 |
| `AlchemyDescription` | `BubbleRepo`, `VialRepo` | 0 |
| `AlchemyVialItemsPCT` | `BubbleRepo`, `VialRepo` | 0 |
| `AlchemyVialQTYreq` | `BubbleRepo`, `VialRepo` | 0 |
| `ClassNames` | `GameClassRepo`, `TalentTreeRepo` | 28 |
| `DungMobs` | `CardDropChanceRepo`, `DungeonEnemyRepo` | 0 |
| `FishPools` | `CardDropChanceRepo`, `FishPoolRepo` | 0 |
| `HolesInfo` | `BellBonusRepo`, `HoleBuildingRepo` | 0 |
| `MapAFKtarget` | `MapDataRepo`, `MapRepo` | 1 |
| `MonsterDrops` | `CardDropChanceRepo`, `EnemyTableRepo` | 0 |
| `NinjaInfo` | `LabBonusRepo`, `TomeRepo` | 0 |
| `RANDOlist` | `NpcHeadRepo`, `RandoListRepo` | 0 |
| `Spelunky` | `BigFishBonusRepo`, `TunnelRepo` | 0 |

## Export folders holding more than one repository -- 19

`category` says which folder a repository's JSON is written to. It is an output folder and not a statement that the files in it are about one thing, and that is the easiest confusion to fall into here: **7 of the 19 folders below hold repositories that do not share a single key.**

`Talents` is the one to know. Four repositories are written there and a fifth, `LegendTalentRepo`, is written under `Worlds/7`. The five read four different sections, and the only pair with any subject in common is `TalentEnhancementRepo` inside `TalentRepo` -- eleven rows, keyed by the talent id the game itself puts on them. They share a subject and not an array, so somebody after everything known about one talent still opens five files, and the fix for that is a cross-reference rather than a merge.

| Folder | Repositories | Pairs sharing a key | Largest shared |
| --- | ---: | ---: | ---: |
| `Arcade` | 2 | 0 | 0 |
| `Cards` | 2 | 0 | 0 |
| `Dungeon` | 7 | 0 | 0 |
| `Enemies` | 9 | 15 | 409 |
| `Item` | 20 | 62 | 2461 |
| `Misc` | 33 | 34 | 327 |
| `Misc/BonusMap` | 3 | 3 | 101 |
| `Misc/Equinox` | 2 | 1 | 14 |
| `Misc/WeeklyBoss` | 3 | 0 | 0 |
| `Npc` | 5 | 4 | 100 |
| `Talents` | 5 | 3 | 680 |
| `Worlds/1` | 2 | 0 | 0 |
| `Worlds/2` | 6 | 0 | 0 |
| `Worlds/3` | 8 | 2 | 9 |
| `Worlds/4` | 14 | 6 | 68 |
| `Worlds/5` | 11 | 0 | 0 |
| `Worlds/5/Hole` | 7 | 2 | 33 |
| `Worlds/6` | 10 | 3 | 12 |
| `Worlds/7` | 19 | 9 | 57 |

## Every repository compared -- 170

**83 appear in a pair above and 87 do not.** A repository that overlaps nothing is the ordinary case and the one this table exists to show: without it, a repository the sweep never reached would read exactly like one that reached it and found nothing.

| Repository | Rows | Key | In pairs |
| --- | ---: | --- | ---: |
| `AccountWideQuestRepo` | 95 | name | 0 |
| `AchievementRepo` | 268 | name | 0 |
| `ActiveTalentRepo` | 93 | name | 0 |
| `AnvilRepo` | 14 | name | 4 |
| `ArcadeBonusRepo` | 72 | name | 0 |
| `ArcadeRewardRepo` | 44 | name | 0 |
| `ArenaBonusRepo` | 16 | position | 31 |
| `ArmoryUpgradeRepo` | 83 | name | 0 |
| `ArtifactRepo` | 41 | name | 0 |
| `AssetRepo` | 18390 | name | 0 |
| `AtomColliderRepo` | 15 | name | 0 |
| `BehaviourRepo` | 248 | name | 0 |
| `BellActionRepo` | 4 | name | 0 |
| `BellBonusRepo` | 7 | position | 29 |
| `BigFishBonusRepo` | 7 | name | 0 |
| `BossDetailRepo` | 18 | name | 4 |
| `BribeRepo` | 41 | name | 0 |
| `BubbaUpgradeRepo` | 28 | name | 0 |
| `BubbleRepo` | 232 | name | 0 |
| `BuildingRepo` | 27 | name | 1 |
| `ButtonTaskRepo` | 57 | position | 32 |
| `CaptainBonusRepo` | 5 | position | 29 |
| `CardBonusRepo` | 101 | position | 24 |
| `CardDropChanceRepo` | 228 | name | 4 |
| `CardRepo` | 273 | name | 1 |
| `CardSetBonusRepo` | 13 | position | 31 |
| `CardSetRepo` | 13 | name | 0 |
| `CarryCapacityRepo` | 9 | position | 29 |
| `ChapterRepo` | 6 | name | 0 |
| `ChipRepo` | 22 | name | 0 |
| `ColosseumRepo` | 6 | name | 0 |
| `CompanionRepo` | 174 | name | 4 |
| `CompassUpgradeRepo` | 173 | name | 0 |
| `ConstellationRepo` | 49 | name | 1 |
| `CoralReefUpgradeRepo` | 6 | position | 29 |
| `CosmoUpgradeRepo` | 33 | name | 1 |
| `CritterRepo` | 11 | name | 6 |
| `DeathNoteRepo` | 99 | name | 6 |
| `DetDropsRepo` | 826 | name | 4 |
| `DiscoveryRepo` | 115 | name | 0 |
| `DivinityStyleRepo` | 8 | name | 0 |
| `DreamChallengeRepo` | 77 | position | 32 |
| `DreamUpgradeRepo` | 14 | position | 31 |
| `DropTableRepo` | 49 | name | 1 |
| `DungeonEnemyRepo` | 49 | name | 3 |
| `DungeonEnhancementRepo` | 14 | name | 0 |
| `DungeonItemRepo` | 48 | name | 0 |
| `DungeonPassiveRepo` | 2 | name | 0 |
| `DungeonTraitRepo` | 9 | name | 0 |
| `EmperorBonusRepo` | 12 | position | 31 |
| `EnemyNavRepo` | 146 | name | 6 |
| `EnemyRepo` | 409 | name | 11 |
| `EnemyTableRepo` | 365 | name | 8 |
| `EquipmentSetRepo` | 19 | name | 0 |
| `EtcBonusRepo` | 107 | position | 24 |
| `ExoticMarketRepo` | 60 | name | 0 |
| `FeatherRepo` | 29 | name | 0 |
| `FishPoolRepo` | 20 | name | 0 |
| `FishingToolkitRepo` | 30 | name | 4 |
| `FlurboShopRepo` | 15 | name | 5 |
| `FountainUpgradeRepo` | 60 | name | 1 |
| `GameAttributeRepo` | 254 | name | 0 |
| `GameClassRepo` | 29 | name | 1 |
| `GamingBoxRepo` | 10 | name | 0 |
| `GamingPaletteRepo` | 37 | name | 0 |
| `GamingSuperbitsRepo` | 71 | name | 0 |
| `GamingUpgradeRepo` | 3 | name | 0 |
| `GemShopRepo` | 111 | name | 0 |
| `GodInfoRepo` | 10 | name | 0 |
| `GrimoireUpgradeRepo` | 53 | name | 0 |
| `GuildBonusRepo` | 18 | name | 0 |
| `GuildIconRepo` | 123 | position | 32 |
| `GuildTaskRepo` | 20 | name | 0 |
| `HarpNotesRepo` | 10 | position | 31 |
| `HoleBuildingRepo` | 107 | name | 0 |
| `InfiniteTerritoryRepo` | 50 | position | 32 |
| `IslandInfoRepo` | 17 | name | 0 |
| `ItemDetailRepo` | 2461 | name | 19 |
| `ItemEquipNoteRepo` | 7 | name | 4 |
| `ItemRepo` | 2461 | name | 19 |
| `ItemSetRepo` | 420 | name | 4 |
| `JadeUpgradeRepo` | 47 | name | 0 |
| `JewelRepo` | 24 | name | 0 |
| `KeychainBonusRepo` | 25 | name | 4 |
| `LabBonusRepo` | 18 | name | 0 |
| `LampWishRepo` | 12 | name | 0 |
| `LegendTalentRepo` | 40 | name | 0 |
| `MainQuestRepo` | 56 | name | 1 |
| `MapDataRepo` | 116 | name | 5 |
| `MapLayoutRepo` | 161 | name | 2 |
| `MapNameRepo` | 165 | name | 2 |
| `MapPortalsRepo` | 327 | position | 33 |
| `MapRepo` | 165 | name | 2 |
| `MapSceneRepo` | 327 | position | 33 |
| `MarketInfoRepo` | 16 | name | 0 |
| `MealRepo` | 74 | name | 0 |
| `MineheadUpgradeRepo` | 30 | name | 0 |
| `MonsterRepo` | 409 | name | 11 |
| `NinjaItemRepo` | 86 | name | 0 |
| `NinjaUpgradeRepo` | 28 | name | 0 |
| `NpcHeadRepo` | 100 | name | 1 |
| `NpcRepo` | 121 | name | 2 |
| `ObolRarityRepo` | 6 | name | 0 |
| `ObolShapeRepo` | 4 | name | 0 |
| `OccurrenceRepo` | 43 | name | 0 |
| `OrbletMarketRepo` | 10 | name | 0 |
| `OrionUpgradeRepo` | 9 | position | 29 |
| `PetGeneRepo` | 34 | name | 0 |
| `PetRepo` | 68 | name | 3 |
| `PetStatRepo` | 68 | name | 3 |
| `PetUpgradeRepo` | 13 | name | 0 |
| `PoppyUpgradeRepo` | 20 | position | 15 |
| `PostOfficeRepo` | 6 | name | 0 |
| `PostOfficeUpgradesRepo` | 24 | name | 0 |
| `PrayerRepo` | 19 | name | 0 |
| `QuestNameRepo` | 348 | name | 0 |
| `RandoListRepo` | 91 | name | 0 |
| `RecipeRepo` | 410 | name | 5 |
| `RefineryCostRepo` | 9 | name | 5 |
| `ResearchGridBonusRepo` | 240 | position | 32 |
| `RiftBonusRepo` | 13 | name | 0 |
| `RiftMonsterRepo` | 60 | name | 4 |
| `RiftTaskRepo` | 16 | position | 31 |
| `RoyalResourceRepo` | 80 | position | 32 |
| `SaltLickRepo` | 6 | name | 6 |
| `SeedInfoRepo` | 7 | name | 0 |
| `ShrineRepo` | 9 | name | 1 |
| `SigilRepo` | 24 | name | 0 |
| `SkillRepo` | 20 | name | 0 |
| `SkullShopRepo` | 20 | position | 31 |
| `SlabItemSortRepo` | 1927 | name | 14 |
| `SourceRepo` | 1684 | name | 9 |
| `SpecificItemRepo` | 2461 | name | 19 |
| `StampBonusIndexRepo` | 105 | name | 0 |
| `StampDescriptionRepo` | 3 | name | 0 |
| `StarSignRepo` | 94 | name | 0 |
| `StatueRepo` | 32 | position | 32 |
| `SteamAchieveRepo` | 61 | position | 32 |
| `SteamAchievementRepo` | 130 | position | 32 |
| `StorageOrderRepo` | 90 | name | 3 |
| `SubTableRepo` | 44 | name | 2 |
| `SummonUnitRepo` | 8 | position | 29 |
| `SummonUpgradeRepo` | 81 | name | 0 |
| `SushiRepo` | 63 | name | 0 |
| `SushiStationUpgradeRepo` | 45 | name | 0 |
| `TalentDetailRepo` | 680 | position | 34 |
| `TalentEnhancementRepo` | 11 | position | 2 |
| `TalentRepo` | 680 | position | 34 |
| `TalentTreeRepo` | 33 | name | 1 |
| `TaskDescriptionRepo` | 113 | name | 0 |
| `TaskShopDescRepo` | 43 | name | 0 |
| `TaskUnlocksRepo` | 7 | position | 29 |
| `TerritoryFightRepo` | 27 | name | 0 |
| `TesseractUpgradeRepo` | 60 | name | 0 |
| `TitanRepo` | 35 | name | 0 |
| `TomeRepo` | 121 | name | 0 |
| `TowerTraitRepo` | 9 | name | 0 |
| `TrapBoxRepo` | 7 | name | 5 |
| `TunnelRepo` | 15 | name | 0 |
| `UpgradeRepo` | 68 | name | 0 |
| `UpgradeVaultRepo` | 90 | name | 0 |
| `UsesRepo` | 608 | name | 6 |
| `VendorRepo` | 9 | position | 4 |
| `VialRepo` | 86 | name | 0 |
| `WeeklyActionRepo` | 22 | position | 31 |
| `WeeklyBossRepo` | 9 | name | 0 |
| `WeeklyShopRepo` | 21 | name | 0 |
| `WeeklyTaskRepo` | 25 | position | 31 |
| `WorshipRepo` | 8 | position | 29 |
| `ZenithMarketRepo` | 11 | name | 0 |

