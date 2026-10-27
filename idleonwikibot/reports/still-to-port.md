# Port coverage from 3.0

Measured against game **1.20d**, comparing with `IdleonWikiBot3.0-master`.

**139 of 159 ported — 87%.** 20 outstanding.

The source tree holds 165 repositories. 6 are deliberately
dropped and so are left out of the denominator; every one of the
165 appears in exactly one row below.

This report used to answer a different and much smaller question — what the
auto-generator tried and could not prove. That listed 39 repositories while
111 were outstanding, because the generator dropped 127 of 165 candidates
without recording them. It now starts from the source tree, so a repository
nobody has ever attempted is as visible as one that was attempted and failed.

Renames are not taken on trust: each names a section the 4.0 repository is
checked to read, and the report raises rather than renders if it does not.

Regenerate with:

```bash
python -m idleonwikibot.core.tools.port.port_coverage --source C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot3.0-master --version 1.20d
```

| Bucket | Count |
| --- | ---: |
| [Ported](#ported) | 128 |
| [Renamed](#renamed) | 11 |
| [Dropped](#dropped) | 6 |
| [Outstanding](#outstanding) | 20 |
| **Total** | **165** |

## Outstanding

What is left, hardest last.

| Group | Count |
| --- | ---: |
| [Depends on other repositories](#depends-on-other-repositories) | 1 |
| [Indexed into a ragged section](#indexed-into-a-ragged-section) | 16 |
| [Section is not available](#section-is-not-available) | 1 |
| [Not a parsed section](#not-a-parsed-section) | 2 |

### Depends on other repositories

Joins tables the loader must build first. Port the dependencies, then these fall out. The three aggregators live here.

| Repository | Area | Section | Reason |
| --- | --- | --- | --- |
| `SummonEnemyRepo` | world6 | `SummonEnemies` | depends on 1 repository: SummonEnemyBonusRepo |

### Indexed into a ragged section

The section holds rows of differing width and the repository picks particular ones. Needs the row indices stating explicitly.

| Repository | Area | Section | Reason |
| --- | --- | --- | --- |
| `AmplifierStoneRepo` | world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7]; `[0]` **unverified**; `[1]` **unverified** |
| `BellImprovementRepo` | world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7] |
| `CourtCaseRepo` | world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7]; `[0]` **unverified**; `[1]` **unverified**; `[2]` **unverified**; `[3]` **unverified**; `[4]` **unverified**; `[5]` **unverified** |
| `HarpStringsRepo` | world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7] |
| `HoleJarBonusRepo` | world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7]; `[54]` **unverified** |
| `HoleJarRepo` | world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7]; `[52]` **unverified** |
| `MonumentRepo` | world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7] |
| `StudyRepo` | world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7] |
| `SummonEnemyBonusRepo` | world6 | `SummonEnemies` | ragged widths [9, 11, 32, 40, 133, 135]; `[6]` **unverified** |
| `BubbaCharismaBonusRepo` | world7 | `Spelunky` | ragged widths [5, 6, 7, 8, 9, 10]; `[34]` **unverified**; `[35]` **unverified**; `[36]` **unverified** |
| `BubbaMegafleshRepo` | world7 | `Spelunky` | ragged widths [5, 6, 7, 8, 9, 10]; `[37]` **unverified**; `[41]` **unverified** |
| `ClamworksBonusRepo` | world7 | `Spelunky` | ragged widths [5, 6, 7, 8, 9, 10]; `[27]` **unverified**; `[28]` **unverified**; `[29]` **unverified** |
| `DancingCoralBonusRepo` | world7 | `Spelunky` | ragged widths [5, 6, 7, 8, 9, 10]; `[22]` **unverified**; `[23]` **unverified**; `[24]` **unverified** |
| `EventShopBonusRepo` | world7 | `NinjaInfo` | ragged widths [4, 6, 8, 10, 12, 20]; `[0]` **unverified**; `[1]` **unverified**; `[37]` **unverified** |
| `MeritocratyBonusRepo` | world7 | `NinjaInfo` | ragged widths [4, 6, 8, 10, 12, 20]; `[39]` **unverified** |
| `VoteBonusRepo` | world7 | `NinjaInfo` | ragged widths [4, 6, 8, 10, 12, 20]; `[36]` **unverified** |

### Section is not available

The extractor has no such section for this version. Either the game dropped the table, or the extractor cannot reach it yet.

