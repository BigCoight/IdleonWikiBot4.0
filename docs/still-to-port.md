# Port coverage from 3.0

Measured against game **1.19**, comparing with `IdleonWikiBot3.0-master`.

**93 of 160 ported — 58%.** 67 outstanding.

The source tree holds 165 repositories. 5 are deliberately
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
python -m idleonwikibot.tools.port_coverage --source C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot3.0-master --version 1.19
```

| Bucket | Count |
| --- | ---: |
| [Ported](#ported) | 84 |
| [Renamed](#renamed) | 9 |
| [Dropped](#dropped) | 5 |
| [Outstanding](#outstanding) | 67 |
| **Total** | **165** |

## Outstanding

What is left, hardest last.

| Group | Count |
| --- | ---: |
| [Depends on other repositories](#depends-on-other-repositories) | 23 |
| [Indexed into a ragged section](#indexed-into-a-ragged-section) | 27 |
| [Reads more than one section](#reads-more-than-one-section) | 5 |
| [Section is not available](#section-is-not-available) | 2 |
| [Field mapping cannot be trusted](#field-mapping-cannot-be-trusted) | 6 |
| [Custom parsing](#custom-parsing) | 1 |
| [Not a parsed section](#not-a-parsed-section) | 3 |

### Depends on other repositories

Joins tables the loader must build first. Port the dependencies, then these fall out. The three aggregators live here (decision 56).

| Repository | Area | Section | Reason |
| --- | --- | --- | --- |
| `EnemyRepo` | collections | `--` | depends on 9 repositories: BossDetailRepo, DropTableRepo, EnemyDetailsRepo, EnemyNavRepo, EnemyNoteRepo, EnemyTableRepo, MapDataRepo, RecipeRepo, SpecificItemRepo |
| `ItemRepo` | collections | `--` | depends on 10 repositories: AnvilRepo, DetDropsRepo, ItemNoteRepo, ItemSetRepo, RecipeRepo, SlabItemSortRepo, SourceRepo, SpecificItemRepo, VendorRepo, WikiSetRepo. Decision 56 ports it as a real repository. It will build without `notes` and without the wiki `itemSet`: both come from repositories decision 3 drops. The absence is recorded on the row, not filled with a blank. |
| `AnvilRepo` | item | `AnvilProductionInfo` | depends on 1 repository: ItemDetailRepo |
| `UsesRepo` | item | `--` | depends on 8 repositories: BubbleRepo, BuildingRepo, NpcRepo, PostOfficeRepo, PrayerRepo, RecipeRepo, SaltLickRepo, SpecificItemRepo |
| `VendorRepo` | item | `ShopNames` | depends on 2 repositories: ItemDetailRepo, MapNameRepo |
| `ItemSetRepo` | item/sources | `--` | depends on 1 repository: ItemDetailRepo |
| `SourceRepo` | item/sources | `--` | depends on 16 repositories: AnvilRepo, CustomSourceRepo, DropTableRepo, EnemyDetailsRepo, EnemyTableRepo, FlurboShopRepo, GemShopRepo, ItemDetailRepo, KeychainBonusRepo, NpcRepo, PostOfficeRepo, RecipeRepo, RefineryCostRepo, SkullShopRepo, TaskUnlocksRepo, VendorRepo. The largest port on the list: 347 lines and 16 dependencies, not the eight the brief first claimed. Late work whatever else is done first. |
| `ColosseumRepo` | misc | `ColosseumInfo` | depends on 1 repository: EnemyDetailsRepo |
| `CompassUpgradeRepo` | misc | `CompassUpg` | depends on 1 repository: RandoListRepo |
| `ConstellationsRepo` | misc | `StarQuests` | depends on 1 repository: MapNameRepo |
| `EquipmentSetsRepo` | misc | `EquipmentSets` | depends on 1 repository: RandoListRepo |
| `GemShopRepo` | misc | `MTXinfo` | depends on 1 repository: ItemDetailRepo |
| `NpcHeadRepo` | npc | `Quests` | depends on 1 repository: RandoListRepo. **Port from the local 3.0 tree, not the fork.** The fork removed `birthWeight`, `starSign` and `mothersMaidenName` from `NpcHead`, and decision 4 keeps them. Measured: of 145 models both trees share, this is the only one where the fork carries fewer fields. The fork also turned it into a `FileRepository` over cached wiki JSON, so its `generateRepo` raises. |
| `NpcRepo` | npc | `Quests` | depends on 6 repositories: ItemDetailRepo, NpcHeadRepo, NpcNoteRepo, QuestNameRepo, RecipeRepo, TalentNameRepo |
| `TalentTreeRepo` | talents | `TalentOrder` | depends on 1 repository: ActiveTalentRepo |
| `WeeklyBossRepo` | weeklyboss | `WeeklyBOSS` | depends on 1 repository: WeeklyTaskRepo |
| `BubbleRepo` | world2 | `AlchemyDescription` | depends on 1 repository: ItemDetailRepo |
| `FishPoolRepo` | world2 | `FishPools` | depends on 1 repository: ItemDetailRepo |
| `JewelRepo` | world4 | `JewelDesc` | depends on 1 repository: MealRepo |
| `PetRepo` | world4 | `--` | depends on 3 repositories: PetGeneRepo, PetStatRepo, RandoListRepo |
| `NinjaItemRepo` | world6 | `NjEQ` | depends on 1 repository: SummonEnemyBonusRepo |
| `SummonEnemyRepo` | world6 | `SummonEnemies` | depends on 1 repository: SummonEnemyBonusRepo |
| `TunnelRepo` | world7/spelunking | `Spelunky` | depends on 1 repository: SpelunkingDiscoveryRepo |

### Indexed into a ragged section

The section holds rows of differing width and the repository picks particular ones. Needs the row indices stating explicitly.

| Repository | Area | Section | Reason |
| --- | --- | --- | --- |
| `EmperorBonusRepo` | misc | `EmperorBon` | ragged widths [12, 48]; `[0]` **unverified**; `[1]` = EmperorBon; `[2]` = EmperorBon |
| `AmplifierStoneRepo` | world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7]; `[0]` **unverified**; `[1]` **unverified** |
| `BellActionRepo` | world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7] |
| `BellBonusRepo` | world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7] |
| `BellImprovementRepo` | world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7] |
| `CourtCaseRepo` | world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7]; `[0]` **unverified**; `[1]` **unverified**; `[2]` **unverified**; `[3]` **unverified**; `[4]` **unverified**; `[5]` **unverified** |
| `GambitBonusRepo` | world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7]; `[0]` **unverified**; `[1]` **unverified**; `[2]` **unverified**; `[3]` **unverified** |
| `HarpNotesRepo` | world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7] |
| `HarpStringsRepo` | world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7] |
| `HoleJarBonusRepo` | world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7]; `[54]` **unverified** |
| `HoleJarRepo` | world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7]; `[52]` **unverified** |
| `MeasurementRepo` | world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7] |
| `MonumentRepo` | world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7] |
| `SedimentRepo` | world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7]; `[21]` **unverified** |
| `StudyRepo` | world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7] |
| `SummonEnemyBonusRepo` | world6 | `SummonEnemies` | ragged widths [9, 11, 32, 40, 133, 134]; `[6]` **unverified** |
| `BubbaCharismaBonusRepo` | world7 | `Spelunky` | ragged widths [5, 6, 7, 8, 9, 10]; `[34]` **unverified**; `[35]` **unverified**; `[36]` **unverified** |
| `BubbaGiftRepo` | world7 | `Spelunky` | ragged widths [5, 6, 7, 8, 9, 10]; `[38]` **unverified**; `[39]` **unverified**; `[40]` **unverified** |
| `BubbaMegafleshRepo` | world7 | `Spelunky` | ragged widths [5, 6, 7, 8, 9, 10]; `[37]` **unverified**; `[41]` **unverified** |
| `ClamworksBonusRepo` | world7 | `Spelunky` | ragged widths [5, 6, 7, 8, 9, 10]; `[27]` **unverified**; `[28]` **unverified**; `[29]` **unverified** |
| `DancingCoralBonusRepo` | world7 | `Spelunky` | ragged widths [5, 6, 7, 8, 9, 10]; `[22]` **unverified**; `[23]` **unverified**; `[24]` **unverified** |
| `EventShopBonusRepo` | world7 | `NinjaInfo` | ragged widths [4, 6, 8, 9, 10, 12]; `[0]` **unverified**; `[1]` **unverified**; `[37]` **unverified** |
| `MeritocratyBonusRepo` | world7 | `NinjaInfo` | ragged widths [4, 6, 8, 9, 10, 12]; `[39]` **unverified** |
| `SushiRepo` | world7 | `Research` | ragged widths [1, 3, 4, 5, 10, 11] |
| `TomeEpilogueBonusRepo` | world7 | `Spelunky` | ragged widths [5, 6, 7, 8, 9, 10]; `[0]` **unverified**; `[1]` **unverified**; `[20]` **unverified**; `[21]` **unverified** |
| `VoteBonusRepo` | world7 | `NinjaInfo` | ragged widths [4, 6, 8, 9, 10, 12]; `[36]` **unverified** |
| `ElixirRepo` | world7/spelunking | `Spelunky` | ragged widths [5, 6, 7, 8, 9, 10]; `[16]` **unverified** |

### Reads more than one section

Two or more tables read side by side. Straightforward by hand; the generator only ever handled one.

| Repository | Area | Section | Reason |
| --- | --- | --- | --- |
| `LabBonusRepo` | world4 | `LabMainBonus` | reads 2 sections: LabMainBonus, NinjaInfo |
| `CosmoUpgradeRepo` | world5/hole | `CosmoUpgrades` | reads 2 sections: CosmoUpgrades, HolesInfo |
| `HoleBuildingRepo` | world5/hole | `HolesBuildings` | reads 2 sections: HolesBuildings, HolesInfo |
| `ButtonTaskRepo` | world7 | `ButtonTasks` | reads 2 sections: ButtonTasks, Research |
| `SushiStationUpgradeRepo` | world7 | `SushiUPG` | reads 2 sections: SushiUPG, Research |

### Section is not available

The extractor has no such section for this version. Either the game dropped the table, or the extractor cannot reach it yet.

| Repository | Area | Section | Reason |
| --- | --- | --- | --- |
| `ActiveTalentRepo` | talents | `atkMoveMap` | section atkMoveMap not extracted in 1.19 |
| `ButtonBonusRepo` | world7 | `ButtonBonuses` | section alias 'ButtonBonuses' is not in the source's CodeReader |

### Field mapping cannot be trusted

A field is computed rather than read straight from a column, so auto-mapping would silently produce wrong data.

| Repository | Area | Section | Reason |
| --- | --- | --- | --- |
| `CritterRepo` | item | `TrappingInfo` | a field is computed, not read from a column |
| `GrimoireUpgradeRepo` | misc | `GrimoireUpg` | a field is computed, not read from a column |
| `TesseractUpgradeRepo` | misc | `ArcaneUpg` | a field is computed, not read from a column |
| `UpgradeVaultRepo` | misc | `UpgradeVault` | a field is computed, not read from a column |
| `QuestNameRepo` | npc | `SceneNPCquestInfo` | a field is computed, not read from a column |
| `GodInfoRepo` | world5 | `GodsInfo` | a field is computed, not read from a column |

### Custom parsing

Reads a section but reshapes it in ways the generator cannot infer.

| Repository | Area | Section | Reason |
| --- | --- | --- | --- |
| `CardSetRepo` | misc | `CardSets` | key expression not recognised |

### Not a parsed section

Hand-authored constants dressed as a repository. These belong in `overrides/` rather than being ported.

| Repository | Area | Section | Reason |
| --- | --- | --- | --- |
| `CustomSourceRepo` | item/sources | `--` | declares no section. Not a parsed section: hand-written lists binding items to event boxes. Belongs in `overrides/` rather than being ported as a repository. |
| `OrionMegafeatherRepo` | world7 | `--` | declares no section. Names and descriptions transcribed by hand from the bundle's actor setup, which is not a data function. Either `overrides/`, or teach the extractor to reach it. |
| `PoppyMegafishRepo` | world7 | `--` | declares no section. Names and descriptions transcribed by hand from the bundle's actor setup, which is not a data function. Either `overrides/`, or teach the extractor to reach it. |

## Renamed

Present in 4.0 under another name. The evidence is a shared section and
a field comparison, checked on every run — see `overrides/port_map.toml`.

| Repository | Area | Section | 4.0 name and evidence |
| --- | --- | --- | --- |
| `EctBonusRepo` | bonusmap | `IDforETCbonus` | `EtcBonusRepo` -- Same section and the same id-to-bonus shape. The fork's alias is `IdEctBonus` and its class `EctBonusRepo`, but the game's own section is `IDforETCbonus` -- so the transposed `Ect` was 3.0's, not the game's, and 4.0 spells it `Etc`. Verified by id against the fork's export: 72 shared ids, one difference, id 2 `% DROP CHANCE` -> `% DROP RATE`, which the game renamed after the fork's 2.28-era capture. 35 ids are new since. |
| `DungEnemyRepo` | dungeons | `DungMobs` | `DungeonEnemyRepo` -- Same section, same eight positional columns, same keying by the monster's internal name. Renamed only to spell `Dungeon` out, matching `DungeonItemRepo` and `DungeonEnhancementRepo`, which were renamed the same way for the same reason. 4.0 drops the fork's `getWikiName`, which reached into the monster table from inside the repository; resolving a display name is the consumer's job and it already has `MonsterRepo`. |
| `DungEnhanceRepo` | dungeons | `DungEnhanceINFO` | `DungeonEnhancementRepo` -- Same section and same tiered shape. 4.0 flattens the tiers and keeps the tier on the row, keying `<tier>:<effect>` because one effect appears in more than one tier with different ranges. |
| `DungItemRepo` | dungeons | `DungItems` | `DungeonItemRepo` -- Same section, same eight columns, same keying by item name. 4.0 drops the fork's second section `UnlockinRNGitems`, which the fork read to work out which achievement unlocks each item; `UnlockRNG` is not in 1.19, and `DungeonItemRepo`'s docstring records the absence rather than inventing the two fields. |
| `DungPassivesRepo` | dungeons | `DungPassiveStats` | `DungeonPassiveRepo` -- Both sections, same six positional columns, same two sources keyed `Dungeon` and `Flurbo` in the same order. Renamed twice over: `Dungeon` spelled out, as `DungeonItemRepo`, `DungeonEnemyRepo`, `DungeonEnhancementRepo` and `DungeonTraitRepo` already are, and singular, because an entry is one source's set and the model is `DungeonPassiveSet`. |
| `DungTraitRepo` | dungeons | `TraitDescriptions` | `DungeonTraitRepo` -- Same section, same nine sets, same rank requirements and the same cut of the 28 descriptions -- verified set by set against the fork's nine hand-written slices, which sum to exactly 28. Renamed only to spell `Dungeon` out, as `DungeonItemRepo`, `DungeonEnhancementRepo` and `DungeonEnemyRepo` were. 4.0 drops the fork's `DungTrait` wrapper model, which held a single `name` field and put a `[{"name": "+5 Max HP"}]` tree in the export to carry a list of strings, and moves the set names and rank requirements into `overrides/dungeon_traits.toml`. |
| `EnemyDetailsRepo` | enemies | `scripts.MonsterDefinitions` | `MonsterRepo` -- The fork calls the section `Enemies`; its own CodeReader maps that alias straight to `scripts.MonsterDefinitions`, which is what 4.0 reads. All 18 of `EnemyDetails`'s fields appear on `Monster`, snake-cased one for one, and both key on the `addNewMonster` registration name. 4.0 does not carry `DefFor0`, which the fork computes by Newton iteration over `Damages[0]` rather than reading. |
| `StarSignsRepo` | misc | `StarSigns` | `StarSignRepo` -- Both sections, all 94 signs, same join on the index `SSignInfoUI` writes in its first column. Singular to match the model `StarSign`, which is this project's convention everywhere else -- `CardRepo`/`Card`, `MonsterRepo`/`Monster`. 4.0 keeps the bonus lines as a list where 3.0 joined them into one space-separated string that cannot be split again, and reports a sign with no interface row instead of raising `StopIteration` on it. |
| `TalentNameRepo` | talents | `TalentIconNames` | `TalentRepo` -- The fork calls the section `TalentNames`; its CodeReader maps that alias to `TalentIconNames`. `TalentName` is `name` and `id`, both of which `Talent` carries with the same meaning and the same index-as-id keying. 4.0 also reads `TalentDescriptions` for two further fields, so it is a superset. `TalentTreeRepo` and `ActiveTalentRepo` are *not* covered by this and remain outstanding -- `TalentOrder` and `atkMoveMap` are different tables. |

## Dropped

Deliberately never ported.

| Repository | Area | Section | Reason |
| --- | --- | --- | --- |
| `EnemyNoteRepo` | enemies | `--` | decision 3 -- wiki-scraping repos (sets and notes) -- A `FileRepository` over cached wiki JSON; `generateRepo` raises. |
| `ItemNoteRepo` | item/sources | `--` | decision 3 -- wiki-scraping repos (sets and notes) -- A `FileRepository` over cached wiki JSON; `generateRepo` raises. |
| `WikiSetRepo` | item/sources | `--` | decision 3 -- wiki-scraping repos (sets and notes) -- A `FileRepository` whose `generateRepo` raises: its data is a cached JSON scraped from the wiki, not anything in the bundle. Not to be confused with `ItemSetRepo`, which derives sets from `ItemDetailRepo` and is game data. |
| `WikiSourceRepo` | item/sources | `--` | decision 3 -- wiki-scraping repos (sets and notes) -- A `FileRepository` over cached wiki JSON; `generateRepo` raises. |
| `NPCNoteRepo` | npc | `Quests` | decision 3 -- wiki-scraping repos (sets and notes) -- A `FileRepository` over cached wiki JSON; `generateRepo` raises. The file is `NPCNoteRepo.py` and the class inside it is `NpcNoteRepo`; the file name is what the survey reads. |

## Ported

Already in 4.0 under the same name.

| Repository | Area | Section |
| --- | --- | --- |
| `ArcadeBonusRepo` | arcade | `ArcadeShopInfo` |
| `CardBonusRepo` | bonusmap | `IDforCardBonus` |
| `CardSetBonusRepo` | bonusmap | `IDforCardSETbonus` |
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
| `CardDropChanceRepo` | item | `MonsterDrops` |
| `CardRepo` | item | `CardStuff` |
| `DetDropsRepo` | item | `--` |
| `FishingToolkitRepo` | item | `FishToolkitInfo` |
| `ItemDetailRepo` | item | `Items{i}` |
| `RecipeRepo` | item | `ItemToCraftNAME` |
| `RefineryCostRepo` | item | `RefineryInfo` |
| `SpecificItemRepo` | item | `--` |
| `StampDescriptionRepo` | item | `StampDescriptions` |
| `StatueRepo` | item | `StatueInfo` |
| `TrapBoxRepo` | item | `TrapBoxInfo` |
| `AchievementRepo` | misc | `RegAchieves` |
| `CompanionRepo` | misc | `CompanionDB` |
| `GuildBonusRepo` | misc | `GuildBonuses` |
| `MapNameRepo` | misc | `MapDispName` |
| `MapPortalsRepo` | misc | `MapDetails` |
| `RandoListRepo` | misc | `RANDOlist` |
| `SkullShopRepo` | misc | `SkullShopDesc` |
| `StorageOrderRepo` | misc | `PlayerCapacities` |
| `TaskDescriptionsRepo` | misc | `TaskDescriptions` |
| `TaskShopDescRepo` | misc | `TaskShopDesc` |
| `TaskUnlocksRepo` | misc | `TaskUnlocks` |
| `TomeRepo` | misc | `Tome` |
| `WeeklyActionRepo` | weeklyboss | `WeeklyACTION` |
| `WeeklyShopRepo` | weeklyboss | `WeeklySHOP` |
| `WeeklyTaskRepo` | weeklyboss | `WeeklyTASK` |
| `BribeRepo` | world1 | `BribeDescriptions` |
| `FeatherRepo` | world1 | `Owlz` |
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
| `MealRepo` | world4 | `MealINFO` |
| `PetGeneRepo` | world4 | `PetGenes` |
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
| `IslandInfoRepo` | world5 | `IslandInfo` |
| `SlabItemSortRepo` | world5 | `SlabItemSort` |
| `LampWishRepo` | world5/hole | `LampWishes` |
| `JadeUpgradeRepo` | world6 | `JadeUpg` |
| `MarketInfoRepo` | world6 | `MarketInfo` |
| `NinjaUpgradeRepo` | world6 | `NinjaUpg` |
| `SeedInfoRepo` | world6 | `SeedInfo` |
| `SummonUnitRepo` | world6 | `SummonUnits` |
| `SummonUpgradeRepo` | world6 | `SummonUPG` |
| `BigFishBonusRepo` | world7 | `Spelunky` |
| `BubbaUpgradeRepo` | world7 | `BubbaUpg` |
| `CoralReefUpgradeRepo` | world7 | `CoralReef` |
| `LegendTalentRepo` | world7 | `LegendTalents` |
| `OrionUpgradeRepo` | world7 | `Owlz` |
| `PoppyUpgradeRepo` | world7 | `Owlz` |
| `ResearchGridBonusRepo` | world7 | `ResGridSquares` |
| `ZenithMarketRepo` | world7 | `ZenithMarket` |
| `ChapterRepo` | world7/spelunking | `SpelunkChapters` |
| `DiscoveryRepo` | world7/spelunking | `SpelunkRocks` |
| `UpgradeRepo` | world7/spelunking | `SpelunkUpg` |

## New in 4.0

Repositories with no counterpart in the source tree at all. These are not a
port and are not counted above.

| Repository |
| --- |
| `AssetRepo` |
| `GuildIconRepo` |
| `TitanRepo` |
