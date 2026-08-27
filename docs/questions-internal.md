# Save-slot and ragged-index questions -- internal notes

What the public question list at `docs/questions-for-the-developer.md`
deliberately leaves out: which outstanding repositories an answer would
affect. Computed from the same pass over the deciphered logic, so the two
documents cannot drift apart. Not for the developer -- this names this
project's own repositories.

Build `1.20a`. **2** save containers already answered (DNSM=cache, DummyNumbersStatManager=cache).

## Save containers still open

- `PixelHelperActor`: 328 sites, 18 slots
- `OptionsListAccount`: 246 sites, 120 slots
- `Holes`: 235 sites, 23 slots
- `DummyList`: 105 sites, 2 slots
- `UserInfo`: 103 sites, 1 slots
- `Spelunk`: 91 sites, 20 slots
- `Lv0`: 81 sites, 15 slots
- `Sailing`: 51 sites, 3 slots
- `GemItemsPurchased`: 48 sites, 24 slots
- `Ninja`: 38 sites, 6 slots
- `AnvilPAstats`: 32 sites, 5 slots
- `Tasks`: 31 sites, 4 slots
- `Sushi`: 29 sites, 7 slots
- `RoyalG`: 29 sites, 7 slots
- `DungUpg`: 28 sites, 5 slots
- `GamingSprout`: 27 sites, 4 slots
- `Bubba`: 25 sites, 6 slots
- `SailChests`: 25 sites, 1 slots
- `Gaming`: 24 sites, 7 slots
- `NONdummies`: 23 sites, 14 slots
- `Compass`: 22 sites, 4 slots
- `Rift`: 20 sites, 2 slots
- `CookMaster`: 17 sites, 3 slots
- `CauldronInfo`: 13 sites, 6 slots
- `EquipmentOrder`: 12 sites, 2 slots
- `FarmRank`: 12 sites, 2 slots
- `PlayerMoveMaps`: 11 sites, 3 slots
- `Cards`: 10 sites, 2 slots
- `UpgVault`: 9 sites, 1 slots
- `TotemInfo`: 8 sites, 1 slots
- `Summon`: 7 sites, 4 slots
- `Dream`: 7 sites, 6 slots
- `Divinity`: 7 sites, 3 slots
- `Lab`: 7 sites, 2 slots
- `StatueLevels`: 7 sites, 7 slots
- `CauldronJobs`: 6 sites, 2 slots
- `PostOfficeInfo`: 6 sites, 1 slots
- `Meals`: 5 sites, 2 slots
- `Breeding`: 5 sites, 3 slots
- `KillsLeft2Advance`: 5 sites, 3 slots
- `FarmUpg`: 4 sites, 2 slots
- `MapMonstersList`: 3 sites, 1 slots
- `EquipmentMap`: 3 sites, 1 slots
- `EquipmentQuantity`: 2 sites, 1 slots
- `Exp0`: 2 sites, 1 slots
- `CauldronP2W`: 2 sites, 1 slots
- `Atoms`: 2 sites, 2 slots
- `OptionsList`: 1 sites, 1 slots
- `StampLevel`: 1 sites, 1 slots
- `PetsStored`: 1 sites, 1 slots
- `Ribbon`: 1 sites, 1 slots
- `GetPlayersUsernames`: 1 sites, 1 slots
- `PlayerStuff`: 1 sites, 1 slots

## Ragged indices still open

