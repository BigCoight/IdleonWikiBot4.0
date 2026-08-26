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
- `HolesInfo[54]` -- unblocks AmplifierStoneRepo, BellActionRepo, BellBonusRepo, BellImprovementRepo, CourtCaseRepo, GambitBonusRepo, HarpNotesRepo, HarpStringsRepo, HoleJarBonusRepo, HoleJarRepo, MeasurementRepo, MonumentRepo, SedimentRepo, StudyRepo
- `NinjaInfo[37]` -- unblocks EventShopBonusRepo, MeritocratyBonusRepo, VoteBonusRepo
- `NinjaInfo[39]` -- unblocks EventShopBonusRepo, MeritocratyBonusRepo, VoteBonusRepo
- `PlayerCapacities[0]` -- unblocks StorageOrderRepo
- `PlayerCapacities[1]` -- unblocks StorageOrderRepo
- `Spelunky[6]` -- unblocks BigFishBonusRepo, BubbaCharismaBonusRepo, BubbaGiftRepo, BubbaMegafleshRepo, ClamworksBonusRepo, DancingCoralBonusRepo, ElixirRepo, TomeEpilogueBonusRepo, TunnelRepo
- `Spelunky[7]` -- unblocks BigFishBonusRepo, BubbaCharismaBonusRepo, BubbaGiftRepo, BubbaMegafleshRepo, ClamworksBonusRepo, DancingCoralBonusRepo, ElixirRepo, TomeEpilogueBonusRepo, TunnelRepo
- `Spelunky[14]` -- unblocks BigFishBonusRepo, BubbaCharismaBonusRepo, BubbaGiftRepo, BubbaMegafleshRepo, ClamworksBonusRepo, DancingCoralBonusRepo, ElixirRepo, TomeEpilogueBonusRepo, TunnelRepo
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

**99** placeholder fields across **28** repositories, on **93** distinct columns of **26** sections. Asked per column, because a column two models both read is one question and not two.

### `ArcadeShopInfo`

- `ArcadeShopInfo` column 1 -- ArcadeBonus.x1 (ArcadeBonusRepo)
- `ArcadeShopInfo` column 2 -- ArcadeBonus.x2 (ArcadeBonusRepo)

### `BubbaUpg`

- `BubbaUpg` column 1 -- BubbaUpgrade.x0 (BubbaUpgradeRepo)
- `BubbaUpg` column 5 -- BubbaUpgrade.x2 (BubbaUpgradeRepo)
- `BubbaUpg` column 6 -- BubbaUpgrade.x3 (BubbaUpgradeRepo)

### `CardStuff`

- `CardStuff` column 2 -- Card.x1 (CardRepo)
- `CardStuff` column 4 -- Card.x2 (CardRepo)

### `CompanionDB`

- `CompanionDB` column 3 -- Companion.x1 (CompanionRepo)
- `CompanionDB` column 4 -- Companion.x2 (CompanionRepo)
- `CompanionDB` column 5 -- Companion.x3 (CompanionRepo)
- `CompanionDB` column 6 -- Companion.x4 (CompanionRepo)
- `CompanionDB` column 7 -- Companion.x5 (CompanionRepo)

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

### `GuildBonuses`

- `GuildBonuses` column 4 -- GuildBonus.x1 (GuildBonusRepo)
- `GuildBonuses` column 5 -- GuildBonus.x2 (GuildBonusRepo)

### `LampWishes`

- `LampWishes` column 1 -- LampWish.x1 (LampWishRepo)
- `LampWishes` column 2 -- LampWish.x2 (LampWishRepo)
- `LampWishes` column 3 -- LampWish.x3 (LampWishRepo)

### `LegendTalents`

- `LegendTalents` column 3 -- LegendTalent.x3 (LegendTalentRepo)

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

### `WeeklySHOP`

- `WeeklySHOP` column 4 -- WeeklyShop.x1 (WeeklyShopRepo)

### `ZenithMarket`

- `ZenithMarket` column 5 -- ZenithMarket.x1 (ZenithMarketRepo)

### Not asked about

**17** more placeholder fields sit on **4** model(s) no repository declares as its own, and none of them is one column of a section's rows -- `StampData` unpacks a comma-packed description line, and `PostOfficeUpgrade` is one slot of a group that repeats three times along its row. Counted here rather than made into a question that would have to invent an address:

- `ChapterBonus`: x1, x2, x3, x4, x5, x6
- `PostOfficeExtra`: x1, x2, x3, x4, x5
- `PostOfficeUpgrade`: x1, x2
- `StampData`: x1, x2, i10, i12