| Repository | Area | Section | Reason |
| --- | --- | --- | --- |
| `ButtonBonusRepo` | world7 | `ButtonBonuses` | section alias 'ButtonBonuses' is not in the source's CodeReader |

### Not a parsed section

Hand-authored constants dressed as a repository. These belong in `overrides/` rather than being ported.

| Repository | Area | Section | Reason |
| --- | --- | --- | --- |
| `OrionMegafeatherRepo` | world7 | `--` | declares no section. Names and descriptions transcribed by hand from the bundle's actor setup, which is not a data function. Either `overrides/`, or teach the extractor to reach it. |
| `PoppyMegafishRepo` | world7 | `--` | declares no section. Names and descriptions transcribed by hand from the bundle's actor setup, which is not a data function. Either `overrides/`, or teach the extractor to reach it. |

## Renamed

Present in 4.0 under another name. The evidence is a shared section and
a field comparison, checked on every run — see `overrides/names/port_map.toml`.

| Repository | Area | Section | 4.0 name and evidence |
| --- | --- | --- | --- |
| `EctBonusRepo` | bonusmap | `IDforETCbonus` | `EtcBonusRepo` -- Same section and the same id-to-bonus shape. The fork's alias is `IdEctBonus` and its class `EctBonusRepo`, but the game's own section is `IDforETCbonus` -- so the transposed `Ect` was 3.0's, not the game's, and 4.0 spells it `Etc`. Verified by id against the fork's export: 72 shared ids, one difference, id 2 `% DROP CHANCE` -> `% DROP RATE`, which the game renamed after the fork's 2.28-era capture. 35 ids are new since. |
| `DungEnemyRepo` | dungeons | `DungMobs` | `DungeonEnemyRepo` -- Same section, same eight positional columns, same keying by the monster's internal name. Renamed only to spell `Dungeon` out, matching `DungeonItemRepo` and `DungeonEnhancementRepo`, which were renamed the same way for the same reason. 4.0 drops the fork's `getWikiName`, which reached into the monster table from inside the repository; resolving a display name is the consumer's job and it already has `MonsterRepo`. |
| `DungEnhanceRepo` | dungeons | `DungEnhanceINFO` | `DungeonEnhancementRepo` -- Same section and same tiered shape. 4.0 flattens the tiers and keeps the tier on the row, keying `<tier>:<effect>` because one effect appears in more than one tier with different ranges. |
| `DungItemRepo` | dungeons | `DungItems` | `DungeonItemRepo` -- Same section, same eight columns, same keying by item name. 4.0 drops the fork's second section `UnlockinRNGitems`, which the fork read to work out which achievement unlocks each item; `UnlockRNG` is not in 1.19, and `DungeonItemRepo`'s docstring records the absence rather than inventing the two fields. |
| `DungPassivesRepo` | dungeons | `DungPassiveStats` | `DungeonPassiveRepo` -- Both sections, same six positional columns, same two sources keyed `Dungeon` and `Flurbo` in the same order. Renamed twice over: `Dungeon` spelled out, as `DungeonItemRepo`, `DungeonEnemyRepo`, `DungeonEnhancementRepo` and `DungeonTraitRepo` already are, and singular, because an entry is one source's set and the model is `DungeonPassiveSet`. |
| `DungTraitRepo` | dungeons | `TraitDescriptions` | `DungeonTraitRepo` -- Same section, same nine sets, same rank requirements and the same cut of the 28 descriptions -- verified set by set against the fork's nine hand-written slices, which sum to exactly 28. Renamed only to spell `Dungeon` out, as `DungeonItemRepo`, `DungeonEnhancementRepo` and `DungeonEnemyRepo` were. 4.0 drops the fork's `DungTrait` wrapper model, which held a single `name` field and put a `[{"name": "+5 Max HP"}]` tree in the export to carry a list of strings, and moves the set names and rank requirements into `overrides/dungeon_traits.toml`. |
| `EnemyDetailsRepo` | enemies | `scripts.MonsterDefinitions` | `MonsterRepo` -- The fork calls the section `Enemies`; its own CodeReader maps that alias straight to `scripts.MonsterDefinitions`, which is what 4.0 reads. All 18 of `EnemyDetails`'s fields appear on `Monster`, snake-cased one for one, and both key on the `addNewMonster` registration name. 4.0 does not carry `DefFor0`, which the fork computes by Newton iteration over `Damages[0]` rather than reading. |
| `ConstellationsRepo` | misc | `StarQuests` | `StarChartConstellationRepo` -- Same section, all 64 rows, same 15 all-blank rows treated as padding. Singular to match the model `Constellation`, as this project names every other pair. 4.0 derives a constellation's world from its map index rather than from 3.0's hand-written row offsets -- `1 + n - 12`, `- 23`, `- 34`, `- 44`, `- 54` -- which are a table of row positions written as arithmetic, include a branch that can never fire, and skip the letter `F`. |
| `EquipmentSetsRepo` | misc | `EquipmentSets` | `EquipmentSetRepo` -- Same section, all 19 sets, same four lists per set and the same five metadata values. Singular to match the model `EquipmentSet`, as this project names every other pair. 4.0 reads the section as the mapping the extractor gives rather than with 3.0's regular expression over its text, and takes the interface order from the `RANDOlist` entry naming all 19 sets, which is named here for the first time. |
| `StarSignsRepo` | misc | `StarSigns` | `StarSignRepo` -- Both sections, all 94 signs, same join on the index `SSignInfoUI` writes in its first column. Singular to match the model `StarSign`, which is this project's convention everywhere else -- `CardRepo`/`Card`, `MonsterRepo`/`Monster`. 4.0 keeps the bonus lines as a list where 3.0 joined them into one space-separated string that cannot be split again, and reports a sign with no interface row instead of raising `StopIteration` on it. |
| `TalentNameRepo` | talents | `TalentIconNames` | `TalentDetailRepo` -- The fork calls the section `TalentNames`; its CodeReader maps that alias to `TalentIconNames`. `TalentName` is `name` and `id`, both of which `TalentDetail` carries with the same meaning and the same index-as-id keying. 4.0 also reads `TalentDescriptions` for two further fields, so it is a superset. `TalentTreeRepo` and `ActiveTalentRepo` are *not* covered by this and remain outstanding -- `TalentOrder` and `atkMoveMap` are different tables. `TalentRepo` is **not** the counterpart, despite holding the name the fork's table maps to. It reads no section of its own: it joins the talent table to the attack moves and the enhancements, and the fork has nothing of that shape. |