- `CosmoUpgrades[0]` -- unblocks CosmoUpgradeRepo
- `EmperorBon[0]` -- unblocks EmperorBonusRepo
- `HolesInfo[28]` -- unblocks AmplifierStoneRepo, BellActionRepo, BellBonusRepo, BellImprovementRepo, CourtCaseRepo, GambitBonusRepo, HarpNotesRepo, HarpStringsRepo, HoleJarBonusRepo, HoleJarRepo, MeasurementRepo, MonumentRepo, SedimentRepo, StudyRepo
- `HolesInfo[30]` -- unblocks AmplifierStoneRepo, BellActionRepo, BellBonusRepo, BellImprovementRepo, CourtCaseRepo, GambitBonusRepo, HarpNotesRepo, HarpStringsRepo, HoleJarBonusRepo, HoleJarRepo, MeasurementRepo, MonumentRepo, SedimentRepo, StudyRepo
- `HolesInfo[31]` -- unblocks AmplifierStoneRepo, BellActionRepo, BellBonusRepo, BellImprovementRepo, CourtCaseRepo, GambitBonusRepo, HarpNotesRepo, HarpStringsRepo, HoleJarBonusRepo, HoleJarRepo, MeasurementRepo, MonumentRepo, SedimentRepo, StudyRepo
- `HolesInfo[32]` -- unblocks AmplifierStoneRepo, BellActionRepo, BellBonusRepo, BellImprovementRepo, CourtCaseRepo, GambitBonusRepo, HarpNotesRepo, HarpStringsRepo, HoleJarBonusRepo, HoleJarRepo, MeasurementRepo, MonumentRepo, SedimentRepo, StudyRepo
- `HolesInfo[45]` -- unblocks AmplifierStoneRepo, BellActionRepo, BellBonusRepo, BellImprovementRepo, CourtCaseRepo, GambitBonusRepo, HarpNotesRepo, HarpStringsRepo, HoleJarBonusRepo, HoleJarRepo, MeasurementRepo, MonumentRepo, SedimentRepo, StudyRepo
- `HolesInfo[54]` -- unblocks AmplifierStoneRepo, BellActionRepo, BellBonusRepo, BellImprovementRepo, CourtCaseRepo, GambitBonusRepo, HarpNotesRepo, HarpStringsRepo, HoleJarBonusRepo, HoleJarRepo, MeasurementRepo, MonumentRepo, SedimentRepo, StudyRepo
- `HolesInfo[60]` -- unblocks AmplifierStoneRepo, BellActionRepo, BellBonusRepo, BellImprovementRepo, CourtCaseRepo, GambitBonusRepo, HarpNotesRepo, HarpStringsRepo, HoleJarBonusRepo, HoleJarRepo, MeasurementRepo, MonumentRepo, SedimentRepo, StudyRepo
- `HolesInfo[68]` -- unblocks AmplifierStoneRepo, BellActionRepo, BellBonusRepo, BellImprovementRepo, CourtCaseRepo, GambitBonusRepo, HarpNotesRepo, HarpStringsRepo, HoleJarBonusRepo, HoleJarRepo, MeasurementRepo, MonumentRepo, SedimentRepo, StudyRepo
- `HolesInfo[69]` -- unblocks AmplifierStoneRepo, BellActionRepo, BellBonusRepo, BellImprovementRepo, CourtCaseRepo, GambitBonusRepo, HarpNotesRepo, HarpStringsRepo, HoleJarBonusRepo, HoleJarRepo, MeasurementRepo, MonumentRepo, SedimentRepo, StudyRepo
- `NinjaInfo[37]` -- unblocks EventShopBonusRepo, MeritocratyBonusRepo, VoteBonusRepo
- `NinjaInfo[39]` -- unblocks EventShopBonusRepo, MeritocratyBonusRepo, VoteBonusRepo
- `PlayerCapacities[0]` -- unblocks StorageOrderRepo
- `PlayerCapacities[1]` -- unblocks StorageOrderRepo
- `Spelunky[16]` -- unblocks BigFishBonusRepo, BubbaCharismaBonusRepo, BubbaGiftRepo, BubbaMegafleshRepo, ClamworksBonusRepo, DancingCoralBonusRepo, ElixirRepo, TomeEpilogueBonusRepo, TunnelRepo
- `Spelunky[23]` -- unblocks BigFishBonusRepo, BubbaCharismaBonusRepo, BubbaGiftRepo, BubbaMegafleshRepo, ClamworksBonusRepo, DancingCoralBonusRepo, ElixirRepo, TomeEpilogueBonusRepo, TunnelRepo
- `Spelunky[27]` -- unblocks BigFishBonusRepo, BubbaCharismaBonusRepo, BubbaGiftRepo, BubbaMegafleshRepo, ClamworksBonusRepo, DancingCoralBonusRepo, ElixirRepo, TomeEpilogueBonusRepo, TunnelRepo
- `Spelunky[35]` -- unblocks BigFishBonusRepo, BubbaCharismaBonusRepo, BubbaGiftRepo, BubbaMegafleshRepo, ClamworksBonusRepo, DancingCoralBonusRepo, ElixirRepo, TomeEpilogueBonusRepo, TunnelRepo
- `Spelunky[36]` -- unblocks BigFishBonusRepo, BubbaCharismaBonusRepo, BubbaGiftRepo, BubbaMegafleshRepo, ClamworksBonusRepo, DancingCoralBonusRepo, ElixirRepo, TomeEpilogueBonusRepo, TunnelRepo
- `Spelunky[38]` -- unblocks BigFishBonusRepo, BubbaCharismaBonusRepo, BubbaGiftRepo, BubbaMegafleshRepo, ClamworksBonusRepo, DancingCoralBonusRepo, ElixirRepo, TomeEpilogueBonusRepo, TunnelRepo
- `Spelunky[39]` -- unblocks BigFishBonusRepo, BubbaCharismaBonusRepo, BubbaGiftRepo, BubbaMegafleshRepo, ClamworksBonusRepo, DancingCoralBonusRepo, ElixirRepo, TomeEpilogueBonusRepo, TunnelRepo
- `Spelunky[40]` -- unblocks BigFishBonusRepo, BubbaCharismaBonusRepo, BubbaGiftRepo, BubbaMegafleshRepo, ClamworksBonusRepo, DancingCoralBonusRepo, ElixirRepo, TomeEpilogueBonusRepo, TunnelRepo
- `SummonEnemies[1]` -- unblocks SummonEnemyBonusRepo, SummonEnemyRepo
- `SummonEnemies[2]` -- unblocks SummonEnemyBonusRepo, SummonEnemyRepo
- `SummonEnemies[3]` -- unblocks SummonEnemyBonusRepo, SummonEnemyRepo
- `SummonEnemies[4]` -- unblocks SummonEnemyBonusRepo, SummonEnemyRepo
- `SummonEnemies[6]` -- unblocks SummonEnemyBonusRepo, SummonEnemyRepo
- `WeeklySHOP[0]` -- unblocks WeeklyShopRepo

