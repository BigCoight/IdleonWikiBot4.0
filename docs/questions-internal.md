# Save-slot and ragged-index questions -- internal notes

What the public question list at `docs/questions-for-the-developer.md`
deliberately leaves out: which outstanding repositories an answer would
affect. Computed from the same pass over the deciphered logic, so the two
documents cannot drift apart. Not for the developer -- this names this
project's own repositories.

Build `1.19`. **2** save containers already answered (DNSM=cache, DummyNumbersStatManager=cache).

## Save containers still open

- `PixelHelperActor`: 325 sites, 18 slots
- `OptionsListAccount`: 262 sites, 120 slots
- `Holes`: 235 sites, 23 slots
- `UserInfo`: 105 sites, 1 slots
- `DummyList`: 105 sites, 2 slots
- `Spelunk`: 81 sites, 19 slots
- `Lv0`: 80 sites, 15 slots
- `Sailing`: 51 sites, 3 slots
- `GemItemsPurchased`: 48 sites, 24 slots
- `Ninja`: 38 sites, 6 slots
- `AnvilPAstats`: 32 sites, 5 slots
- `Tasks`: 31 sites, 4 slots
- `Sushi`: 29 sites, 7 slots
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