## Dropped

Deliberately never ported.

| Repository | Area | Section | Reason |
| --- | --- | --- | --- |
| `EnemyNoteRepo` | enemies | `--` | decision 3 -- wiki-scraping repos (sets and notes) -- A `FileRepository` over cached wiki JSON; `generateRepo` raises. |
| `CustomSourceRepo` | item/sources | `--` | decision 3 -- hand-written data, not a parsed section -- Not dropped, moved: its 405 lines of Python are on the wiki: each source is written on its item's page (`{{ItemWrittenSourceStore}}`), and the bot reads no file of them. All 44 of its `addToSource` calls are accounted for -- 49 sources covering 305 items, read out with `ast` rather than by eye -- and 34 of them carry a wiki page. It declares no section and never did: every value is a human's knowledge of where an event box or a contest prize came from, which is the hand-data-in-code pattern `repos/_core/overrides.py` exists to end.. Not a parsed section: hand-written lists binding items to event boxes. Belongs in `overrides/` rather than being ported as a repository. |
| `ItemNoteRepo` | item/sources | `--` | decision 3 -- wiki-scraping repos (sets and notes) -- A `FileRepository` over cached wiki JSON; `generateRepo` raises. |
| `WikiSetRepo` | item/sources | `--` | decision 3 -- wiki-scraping repos (sets and notes) -- A `FileRepository` whose `generateRepo` raises: its data is a cached JSON scraped from the wiki, not anything in the bundle. Not to be confused with `EquipmentSetMemberRepo`, which derives sets from `ItemDetailRepo` and is game data. |
| `WikiSourceRepo` | item/sources | `--` | decision 3 -- wiki-scraping repos (sets and notes) -- A `FileRepository` over cached wiki JSON; `generateRepo` raises. |
| `NPCNoteRepo` | npc | `Quests` | decision 3 -- wiki-scraping repos (sets and notes) -- A `FileRepository` over cached wiki JSON; `generateRepo` raises. The file is `NPCNoteRepo.py` and the class inside it is `NpcNoteRepo`; the file name is what the survey reads. |

## Ported

Already in 4.0 under the same name.