## Unnamed columns still open

**188** placeholder fields across **53** repositories, on **182** distinct columns of **51** sections. Asked per column, because a column two models both read is one question and not two.

### `AccountWideQuests`

- `AccountWideQuests` column 1 -- AccountWideQuest.x1 (AccountWideQuestRepo)
- `AccountWideQuests` column 2 -- AccountWideQuest.x2 (AccountWideQuestRepo)

### `AlchemyDescription`

- `AlchemyDescription` column 1 -- Bubble.x1 (BubbleRepo)
- `AlchemyDescription` column 2 -- Bubble.x2 (BubbleRepo)

### `ArcadeShopInfo`

- `ArcadeShopInfo` column 1 -- ArcadeBonus.x1 (ArcadeBonusRepo)
- `ArcadeShopInfo` column 2 -- ArcadeBonus.x2 (ArcadeBonusRepo)

### `ArcaneUpg`

- `ArcaneUpg` column 3 -- TieredUpgrade.x1 (TesseractUpgradeRepo)
- `ArcaneUpg` column 7 -- TieredUpgrade.x2 (TesseractUpgradeRepo)
- `ArcaneUpg` column 8 -- TieredUpgrade.x3 (TesseractUpgradeRepo)

### `ArmoryUpg`

- `ArmoryUpg` column 3 -- TieredUpgrade.x1 (ArmoryUpgradeRepo)
- `ArmoryUpg` column 7 -- TieredUpgrade.x2 (ArmoryUpgradeRepo)
- `ArmoryUpg` column 8 -- TieredUpgrade.x3 (ArmoryUpgradeRepo)

### `BubbaUpg`

- `BubbaUpg` column 1 -- BubbaUpgrade.x0 (BubbaUpgradeRepo)
- `BubbaUpg` column 5 -- BubbaUpgrade.x2 (BubbaUpgradeRepo)
- `BubbaUpg` column 6 -- BubbaUpgrade.x3 (BubbaUpgradeRepo)

### `ButtonTasks`

- `ButtonTasks` column 4 -- ButtonTask.x1 (ButtonTaskRepo)

### `CardStuff`

- `CardStuff` column 2 -- Card.x1 (CardRepo)
- `CardStuff` column 4 -- Card.x2 (CardRepo)

### `ClassFamilyBonuses`

- `ClassFamilyBonuses` column 1 -- GameClass.x1 (GameClassRepo)
- `ClassFamilyBonuses` column 2 -- GameClass.x2 (GameClassRepo)
- `ClassFamilyBonuses` column 4 -- GameClass.x3 (GameClassRepo)
- `ClassFamilyBonuses` column 5 -- GameClass.x4 (GameClassRepo)
- `ClassFamilyBonuses` column 6 -- GameClass.x5 (GameClassRepo)