| Repository | Area | Section |
| --- | --- | --- |
| `ArcadeBonusRepo` | arcade | `ArcadeShopInfo` |
| `CardBonusRepo` | bonusmap | `IDforCardBonus` |
| `CardSetBonusRepo` | bonusmap | `IDforCardSETbonus` |
| `EnemyRepo` | collections | `--` |
| `ItemRepo` | collections | `--` |
| `FlurboShopRepo` | dungeons | `DungFlurboShop` |
| `KeychainBonusRepo` | dungeons | `DungKEYCHAINS` |
| `BossDetailRepo` | enemies | `BossDetails` |
| `DropTableRepo` | enemies | `DropTables` |
| `EnemyNavRepo` | enemies | `--` |
| `EnemyTableRepo` | enemies | `MonsterDrops` |
| `MapDataRepo` | enemies | `MapAFKtarget` |
| `SubTableRepo` | enemies | `DropTables` |
| `DreamChallengeRepo` | equinox | `DreamChallenge` |
| `DreamUpgradeRepo` | equinox | `DreamUpg` |
| `AnvilRepo` | item | `AnvilProductionInfo` |
| `CardDropChanceRepo` | item | `MonsterDrops` |
| `CardRepo` | item | `CardStuff` |
| `CritterRepo` | item | `TrappingInfo` |
| `DetDropsRepo` | item | `--` |
| `FishingToolkitRepo` | item | `FishToolkitInfo` |
| `ItemDetailRepo` | item | `Items{i}` |
| `RecipeRepo` | item | `ItemToCraftNAME` |
| `RefineryCostRepo` | item | `RefineryInfo` |
| `SpecificItemRepo` | item | `--` |
| `StampDescriptionRepo` | item | `StampDescriptions` |
| `StatueRepo` | item | `StatueInfo` |
| `TrapBoxRepo` | item | `TrapBoxInfo` |
| `UsesRepo` | item | `--` |
| `VendorRepo` | item | `ShopNames` |
| `ItemSetRepo` | item/sources | `--` |
| `SourceRepo` | item/sources | `--` |
| `AchievementRepo` | misc | `RegAchieves` |
| `CardSetRepo` | misc | `CardSets` |
| `ColosseumRepo` | misc | `ColosseumInfo` |
| `CompanionRepo` | misc | `CompanionDB` |
| `CompassUpgradeRepo` | misc | `CompassUpg` |
| `EmperorBonusRepo` | misc | `EmperorBon` |
| `GemShopRepo` | misc | `MTXinfo` |
| `GrimoireUpgradeRepo` | misc | `GrimoireUpg` |
| `GuildBonusRepo` | misc | `GuildBonuses` |
| `MapNameRepo` | misc | `MapDispName` |
| `MapPortalsRepo` | misc | `MapDetails` |
| `RandoListRepo` | misc | `RANDOlist` |
| `SkullShopRepo` | misc | `SkullShopDesc` |
| `StorageOrderRepo` | misc | `PlayerCapacities` |
| `TaskDescriptionsRepo` | misc | `TaskDescriptions` |
| `TaskShopDescRepo` | misc | `TaskShopDesc` |
| `TaskUnlocksRepo` | misc | `TaskUnlocks` |
| `TesseractUpgradeRepo` | misc | `ArcaneUpg` |
| `TomeRepo` | misc | `Tome` |
| `UpgradeVaultRepo` | misc | `UpgradeVault` |
| `NpcHeadRepo` | npc | `Quests` |
| `NpcRepo` | npc | `Quests` |
| `QuestNameRepo` | npc | `SceneNPCquestInfo` |
| `ActiveTalentRepo` | talents | `atkMoveMap` |
| `TalentTreeRepo` | talents | `TalentOrder` |
| `WeeklyActionRepo` | weeklyboss | `WeeklyACTION` |
| `WeeklyBossRepo` | weeklyboss | `WeeklyBOSS` |
| `WeeklyShopRepo` | weeklyboss | `WeeklySHOP` |
| `WeeklyTaskRepo` | weeklyboss | `WeeklyTASK` |
| `BribeRepo` | world1 | `BribeDescriptions` |
| `FeatherRepo` | world1 | `Owlz` |
| `BubbleRepo` | world2 | `AlchemyDescription` |
| `FishPoolRepo` | world2 | `FishPools` |
| `PostOfficeRepo` | world2 | `PostOfficePossibleOrders` |
| `PostOfficeUpgradesRepo` | world2 | `PostOffUpgradeInfo` |
| `SigilRepo` | world2 | `SigilDesc` |
| `AtomColliderRepo` | world3 | `AtomInfo` |
| `BuildingRepo` | world3 | `TowerInfo` |
| `PrayerRepo` | world3 | `PrayerInfo` |
| `SaltLickRepo` | world3 | `SaltLicks` |
| `ShrineRepo` | world3 | `ShrineInfo` |
| `ArenaBonusRepo` | world4 | `LabMainBonusDESC` |
| `ChipRepo` | world4 | `ChipDesc` |
| `InfiniteTerritoryRepo` | world4 | `TerritoryINF` |
| `JewelRepo` | world4 | `JewelDesc` |
| `LabBonusRepo` | world4 | `LabMainBonus` |
| `MealRepo` | world4 | `MealINFO` |
| `PetGeneRepo` | world4 | `PetGenes` |
| `PetRepo` | world4 | `--` |
| `PetStatRepo` | world4 | `PetStats` |
| `PetUpgradeRepo` | world4 | `PetUpgradeINFO` |
| `TerritoryFightRepo` | world4 | `TerritoryInfo` |
| `ArtifactRepo` | world5 | `ArtifactInfo` |
| `CaptainBonusRepo` | world5 | `CaptainBonuses` |
| `DivinityStyleRepo` | world5 | `DivStyle` |
| `GamingBoxRepo` | world5 | `GamingBoxes` |
| `GamingPaletteRepo` | world5 | `GamingPalette` |
| `GamingSuperbitsRepo` | world5 | `GamingUpg` |
| `GamingUpgradeRepo` | world5 | `GamingUpgrades` |
| `GodInfoRepo` | world5 | `GodsInfo` |
| `IslandInfoRepo` | world5 | `IslandInfo` |
| `SlabItemSortRepo` | world5 | `SlabItemSort` |
| `BellActionRepo` | world5/hole | `HolesInfo` |
| `BellBonusRepo` | world5/hole | `HolesInfo` |
| `CosmoUpgradeRepo` | world5/hole | `CosmoUpgrades` |
| `GambitBonusRepo` | world5/hole | `HolesInfo` |
| `HarpNotesRepo` | world5/hole | `HolesInfo` |
| `HoleBuildingRepo` | world5/hole | `HolesBuildings` |
| `LampWishRepo` | world5/hole | `LampWishes` |
| `MeasurementRepo` | world5/hole | `HolesInfo` |
| `SedimentRepo` | world5/hole | `HolesInfo` |
| `JadeUpgradeRepo` | world6 | `JadeUpg` |
| `MarketInfoRepo` | world6 | `MarketInfo` |
| `NinjaItemRepo` | world6 | `NjEQ` |
| `NinjaUpgradeRepo` | world6 | `NinjaUpg` |
| `SeedInfoRepo` | world6 | `SeedInfo` |
| `SummonUnitRepo` | world6 | `SummonUnits` |
| `SummonUpgradeRepo` | world6 | `SummonUPG` |
| `BigFishBonusRepo` | world7 | `Spelunky` |
| `BubbaGiftRepo` | world7 | `Spelunky` |
| `BubbaUpgradeRepo` | world7 | `BubbaUpg` |
| `ButtonTaskRepo` | world7 | `ButtonTasks` |
| `CoralReefUpgradeRepo` | world7 | `CoralReef` |
| `LegendTalentRepo` | world7 | `LegendTalents` |
| `OrionUpgradeRepo` | world7 | `Owlz` |
| `PoppyUpgradeRepo` | world7 | `Owlz` |
| `ResearchGridBonusRepo` | world7 | `ResGridSquares` |
| `SushiRepo` | world7 | `Research` |
| `SushiStationUpgradeRepo` | world7 | `SushiUPG` |
| `TomeEpilogueBonusRepo` | world7 | `Spelunky` |
| `ZenithMarketRepo` | world7 | `ZenithMarket` |
| `ChapterRepo` | world7/spelunking | `SpelunkChapters` |
| `DiscoveryRepo` | world7/spelunking | `SpelunkRocks` |
| `ElixirRepo` | world7/spelunking | `Spelunky` |
| `TunnelRepo` | world7/spelunking | `Spelunky` |
| `UpgradeRepo` | world7/spelunking | `SpelunkUpg` |