### `ColosseumInfo`

- `ColosseumInfo` column 0 -- Colosseum.x1 (ColosseumRepo)
- `ColosseumInfo` column 1 -- Colosseum.x2 (ColosseumRepo)
- `ColosseumInfo` column 2 -- Colosseum.x3 (ColosseumRepo)
- `ColosseumInfo` column 3 -- Colosseum.x4 (ColosseumRepo)
- `ColosseumInfo` column 4 -- Colosseum.x5 (ColosseumRepo)
- `ColosseumInfo` column 5 -- Colosseum.x6 (ColosseumRepo)
- `ColosseumInfo` column 9 -- Colosseum.x7 (ColosseumRepo)
- `ColosseumInfo` column 10 -- Colosseum.x8 (ColosseumRepo)
- `ColosseumInfo` column 11 -- Colosseum.x9 (ColosseumRepo)
- `ColosseumInfo` column 12 -- Colosseum.x10 (ColosseumRepo)
- `ColosseumInfo` column 13 -- Colosseum.x11 (ColosseumRepo)
- `ColosseumInfo` column 14 -- Colosseum.x12 (ColosseumRepo)

### `CompanionDB`

- `CompanionDB` column 3 -- Companion.x1 (CompanionRepo)
- `CompanionDB` column 4 -- Companion.x2 (CompanionRepo)
- `CompanionDB` column 5 -- Companion.x3 (CompanionRepo)
- `CompanionDB` column 6 -- Companion.x4 (CompanionRepo)
- `CompanionDB` column 7 -- Companion.x5 (CompanionRepo)

### `CompassUpg`

- `CompassUpg` column 6 -- CompassUpgrade.x1 (CompassUpgradeRepo)
- `CompassUpg` column 7 -- CompassUpgrade.x2 (CompassUpgradeRepo)
- `CompassUpg` column 8 -- CompassUpgrade.x3 (CompassUpgradeRepo)
- `CompassUpg` column 9 -- CompassUpgrade.x4 (CompassUpgradeRepo)
- `CompassUpg` column 10 -- CompassUpgrade.x5 (CompassUpgradeRepo)

### `CoralReef`

- `CoralReef` column 1 -- CoralReefUpgrade.x0 (CoralReefUpgradeRepo)
- `CoralReef` column 2 -- CoralReefUpgrade.x1 (CoralReefUpgradeRepo)
- `CoralReef` column 3 -- CoralReefUpgrade.x2 (CoralReefUpgradeRepo)
- `CoralReef` column 4 -- CoralReefUpgrade.x3 (CoralReefUpgradeRepo)
- `CoralReef` column 5 -- CoralReefUpgrade.x4 (CoralReefUpgradeRepo)
- `CoralReef` column 6 -- CoralReefUpgrade.x5 (CoralReefUpgradeRepo)
- `CoralReef` column 7 -- CoralReefUpgrade.x6 (CoralReefUpgradeRepo)
- `CoralReef` column 8 -- CoralReefUpgrade.x7 (CoralReefUpgradeRepo)
- `CoralReef` column 9 -- CoralReefUpgrade.x8 (CoralReefUpgradeRepo)
- `CoralReef` column 10 -- CoralReefUpgrade.x9 (CoralReefUpgradeRepo)
- `CoralReef` column 11 -- CoralReefUpgrade.x10 (CoralReefUpgradeRepo)
- `CoralReef` column 12 -- CoralReefUpgrade.x11 (CoralReefUpgradeRepo)

### `DreamUpg`

- `DreamUpg` column 2 -- DreamUpgrade.x1 (DreamUpgradeRepo)
- `DreamUpg` column 3 -- DreamUpgrade.x2 (DreamUpgradeRepo)

### `GamingPalette`

- `GamingPalette` column 9 -- GamingPalette.x9 (GamingPaletteRepo)

### `GamingUpg`

- `GamingUpg` column 1 -- GamingSuperbit.x1 (GamingSuperbitsRepo)
- `GamingUpg` column 2 -- GamingSuperbit.x2 (GamingSuperbitsRepo)

### `GamingUpgrades`

- `GamingUpgrades` column 1 -- GamingUpgrade.x1 (GamingUpgradeRepo)
- `GamingUpgrades` column 2 -- GamingUpgrade.x2 (GamingUpgradeRepo)
- `GamingUpgrades` column 3 -- GamingUpgrade.x3 (GamingUpgradeRepo)
- `GamingUpgrades` column 4 -- GamingUpgrade.x4 (GamingUpgradeRepo)

### `GrimoireUpg`

- `GrimoireUpg` column 3 -- TieredUpgrade.x1 (GrimoireUpgradeRepo)
- `GrimoireUpg` column 7 -- TieredUpgrade.x2 (GrimoireUpgradeRepo)
- `GrimoireUpg` column 8 -- TieredUpgrade.x3 (GrimoireUpgradeRepo)

### `GuildBonuses`

- `GuildBonuses` column 4 -- GuildBonus.x1 (GuildBonusRepo)
- `GuildBonuses` column 5 -- GuildBonus.x2 (GuildBonusRepo)

### `HolesBuildings`

- `HolesBuildings` column 1 -- HoleBuilding.x1 (HoleBuildingRepo)
- `HolesBuildings` column 2 -- HoleBuilding.x2 (HoleBuildingRepo)
- `HolesBuildings` column 4 -- HoleBuilding.x3 (HoleBuildingRepo)

### `IslandInfo`

- `IslandInfo` column 6 -- IslandInfo.x1 (IslandInfoRepo)

### `LampWishes`

- `LampWishes` column 1 -- LampWish.x1 (LampWishRepo)
- `LampWishes` column 2 -- LampWish.x2 (LampWishRepo)
- `LampWishes` column 3 -- LampWish.x3 (LampWishRepo)

### `LegendTalents`

- `LegendTalents` column 3 -- LegendTalent.x3 (LegendTalentRepo)

### `MTXinfo`

- `MTXinfo` column 4 -- GemShopItem.x1 (GemShopRepo)

### `MainQuests`

- `MainQuests` column 0 -- MainQuestLine.x1 (MainQuestRepo)
- `MainQuests` column 1 -- MainQuestLine.x2 (MainQuestRepo)
- `MainQuests` column 2 -- MainQuestLine.x3 (MainQuestRepo)

### `MarketExoticInfo`

- `MarketExoticInfo` column 2 -- ExoticMarketUpgrade.x1 (ExoticMarketRepo)
- `MarketExoticInfo` column 3 -- ExoticMarketUpgrade.x2 (ExoticMarketRepo)
- `MarketExoticInfo` column 4 -- ExoticMarketUpgrade.x3 (ExoticMarketRepo)
- `MarketExoticInfo` column 5 -- ExoticMarketUpgrade.x4 (ExoticMarketRepo)

### `MineheadUPG`

- `MineheadUPG` column 4 -- SushiStationUpgrade.x1 (MineheadUpgradeRepo)

### `Occurrences`

- `Occurrences` column 1 -- Occurrence.x1 (OccurrenceRepo)
- `Occurrences` column 2 -- Occurrence.x2 (OccurrenceRepo)
- `Occurrences` column 3 -- Occurrence.x3 (OccurrenceRepo)
- `Occurrences` column 4 -- Occurrence.x4 (OccurrenceRepo)
- `Occurrences` column 5 -- Occurrence.x5 (OccurrenceRepo)
- `Occurrences` column 6 -- Occurrence.x6 (OccurrenceRepo)

### `OrbletMarket`

- `OrbletMarket` column 1 -- OrbletMarketUpgrade.x1 (OrbletMarketRepo)
- `OrbletMarket` column 2 -- OrbletMarketUpgrade.x2 (OrbletMarketRepo)
- `OrbletMarket` column 3 -- OrbletMarketUpgrade.x3 (OrbletMarketRepo)
- `OrbletMarket` column 4 -- OrbletMarketUpgrade.x4 (OrbletMarketRepo)
- `OrbletMarket` column 5 -- OrbletMarketUpgrade.x5 (OrbletMarketRepo)

### `Owlz`

- `Owlz` column 1 -- Feather.x1 (FeatherRepo), OwlUpgrade.x0 (OrionUpgradeRepo), OwlUpgrade.x0 (PoppyUpgradeRepo)
- `Owlz` column 2 -- Feather.x2 (FeatherRepo), OwlUpgrade.x1 (OrionUpgradeRepo), OwlUpgrade.x1 (PoppyUpgradeRepo)
- `Owlz` column 3 -- Feather.x3 (FeatherRepo)
- `Owlz` column 6 -- Feather.x4 (FeatherRepo), OwlUpgrade.x2 (OrionUpgradeRepo), OwlUpgrade.x2 (PoppyUpgradeRepo)