## New in 4.0

Repositories with no counterpart in the source tree at all. These are not a
port and are not counted above.

| Repository |
| --- |
| `AccountWideQuestRepo` |
| `AlchemyVialLevelRepo` |
| `AlchemyVialRepo` |
| `AnvilPointCostRepo` |
| `ArcadeRewardRepo` |
| `ArmoryUpgradeRepo` |
| `AssetRepo` |
| `BallotBonusRepo` |
| `BehaviourRepo` |
| `BellMethodRepo` |
| `BogLogGuessRepo` |
| `BolaiaStudyRepo` |
| `BraveryEnemyRepo` |
| `BraveryLineRepo` |
| `BubbaBonusRepo` |
| `CardPackRepo` |
| `CarryCapacityRepo` |
| `CharacterSlotRepo` |
| `ClamworksPromotionRepo` |
| `ClamworksUpgradeRepo` |
| `CompanionBundleRepo` |
| `CompanionLegacyOddsFacts` |
| `CompanionOddsRepo` |
| `CompanionPoolRepo` |
| `CompassTitanRepo` |
| `ConstructionCogBoostAreaRepo` |
| `ConstructionFlagRequirementRepo` |
| `CoralKidUpgradeRepo` |
| `CoralReefFishRepo` |
| `CoveUpgradeRepo` |
| `CrossoverRewardRepo` |
| `DailyDigRepo` |
| `DancingCoralUpgradeRepo` |
| `DeathNoteMonsterRepo` |
| `DenAmplifierRepo` |
| `DialogueLineRepo` |
| `DisplayNameRepo` |
| `DungeonJobRepo` |
| `DungeonRoomRepo` |
| `EventBoxDropRepo` |
| `EventBoxRepo` |
| `EventMinigamePrizeRepo` |
| `EventShopLineupRepo` |
| `EventShopUpgradeRepo` |
| `ExoticMarketUpgradeRepo` |
| `FarmingLandRankUpgradeRepo` |
| `FarmingStickerRepo` |
| `ForgeUpgradeRepo` |
| `FountainUpgradeRepo` |
| `GameAttributeRepo` |
| `GameClassRepo` |
| `GamingImportRepo` |
| `GamingMutationRepo` |
| `GamingPaletteTipRepo` |
| `GuildIconRepo` |
| `GuildTaskRepo` |
| `HarpStringRepo` |
| `ItemCodeGrantRepo` |
| `ItemEquipNoteRepo` |
| `ItemUseOutcomeRepo` |
| `JarCollectibleRepo` |
| `JarTypeRepo` |
| `JellyUpgradeRepo` |
| `JusticeCaseRepo` |
| `MainQuestRepo` |
| `MapLayoutRepo` |
| `MapRepo` |
| `MapSceneRepo` |
| `MeritocracyBonusRepo` |
| `MineheadOpponentRepo` |
| `MineheadUpgradeRepo` |
| `MonumentRewardRepo` |
| `MonumentUnlockRepo` |
| `ObolRarityRepo` |
| `ObolShapeRepo` |
| `ObolSlotRepo` |
| `OccurrenceRepo` |
| `OrbletMarketUpgradeRepo` |
| `OrionBonusRepo` |
| `PenPalsBonusRepo` |
| `PoppyBonusRepo` |
| `RandoListo2Repo` |
| `RandomEventRewardRepo` |
| `ResearchPostyNoteRepo` |
| `ResearchShapeRepo` |
| `RiftBonusRepo` |
| `RiftConstructMasteryRepo` |
| `RiftMonsterRepo` |
| `RiftSkillMasteryRepo` |
| `RiftTaskRepo` |
| `RoyalResourceRepo` |
| `RunningEventRepo` |
| `SkillRepo` |
| `SneakingFloorRepo` |
| `SneakingMasteryRepo` |
| `SneakingTwinRepo` |
| `SpelunkingAmberRepo` |
| `SpelunkingHaulRepo` |
| `StampBonusIndexRepo` |
| `StatBonusRepo` |
| `SteamAchievementRepo` |
| `SteamAchievementRewardRepo` |
| `SummoningBattleRepo` |
| `TalentEnhancementRepo` |
| `TalentLibraryVipRepo` |
| `TalentRepo` |
| `TextMarkReadoutRepo` |
| `TomeBonusRepo` |
| `WorshipTotemRepo` |
| `WorshipTowerTraitRepo` |
| `WorshipWaveRepo` |