### `PetGenes`

- `PetGenes` column 2 -- PetGene.x2 (PetGeneRepo)

### `PetStats`

- `PetStats` column 1 -- PetStat.x1 (PetStatRepo)
- `PetStats` column 2 -- PetStat.x2 (PetStatRepo)
- `PetStats` column 3 -- PetStat.x3 (PetStatRepo)
- `PetStats` column 4 -- PetStat.x4 (PetStatRepo)

### `PrayerInfo`

- `PrayerInfo` column 3 -- Prayer.x1 (PrayerRepo)
- `PrayerInfo` column 4 -- Prayer.x2 (PrayerRepo)

### `ResGridSquares`

- `ResGridSquares` column 2 -- ResearchGridBonus.x1 (ResearchGridBonusRepo)
- `ResGridSquares` column 3 -- ResearchGridBonus.x2 (ResearchGridBonusRepo)
- `ResGridSquares` column 4 -- ResearchGridBonus.x3 (ResearchGridBonusRepo)
- `ResGridSquares` column 5 -- ResearchGridBonus.x4 (ResearchGridBonusRepo)

### `RoyalResources`

- `RoyalResources` column 0 -- RoyalResource.x1 (RoyalResourceRepo)
- `RoyalResources` column 1 -- RoyalResource.x2 (RoyalResourceRepo)
- `RoyalResources` column 2 -- RoyalResource.x3 (RoyalResourceRepo)
- `RoyalResources` column 3 -- RoyalResource.x4 (RoyalResourceRepo)

### `SigilDesc`

- `SigilDesc` column 7 -- Sigil.x1 (SigilRepo)
- `SigilDesc` column 8 -- Sigil.x2 (SigilRepo)
- `SigilDesc` column 9 -- Sigil.x3 (SigilRepo)
- `SigilDesc` column 10 -- Sigil.x4 (SigilRepo)
- `SigilDesc` column 11 -- Sigil.x5 (SigilRepo)
- `SigilDesc` column 12 -- Sigil.x6 (SigilRepo)

### `SpelunkRocks`

- `SpelunkRocks` column 2 -- SpelunkingDiscovery.x1 (DiscoveryRepo)
- `SpelunkRocks` column 4 -- SpelunkingDiscovery.x2 (DiscoveryRepo)
- `SpelunkRocks` column 5 -- SpelunkingDiscovery.x3 (DiscoveryRepo)
- `SpelunkRocks` column 6 -- SpelunkingDiscovery.x4 (DiscoveryRepo)
- `SpelunkRocks` column 7 -- SpelunkingDiscovery.x5 (DiscoveryRepo)

### `SpelunkUpg`

- `SpelunkUpg` column 5 -- SpelunkingUpgrade.x1 (UpgradeRepo)
- `SpelunkUpg` column 8 -- SpelunkingUpgrade.x2 (UpgradeRepo)
- `SpelunkUpg` column 9 -- SpelunkingUpgrade.x3 (UpgradeRepo)

### `Spelunky`

- `Spelunky[18]`, comma-separated, value 2 -- BigFishBonus.x0 (BigFishBonusRepo)
- `Spelunky[18]`, comma-separated, value 3 -- BigFishBonus.x1 (BigFishBonusRepo)

### `StarQuests`

- `StarQuests` column 1 -- Constellation.x1 (ConstellationRepo)
- `StarQuests` column 4 -- Constellation.x2 (ConstellationRepo)
- `StarQuests` column 5 -- Constellation.x3 (ConstellationRepo)

### `SteamAchieves`

- `SteamAchieves` column 0 -- SteamAchieveRow.x1 (SteamAchieveRepo)
- `SteamAchieves` column 1 -- SteamAchieveRow.x2 (SteamAchieveRepo)
- `SteamAchieves` column 2 -- SteamAchieveRow.x3 (SteamAchieveRepo)
- `SteamAchieves` column 3 -- SteamAchieveRow.x4 (SteamAchieveRepo)

### `SushiUPG`

- `SushiUPG` column 4 -- SushiStationUpgrade.x1 (SushiStationUpgradeRepo)

### `TDtraits`

- `TDtraits` column 1 -- TowerTrait.x1 (TowerTraitRepo)
- `TDtraits` column 2 -- TowerTrait.x2 (TowerTraitRepo)
- `TDtraits` column 4 -- TowerTrait.x3 (TowerTraitRepo)
- `TDtraits` column 5 -- TowerTrait.x4 (TowerTraitRepo)

### `TaskDescriptions`

- `TaskDescriptions` column 2 -- TaskDescription.x1 (TaskDescriptionRepo)
- `TaskDescriptions` column 3 -- TaskDescription.x2 (TaskDescriptionRepo)

### `TaskShopDesc`

- `TaskShopDesc` column 2 -- TaskShopEntry.x1 (TaskShopDescRepo)
- `TaskShopDesc` column 3 -- TaskShopEntry.x2 (TaskShopDescRepo)
- `TaskShopDesc` column 4 -- TaskShopEntry.x3 (TaskShopDescRepo)
- `TaskShopDesc` column 5 -- TaskShopEntry.x4 (TaskShopDescRepo)
- `TaskShopDesc` column 6 -- TaskShopEntry.x5 (TaskShopDescRepo)
- `TaskShopDesc` column 9 -- TaskShopEntry.x6 (TaskShopDescRepo)
- `TaskShopDesc` column 11 -- TaskShopEntry.x7 (TaskShopDescRepo)

### `Titans`

- `Titans` column 1 -- Titan.x1 (TitanRepo)
- `Titans` column 2 -- Titan.x2 (TitanRepo)
- `Titans` column 3 -- Titan.x3 (TitanRepo)
- `Titans` column 4 -- Titan.x4 (TitanRepo)
- `Titans` column 5 -- Titan.x5 (TitanRepo)
- `Titans` column 6 -- Titan.x6 (TitanRepo)
- `Titans` column 7 -- Titan.x7 (TitanRepo)
- `Titans` column 8 -- Titan.x8 (TitanRepo)
- `Titans` column 9 -- Titan.x9 (TitanRepo)
- `Titans` column 10 -- Titan.x10 (TitanRepo)
- `Titans` column 11 -- Titan.x11 (TitanRepo)
- `Titans` column 12 -- Titan.x12 (TitanRepo)

### `TrappingInfo`

- `TrappingInfo` column 1 -- Critter.x1 (CritterRepo)
- `TrappingInfo` column 3 -- Critter.x2 (CritterRepo)

### `UpgradeVault`

- `UpgradeVault` column 3 -- TieredUpgrade.x1 (UpgradeVaultRepo)
- `UpgradeVault` column 7 -- TieredUpgrade.x2 (UpgradeVaultRepo)
- `UpgradeVault` column 8 -- TieredUpgrade.x3 (UpgradeVaultRepo)

### `WeeklySHOP`

- `WeeklySHOP` column 4 -- WeeklyShop.x1 (WeeklyShopRepo)

### `WorshipBASEinfos`

- `WorshipBASEinfos` column 0 -- WorshipTotem.x1 (WorshipRepo)
- `WorshipBASEinfos` column 1 -- WorshipTotem.x2 (WorshipRepo)
- `WorshipBASEinfos` column 3 -- WorshipTotem.x3 (WorshipRepo)
- `WorshipBASEinfos` column 4 -- WorshipTotem.x4 (WorshipRepo)
- `WorshipBASEinfos` column 5 -- WorshipTotem.x5 (WorshipRepo)
- `WorshipBASEinfos` column 6 -- WorshipTotem.x6 (WorshipRepo)
- `WorshipBASEinfos` column 7 -- WorshipTotem.x7 (WorshipRepo)
- `WorshipBASEinfos` column 8 -- WorshipTotem.x8 (WorshipRepo)

### `ZenithMarket`

- `ZenithMarket` column 5 -- ZenithMarket.x1 (ZenithMarketRepo)

### Not asked about

**22** more placeholder fields sit on **6** model(s) no repository declares as its own, and none of them is one column of a section's rows -- `StampData` unpacks a comma-packed description line, and `PostOfficeUpgrade` is one slot of a group that repeats three times along its row. Counted here rather than made into a question that would have to invent an address:

- `ChapterBonus`: x1, x2, x3, x4, x5, x6
- `DungeonPassive`: x1, x2
- `PostOfficeExtra`: x1, x2, x3, x4, x5
- `PostOfficeUpgrade`: x1, x2
- `StampData`: x1, x2, i10, i12
- `VaultUpgrade`: x1, x2, x3
