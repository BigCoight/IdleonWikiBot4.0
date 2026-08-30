# Asset families still to identify

Each row is a set of asset files named `<prefix><number>`, which is the
game rendering some table as pictures. Naming the pictures means saying
which table -- and that is a judgement I should not make on a size
coincidence, so these are proposals, not findings.

To confirm one, add it to `overrides/asset_families.toml`:

```toml
[[family]]
prefix = "SumUpgIc"
repo = "SummonUpgradeRepo"
offset = 0            # index of the first member
evidence = "code"     # code | count | wiki
```

`offset` is the number on the *first* file: `Statue1.png` is the first
statue, so offset 1.

**36 families confirmed**, covering 1753 assets. **269 left**, covering 7563.

A further **71 families**, covering 1598 assets, are
left out because every one of their files is already named some other way --
usually because the filename *is* an item's internal name, so the game has
already said what the picture is. A binding there could only restate the
answer or override it with a worse one, and proposing one spends a review
slot on a question nobody has.

## This round

The 20 best-evidenced of the 269 -- a sitting's review. Confirm
what you can, then regenerate: each binding that lands gives the next
round better evidence than this one had.

Every family here is built by name somewhere in the bundle. One that
matches a repository on size alone is not here and should not be -- 127
families match something by size, and most of those mean nothing.

### `Sushi` -- 63 files, 0..62

The game reads **Sushi**'s own section where it builds this filename, and there is one file for each of its 63 rows. This is the game's own answer and wants only a sanity check.

- Built in: `initialize3`, `SushiStuff.FuelGen`
- Reads: `Sushi`, `Research`
- Same size as: TesseractUpgrade, Sushi -- a hint only
- Name resembles: Sushi, SushiStationUpgrade -- a hint only

```toml
[[family]]
prefix = "Sushi"
repo = "SushiRepo"
offset = 0
evidence = "code"
```

### `HoleUIbuildUpg` -- 107 files, 0..106

The game reads **HoleBuilding**'s own section where it builds this filename, and there is one file for each of its 107 rows. This is the game's own answer and wants only a sanity check.

- Reads: `HolesInfo`
- Same size as: EtcBonus, HoleBuilding -- a hint only
- Name resembles: HoleBuilding, FountainUpgrade, MineheadUpgrade -- a hint only

```toml
[[family]]
prefix = "HoleUIbuildUpg"
repo = "HoleBuildingRepo"
offset = 0
evidence = "code"
```

### `SushiUpg` -- 45 files, 0..44

The game reads **SushiStationUpgrade**'s own section where it builds this filename, and there is one file for each of its 45 rows. This is the game's own answer and wants only a sanity check.

- Reads: `Research`
- Same size as: SushiStationUpgrade -- a hint only
- Name resembles: Sushi, SushiStationUpgrade, SummonUpgrade -- a hint only

```toml
[[family]]
prefix = "SushiUpg"
repo = "SushiStationUpgradeRepo"
offset = 0
evidence = "code"
```

### `RGres` -- 80 files, 0..79

The game reads **RoyalResource**'s own section where it builds this filename, and there is one file for each of its 80 rows. This is the game's own answer and wants only a sanity check.

- Reads: `RoyalResources`, `ArmoryUpg`
- Same size as: Occurrence, ExoticMarket, RoyalResource -- a hint only

```toml
[[family]]
prefix = "RGres"
repo = "RoyalResourceRepo"
offset = 0
evidence = "code"
```

### `ChestB` -- 10 files, 1..11

The game reads **Colosseum**'s own section where it builds this filename, but the family has 10 files for its 6 rows. What are the extra 4 pictures?

- Reads: `OptionsListAccount`, `ColosseumInfo`
- Same size as: GamingBox, GodInfo, HarpNotes -- a hint only

```toml
[[family]]
prefix = "ChestB"
repo = "?"
offset = 1
evidence = "?"
```

### `GemP` -- 55 files, 1..57

Built where the game reads `CalcTalentDL1`, but no repository owning one of those is the right size. Which table does the number count through?

- Built in: `TalentCalc`, `Labb.Dist`
- Same size as: GrimoireUpgrade -- a hint only
- Name resembles: GemShop -- a hint only

```toml
[[family]]
prefix = "GemP"
repo = "?"
offset = 1
evidence = "?"
```

### `StampA` -- 46 files, 1..129

Built where the game reads `DummyNumbersStatManager`, but no repository owning one of those is the right size. Which table does the number count through?

- Built in: `RunCodeOfType.StampNames`, `StampDetails`
- Same size as: TalentTree -- a hint only
- Name resembles: StampBonusIndex, StampDescription -- a hint only

```toml
[[family]]
prefix = "StampA"
repo = "?"
offset = 1
evidence = "?"
```

### `StatueG` -- 33 files, 1..33

Built where the game reads `StatueG`, `ItemDefinitionsGET`, but no repository owning one of those is the right size. Which table does the number count through?

- Built in: `QuestComplete`, `initialize2`
- Same size as: CosmoUpgrade -- a hint only
- Name resembles: Statue, PetStat -- a hint only

```toml
[[family]]
prefix = "StatueG"
repo = "?"
offset = 1
evidence = "?"
```

### `StampC` -- 29 files, 1..121

Built where the game reads `DummyNumbersStatManager`, `StampLevel`, but no repository owning one of those is the right size. Which table does the number count through?

- Built in: `RunCodeOfType.StampNames`, `StampDetails`
- Same size as: Feather, TerritoryFight, NinjaUpgrade -- a hint only
- Name resembles: StampDescription, StampBonusIndex -- a hint only

```toml
[[family]]
prefix = "StampC"
repo = "?"
offset = 1
evidence = "?"
```

### `Ribbon` -- 28 files, 0..27

Built where the game reads `Ribbon`, `Meals`, but no repository owning one of those is the right size. Which table does the number count through?

- Built in: `initialize3`, `ActionBlock`
- Same size as: BubbaUpgrade -- a hint only
- Name resembles: RiftBonus -- a hint only

```toml
[[family]]
prefix = "Ribbon"
repo = "?"
offset = 0
evidence = "?"
```

### `GemQ` -- 19 files, 1..19

Built where the game reads `CalcTalentDL1`, but no repository owning one of those is the right size. Which table does the number count through?

- Built in: `TalentCalc`, `Labb.Dist`
- Same size as: FlurboShop, EquipmentSet -- a hint only
- Name resembles: GemShop -- a hint only

```toml
[[family]]
prefix = "GemQ"
repo = "?"
offset = 1
evidence = "?"
```

### `StatusSkull` -- 17 files, 0..16

Built where the game reads `PixelHelperActor`, `Holes`, but no repository owning one of those is the right size. Which table does the number count through?

- Built in: `MonsterKill`, `dungeonKill`
- Same size as: IslandInfo -- a hint only
- Name resembles: SkullShop, PetStat -- a hint only

```toml
[[family]]
prefix = "StatusSkull"
repo = "?"
offset = 0
evidence = "?"
```

### `NjItem` -- 15 files, 0..14

Built where the game reads `Ninja`, but no repository owning one of those is the right size. Which table does the number count through?

- Built in: `performETCaction`, `Ninja.GenerateItem`
- Same size as: CardSet, AtomCollider, Tunnel -- a hint only
- Name resembles: Item, NinjaItem, ItemSet -- a hint only

```toml
[[family]]
prefix = "NjItem"
repo = "?"
offset = 0
evidence = "?"
```

### `MaxCapBagF` -- 13 files, 0..12

Built where the game reads `AFKtarget`, `MonsterDefinitionsGET`, but no repository owning one of those is the right size. Which table does the number count through?

- Built in: `DamageDealed`, `RunCodeOfTypeXforThingY.OverkillStuffs`
- Same size as: CardSetBonus, PetUpgrade, RiftBonus -- a hint only
- Name resembles: CarryCapacity -- a hint only

```toml
[[family]]
prefix = "MaxCapBagF"
repo = "?"
offset = 0
evidence = "?"
```

### `MaxCapBagT` -- 13 files, 0..12

Built where the game reads `AFKtarget`, `MonsterDefinitionsGET`, but no repository owning one of those is the right size. Which table does the number count through?

- Built in: `DamageDealed`, `RunCodeOfTypeXforThingY.OverkillStuffs`
- Same size as: CardSetBonus, PetUpgrade, RiftBonus -- a hint only
- Name resembles: CarryCapacity -- a hint only

```toml
[[family]]
prefix = "MaxCapBagT"
repo = "?"
offset = 0
evidence = "?"
```

### `PetEgg` -- 11 files, 1..11

Built where the game reads `Breeding`, `ItemQuantity`, but no repository owning one of those is the right size. Which table does the number count through?

- Built in: `SkullShopDesc`, `MonsterDrops`
- Same size as: Critter, TalentEnhancement, SaltLick -- a hint only
- Name resembles: Pet, PetGene, PetUpgrade -- a hint only

```toml
[[family]]
prefix = "PetEgg"
repo = "?"
offset = 1
evidence = "?"
```

### `Dung` -- 8 files, 1..8

Built where the game reads `EquipmentOrder`, `InventoryOrder`, but no repository owning one of those is the right size. Which table does the number count through?

- Built in: `TotalStats`
- Same size as: Worship, DivinityStyle, SummonUnit -- a hint only
- Name resembles: DungeonItem, DungeonEnemy, DungeonTrait -- a hint only

```toml
[[family]]
prefix = "Dung"
repo = "?"
offset = 1
evidence = "?"
```

### `NjGem` -- 8 files, 0..7

Built where the game reads `OptionsListAccount`, `Ninja`, but no repository owning one of those is the right size. Which table does the number count through?

- Built in: `Ninja.GemstoneBonus`
- Same size as: Worship, DivinityStyle, SummonUnit -- a hint only
- Name resembles: NinjaItem, GemShop -- a hint only

```toml
[[family]]
prefix = "NjGem"
repo = "?"
offset = 0
evidence = "?"
```

### `StampB` -- 58 files, 1..58

Built where the game reads `DummyNumbersStatManager`, but no repository owning one of those is the right size. Which table does the number count through?

- Built in: `RunCodeOfType.StampNames`, `StampDetails`
- Name resembles: TrapBox, StampBonusIndex, StampDescription -- a hint only

```toml
[[family]]
prefix = "StampB"
repo = "?"
offset = 1
evidence = "?"
```

### `NPCtoken` -- 41 files, 1..41

Built where the game reads `Cards`, but no repository owning one of those is the right size. Which table does the number count through?

- Built in: `OnPlayStart3`
- Same size as: Bribe, Artifact -- a hint only

```toml
[[family]]
prefix = "NPCtoken"
repo = "?"
offset = 1
evidence = "?"
```

## Everything still open

**Reads its section** is a repository whose own section is read right where
the filename is built -- the game's own answer, and the only column that
settles anything on its own.

Columns: **Reads** is the table the game looks at in the same expression that
builds the filename, and **Where used** the function around it. Those two are
the game's own account of itself. **Same size** and **Similar name** are
hints and nothing more.

| Family | Files | Range | Reads its section | Reads | Where used | Same size | Similar name |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| `Sushi` | 63 | 0..62 | **Sushi** | `Sushi`, `Research` | `initialize3`, `SushiStuff.FuelGen` | TesseractUpgrade, Sushi | Sushi, SushiStationUpgrade |
| `HoleUIbuildUpg` | 107 | 0..106 | **HoleBuilding** | `HolesInfo` | — | EtcBonus, HoleBuilding | HoleBuilding, FountainUpgrade, MineheadUpgrade |
| `SushiUpg` | 45 | 0..44 | **SushiStationUpgrade** | `Research` | — | SushiStationUpgrade | Sushi, SushiStationUpgrade, SummonUpgrade |
| `RGres` | 80 | 0..79 | **RoyalResource** | `RoyalResources`, `ArmoryUpg` | — | Occurrence, ExoticMarket, RoyalResource | — |
| `ChestB` | 10 | 1..11 (gaps) | **Colosseum** | `OptionsListAccount`, `ColosseumInfo` | — | GamingBox, GodInfo, HarpNotes | — |
| `GemP` (as `Gem`) | 55 | 1..57 (gaps) | — | `CalcTalentDL1` | `TalentCalc`, `Labb.Dist` | GrimoireUpgrade | GemShop |
| `StampA` | 46 | 1..129 (gaps) | — | `DummyNumbersStatManager` | `RunCodeOfType.StampNames`, `StampDetails` | TalentTree | StampBonusIndex, StampDescription |
| `StatueG` | 33 | 1..33 | — | `StatueG`, `ItemDefinitionsGET` | `QuestComplete`, `initialize2` | CosmoUpgrade | Statue, PetStat |
| `StampC` | 29 | 1..121 (gaps) | — | `DummyNumbersStatManager`, `StampLevel` | `RunCodeOfType.StampNames`, `StampDetails` | Feather, TerritoryFight, NinjaUpgrade | StampDescription, StampBonusIndex |
| `Ribbon` | 28 | 0..27 | — | `Ribbon`, `Meals` | `initialize3`, `ActionBlock` | BubbaUpgrade | RiftBonus |
| `GemQ` (as `Gem`) | 19 | 1..19 | — | `CalcTalentDL1` | `TalentCalc`, `Labb.Dist` | FlurboShop, EquipmentSet | GemShop |
| `StatusSkull` | 17 | 0..16 | — | `PixelHelperActor`, `Holes` | `MonsterKill`, `dungeonKill` | IslandInfo | SkullShop, PetStat |
| `NjItem` | 15 | 0..14 | — | `Ninja` | `performETCaction`, `Ninja.GenerateItem` | CardSet, AtomCollider, Tunnel | Item, NinjaItem, ItemSet |
| `MaxCapBagF` (as `Max`) | 13 | 0..12 | — | `AFKtarget`, `MonsterDefinitionsGET` | `DamageDealed`, `RunCodeOfTypeXforThingY.OverkillStuffs` | CardSetBonus, PetUpgrade, RiftBonus | CarryCapacity |
| `MaxCapBagT` (as `Max`) | 13 | 0..12 | — | `AFKtarget`, `MonsterDefinitionsGET` | `DamageDealed`, `RunCodeOfTypeXforThingY.OverkillStuffs` | CardSetBonus, PetUpgrade, RiftBonus | CarryCapacity |
| `PetEgg` | 11 | 1..11 | — | `Breeding`, `ItemQuantity` | `SkullShopDesc`, `MonsterDrops` | Critter, TalentEnhancement, SaltLick | Pet, PetGene, PetUpgrade |
| `Dung` | 8 | 1..8 | — | `EquipmentOrder`, `InventoryOrder` | `TotalStats` | Worship, DivinityStyle, SummonUnit | DungeonItem, DungeonEnemy, DungeonTrait |
| `NjGem` | 8 | 0..7 | — | `OptionsListAccount`, `Ninja` | `Ninja.GemstoneBonus` | Worship, DivinityStyle, SummonUnit | NinjaItem, GemShop |
| `StampB` | 58 | 1..58 | — | `DummyNumbersStatManager` | `RunCodeOfType.StampNames`, `StampDetails` | — | TrapBox, StampBonusIndex, StampDescription |
| `NPCtoken` | 41 | 1..41 | — | `Cards` | `OnPlayStart3` | Bribe, Artifact | — |
| `NjTrP` | 23 | 0..22 | — | `Ninja`, `DummyList2` | `Ninja.PristineBon`, `Ninja.GenerateItem` | — | NinjaItem |
| `Line` | 15 | 1..15 | — | `DummyListDMGpixel`, `FamilyValuesMap` | `CreateDmgPixel` | CardSet, AtomCollider, Tunnel | — |
| `CogSma` (as `CogSm`) | 10 | 0..9 | — | `CogOrder`, `Number2Letter` | `ResearchStuff.SmallCogBonusTOTAL` | GamingBox, GodInfo, HarpNotes | — |
| `CogSmb` (as `CogSm`) | 10 | 0..9 | — | `CogOrder`, `Number2Letter` | `ResearchStuff.SmallCogBonusTOTAL` | GamingBox, GodInfo, HarpNotes | — |
| `ChatPopup` (as `Chat`) | 9 | 1..9 | — | `Chat`, `DummyList2` | `initialize1`, `FriendsListREALz` | DungeonTrait, Vendor, CarryCapacity | — |
| `FarmCrop` | 330 | 0..329 | — | `FarmCrop`, `FarmUpg` | `removeitems`, `FarmingStuffs.CropSCbonus` | — | — |
| `Plat` | 204 | 0..203 | — | `Tasks`, `Platforms` | `ItemToCraftCostTYPE`, `5sec` | — | — |
| `VaultUpg` | 90 | 0..89 | — | `Research` | — | StorageOrder, UpgradeVault | UpgradeVault, TesseractUpgrade, JadeUpgrade |
| `ResObj` | 80 | 0..79 | — | `Research` | — | Occurrence, ExoticMarket, RoyalResource | ResearchGridBonus |
| `TaskAchA` (as `TaskAch`) | 70 | 1..70 | — | `Number2Letter` | — | RiftMonster | TaskUnlocks, TaskShopDesc, RiftTask |
| `TaskAchB` (as `TaskAch`) | 70 | 1..70 | — | `Number2Letter` | — | RiftMonster | TaskUnlocks, TaskShopDesc, RiftTask |
| `TaskAchC` (as `TaskAch`) | 70 | 1..70 | — | `Number2Letter` | — | RiftMonster | TaskUnlocks, TaskShopDesc, RiftTask |
| `TaskAchD` (as `TaskAch`) | 70 | 1..70 | — | `Number2Letter` | — | RiftMonster | TaskUnlocks, TaskShopDesc, RiftTask |
| `PachiUpgBar` | 50 | 0..49 | — | `ArcadeShopInfo` | — | InfiniteTerritory, JadeUpgrade, LegendTalent | CompassUpgrade, FountainUpgrade, JadeUpgrade |
| `BGselectIcon` | 48 | 0..47 | — | `BGselected` | — | DungeonItem, TaskShopDesc | BellAction, GuildIcon, Talent |
| `Arti` | 41 | 0..40 | — | `Sailing` | — | Bribe, Artifact | Artifact |
| `SailT` | 35 | 0..34 | — | `SailChests`, `CurrentMap` | — | Titan | SaltLick |
| `TaskAchF` (as `TaskAch`) | 35 | 1..35 | — | `Number2Letter` | — | Titan | TaskUnlocks, TaskShopDesc, RiftTask |
| `aUpgradesG` | 35 | 0..34 | — | `DummyNumber5` | — | Titan | Upgrade, JadeUpgrade, DreamUpgrade |
| `aUpgradesO` | 35 | 0..34 | — | `DummyNumber5` | — | Titan | Upgrade, JadeUpgrade, DreamUpgrade |
| `aUpgradesP` | 35 | 0..34 | — | `DummyNumber5` | — | Titan | Upgrade, JadeUpgrade, DreamUpgrade |
| `aUpgradesY` | 35 | 0..34 | — | `DummyNumber5` | — | Titan | Upgrade, JadeUpgrade, DreamUpgrade |
| `TaskAchE` (as `TaskAch`) | 33 | 1..33 | — | `Number2Letter` | — | CosmoUpgrade | TaskUnlocks, SteamAchievement, TaskShopDesc |
| `MineUpg` | 30 | 0..29 | — | `Lv0` | — | FishingToolkit, MineheadUpgrade | MineheadUpgrade, GrimoireUpgrade, NinjaUpgrade |
| `PetTerritoryBar` | 26 | 0..25 | — | `HolesInfo`, `Holes` | — | GuildTask | InfiniteTerritory, TerritoryFight, PetStat |
| `Coins` | 25 | 1..25 | — | `DummyNumber4` | — | KeychainBonus, WeeklyTask, Prayer | EtcBonus |
| `PrayerSmol` | 25 | 0..24 | — | `PrayersActive` | — | KeychainBonus, WeeklyTask, Prayer | Prayer |
| `aSiga` | 24 | 0..23 | — | `CauldronP2W` | — | Skill, PostOfficeUpgrades, Sigil | StarSign |
| `BubbaDice` | 20 | 1..20 | — | `Bubba` | — | SkullShop, FishPool, PoppyUpgrade | Bubble, BubbaUpgrade |
| `FishTKweight` | 18 | 0..17 | — | `FishingToolkit`, `PersonalValuesMap` | — | BossDetail, GuildBonus, LabBonus | FishingToolkit, FishPool, BigFishBonus |
| `HoleJusticePpl` | 17 | 0..16 | — | `HolesInfo` | — | IslandInfo | HoleBuilding, BellBonus, FountainUpgrade |
| `GamingItem3_` | 16 | 0..15 | — | `GamingSprout` | — | ArenaBonus, RiftTask, MarketInfo | GamingPalette, GamingSuperbits, GamingBox |
| `CaveBoss` | 15 | 0..14 | — | `QuestComplete` | — | CardSet, AtomCollider, Tunnel | ArcadeBonus, WeeklyBoss, BossDetail |
| `FishTKline` | 15 | 0..14 | — | `FishingToolkit`, `PersonalValuesMap` | — | CardSet, AtomCollider, Tunnel | Shrine, FishPool, FishingToolkit |
| `NjHat` | 15 | 0..14 | — | `CustomMaps` | — | CardSet, AtomCollider, Tunnel | NinjaItem |
| `aVials` | 14 | 0..13 | — | `CauldronInfo` | — | DungeonEnhancement, Anvil, DreamUpgrade | Vial, Anvil |
| `aVialsOverlay` | 14 | 0..13 | — | `CauldronInfo` | — | DungeonEnhancement, Anvil, DreamUpgrade | Discovery, Vial |
| `Start` | 13 | 0..12 | — | `StartupImgInst` | — | CardSetBonus, PetUpgrade, RiftBonus | Statue, PetStat, StarSign |
| `NjR` | 12 | 0..11 | — | `Ninja` | — | LampWish, EmperorBonus | NinjaItem |
| `DivGod` | 11 | 0..10 | — | `Divinity`, `OptionsListAccount` | — | Critter, TalentEnhancement, SaltLick | GodInfo, DivinityStyle |
| `HoleWellFill` | 11 | 0..10 | — | `Holes` | — | Critter, TalentEnhancement, SaltLick | HoleBuilding, BellBonus, FountainUpgrade |
| `TaskRank` | 11 | 0..10 | — | `Tasks` | — | Critter, TalentEnhancement, SaltLick | TaskUnlocks, TaskDescription, RiftTask |
| `CaveRockd` (as `CaveRock`) | 10 | 0..9 | — | `Number2Letter` | — | GamingBox, GodInfo, HarpNotes | Card |
| `GamingPlanta` (as `GamingPlant`) | 10 | 0..9 | — | `Number2Letter`, `GamingSprout` | — | GamingBox, GodInfo, HarpNotes | GamingPalette, GamingUpgrade, GamingSuperbits |
| `GamingPlantb` (as `GamingPlant`) | 10 | 0..9 | — | `Number2Letter`, `GamingSprout` | — | GamingBox, GodInfo, HarpNotes | GamingPalette, GamingBox, GamingUpgrade |
| `GamingPlantc` (as `GamingPlant`) | 10 | 0..9 | — | `Number2Letter`, `GamingSprout` | — | GamingBox, GodInfo, HarpNotes | GamingPalette, GamingUpgrade, GamingSuperbits |
| `GamingPlantd` (as `GamingPlant`) | 10 | 0..9 | — | `Number2Letter`, `GamingSprout` | — | GamingBox, GodInfo, HarpNotes | GamingPalette, GamingUpgrade, GamingSuperbits |
| `GamingPlante` (as `GamingPlant`) | 10 | 0..9 | — | `Number2Letter`, `GamingSprout` | — | GamingBox, GodInfo, HarpNotes | GamingPalette, GamingUpgrade, GamingSuperbits |
| `GamingPlantf` (as `GamingPlant`) | 10 | 0..9 | — | `Number2Letter`, `GamingSprout` | — | GamingBox, GodInfo, HarpNotes | GamingPalette, GamingUpgrade, GamingSuperbits |
| `GamingPlantg` (as `GamingPlant`) | 10 | 0..9 | — | `Number2Letter`, `GamingSprout` | — | GamingBox, GodInfo, HarpNotes | GamingPalette, GamingUpgrade, GamingSuperbits |
| `GamingPlanth` (as `GamingPlant`) | 10 | 0..9 | — | `Number2Letter`, `GamingSprout` | — | GamingBox, GodInfo, HarpNotes | GamingPalette, GamingUpgrade, GamingSuperbits |
| `GamingPlanti` (as `GamingPlant`) | 10 | 0..9 | — | `Number2Letter`, `GamingSprout` | — | GamingBox, GodInfo, HarpNotes | GamingPalette, GamingUpgrade, GamingSuperbits |
| `GamingPlantj` (as `GamingPlant`) | 10 | 0..9 | — | `Number2Letter`, `GamingSprout` | — | GamingBox, GodInfo, HarpNotes | GamingPalette, GamingUpgrade, GamingSuperbits |
| `HoleFountainCoin` | 10 | 0..9 | — | `Holes` | — | GamingBox, GodInfo, HarpNotes | FountainUpgrade, HoleBuilding, BellBonus |
| `HoleJar` | 10 | 0..9 | — | `Jars` | — | GamingBox, GodInfo, HarpNotes | HoleBuilding, FountainUpgrade, BellBonus |
| `ResShape` | 10 | 0..9 | — | `Research` | — | GamingBox, GodInfo, HarpNotes | ObolShape, ResearchGridBonus |
| `Coral` | 9 | 0..8 | — | `Spelunk`, `PixelHelperActor` | — | DungeonTrait, Vendor, CarryCapacity | CoralReefUpgrade |
| `NjBorderS` | 9 | 1..9 | — | `Spelunk` | — | DungeonTrait, Vendor, CarryCapacity | StorageOrder, NinjaItem, TalentTree |
| `NjWep` | 9 | 0..8 | — | `CustomMaps` | — | DungeonTrait, Vendor, CarryCapacity | NinjaItem |
| `SumUpgBr` | 8 | 0..7 | — | `SummonUPG` | — | Worship, DivinityStyle, SummonUnit | SummonUpgrade, Upgrade, DreamUpgrade |
| `SumUpgBt` | 8 | 0..7 | — | `SummonUPG` | — | Worship, DivinityStyle, SummonUnit | SummonUpgrade, GamingSuperbits, DreamUpgrade |
| `UIbuttons` | 8 | 1..8 | — | `Number2Letter`, `PlayerAutoMoveTOGGLE` | — | Worship, DivinityStyle, SummonUnit | ButtonTask, GuildBonus |
| `UIbuttonsb` (as `UIbuttons`) | 8 | 1..8 | — | `Number2Letter`, `PlayerAutoMoveTOGGLE` | — | Worship, DivinityStyle, SummonUnit | ButtonTask |
| `UIbuttonsc` (as `UIbuttons`) | 8 | 1..8 | — | `Number2Letter`, `PlayerAutoMoveTOGGLE` | — | Worship, DivinityStyle, SummonUnit | ButtonTask |
| `UIbuttonsd` (as `UIbuttons`) | 8 | 1..8 | — | `Number2Letter`, `PlayerAutoMoveTOGGLE` | — | Worship, DivinityStyle, SummonUnit | ButtonTask |
| `EquipmentHats` | 141 | 1..141 | — | — | `performETCaction` | — | EquipmentSet, ItemEquipNote |
| `CompassUpg` | 120 | 0..119 | — | `CustomMaps` | — | — | CompassUpgrade, FountainUpgrade, MineheadUpgrade |
| `CookingM` | 74 | 0..73 | — | `OriginPixelActor` | — | Meal | — |
| `CookingMB` | 74 | 0..73 | — | `Cooking`, `DummyNumber4` | — | Meal | — |
| `ClassIcons` | 66 | 0..65 | — | `CharacterClass`, `Lv0` | — | — | GameClass, GuildIcon, Talent |
| `EventShopBuy` | 58 | 0..57 | — | `Number2Letter` | — | — | WeeklyShop, GemShop, Vendor |
| `RGresB` | 50 | 0..49 | — | `RoyalG` | — | InfiniteTerritory, JadeUpgrade, LegendTalent | — |
| `Dung2Map` | 43 | 0..42 | — | `Number2Letter` | — | — | DungeonItem, DungeonEnemy, DungeonTrait |
| `HoleJarC` | 40 | 0..39 | — | `Holes` | — | — | HoleBuilding, FountainUpgrade, BellBonus |
| `StatueZ` | 40 | 1..40 | — | `StatueG` | — | — | Statue, PetStat |
| `GeneFill` | 34 | 0..33 | — | `PetsStored` | — | — | PetGene |
| `GeneOver` | 34 | 0..33 | — | `PetsStored` | — | — | PetGene, Discovery |
| `GeneReady` | 34 | 0..33 | — | `PetsStored` | — | — | PetGene |
| `Grass` | 32 | 0..35 (gaps) | — | `CurrentMap` | — | Statue | — |
| `DungEqs` | 31 | 0..30 | — | `DungUpg` | — | — | DungeonPassive, DungeonItem, DungeonEnemy |
| `CookingSpice` | 30 | 0..29 | — | `Territory`, `Meals` | — | FishingToolkit, MineheadUpgrade | — |
| `PaRew` | 29 | 0..28 | — | `ArcadeRewardPossibilities`, `RANDOlist` | — | Feather, TerritoryFight, NinjaUpgrade | — |
| `LevelReq` | 20 | 5..24 | — | `MiscText`, `NPCdialogue` | — | SkullShop, FishPool, PoppyUpgrade | — |
| `SailProg` | 17 | 0..16 | — | `Boats` | — | IslandInfo | — |
| `CaveRocki` (as `CaveRock`) | 15 | 0..14 | — | `Number2Letter` | — | CardSet, AtomCollider, Tunnel | — |
| `Weight` | 15 | 1..15 | — | `FamilyValuesMap`, `FishingToolkitOwned` | — | CardSet, AtomCollider, Tunnel | — |
| `CaveRockh` (as `CaveRock`) | 14 | 0..13 | — | `Number2Letter` | — | DungeonEnhancement, Anvil, DreamUpgrade | — |
| `CaveRockg` (as `CaveRock`) | 13 | 0..12 | — | `Number2Letter` | — | CardSetBonus, PetUpgrade, RiftBonus | — |
| `CaveElix` | 12 | 0..11 | — | `Spelunk` | — | LampWish, EmperorBonus | — |
| `CaveRockf` (as `CaveRock`) | 12 | 0..11 | — | `Number2Letter` | — | LampWish, EmperorBonus | — |
| `CaveRocke` (as `CaveRock`) | 11 | 0..10 | — | `Number2Letter` | — | Critter, TalentEnhancement, SaltLick | — |
| `UIinventoryTabs` | 10 | 1..10 | — | `InventorySlotsOwned` | — | GamingBox, GodInfo, HarpNotes | — |
| `CaveRockc` (as `CaveRock`) | 9 | 0..8 | — | `Number2Letter` | — | DungeonTrait, Vendor, CarryCapacity | — |
| `CaveRockb` (as `CaveRock`) | 8 | 0..7 | — | `Number2Letter` | — | Worship, DivinityStyle, SummonUnit | — |
| `FarmLeaf` | 8 | 0..7 | — | `FarmPlot` | — | Worship, DivinityStyle, SummonUnit | — |
| `FarmStickerM` | 8 | 0..7 | — | `FarmPlot` | — | Worship, DivinityStyle, SummonUnit | — |
| `SumFam` | 8 | 0..7 | — | `Number2Letter` | — | Worship, DivinityStyle, SummonUnit | — |
| `UImap` | 8 | 1..8 | — | `CurrentMap` | — | Worship, DivinityStyle, SummonUnit | — |
| `UIquickref14_` | 8 | 0..7 | — | `OptionsListAccount` | — | Worship, DivinityStyle, SummonUnit | — |
| `CookingPlate` | 215 | 0..214 | — | `Meals`, `DummyNumber4` | — | — | — |
| `RAupg` | 84 | 0..83 | — | `Research` | — | — | — |
| `SumUpgIc` | 82 | 0..81 | — | — | — | SummonUpgrade | SummonUpgrade, DreamUpgrade, BubbaUpgrade |
| `CaveShopUpg` | 68 | 0..67 | — | — | — | Upgrade | GemShop, CompassUpgrade, WeeklyShop |
| `aSteam` | 64 | 0..317 (gaps) | — | — | — | Constellation | SteamAchieve, SteamAchievement |
| `ArcaneUpg` | 63 | 0..62 | — | — | — | TesseractUpgrade, Sushi | JadeUpgrade, ArmoryUpgrade, GrimoireUpgrade |
| `GrimoireUpg` | 56 | 0..55 | — | — | — | MainQuest | GrimoireUpgrade, ArmoryUpgrade, DreamUpgrade |
| `LegendTalentIcon` | 50 | 0..49 | — | — | — | InfiniteTerritory, JadeUpgrade, LegendTalent | LegendTalent, Talent, ActiveTalent |
| `aBubbles` | 46 | 0..311 (gaps) | — | — | — | TalentTree | Bubble, SubTable |
| `UISkillTabs` | 44 | 0..43 | — | — | — | ArcadeReward, SubTable | Skill |
| `Ccards` | 42 | 1..42 | — | — | — | GameClass | Card, CardSet, CardBonus |
| `MineTile` | 41 | 0..49 (gaps) | — | — | — | Bribe, Artifact | MineheadUpgrade |
| `VoteBon` | 35 | 0..34 | — | — | — | Titan | EmperorBonus |
| `EquipmentTransparent` | 33 | 1..208 (gaps) | — | — | — | CosmoUpgrade | EquipmentSet, ItemEquipNote |
| `MineH` | 32 | 0..31 | — | — | — | Statue | MineheadUpgrade |
| `Statue` | 32 | 1..32 | — | — | — | Statue | Statue, PetStat |
| `StatueO` | 32 | 1..32 | — | — | — | Statue | Statue, PetStat |
| `NjUpgI` | 29 | 0..28 | — | — | — | Feather, TerritoryFight, NinjaUpgrade | NinjaUpgrade, JadeUpgrade, Upgrade |
| `DungTraitA` | 28 | 0..27 | — | — | — | BubbaUpgrade | DungeonTrait, DungeonItem, DungeonPassive |
| `DungTraitB` | 28 | 0..27 | — | — | — | BubbaUpgrade | DungeonTrait, DungeonItem, DungeonPassive |
| `PetTerritory` | 28 | 0..27 | — | — | — | BubbaUpgrade | InfiniteTerritory, TerritoryFight, PetStat |
| `MeritBon` | 27 | 1..27 | — | — | — | Building | RiftBonus, EtcBonus, EmperorBonus |
| `PetFightFloor` | 27 | 0..26 | — | — | — | Building | TerritoryFight, PetUpgrade, PetGene |
| `ConsoleChip` | 26 | 0..25 | — | — | — | GuildTask | Chip |
| `NjTr` | 25 | 0..24 | — | — | — | KeychainBonus, WeeklyTask, Prayer | NinjaItem |
| `Prayer` | 25 | 0..24 | — | — | — | KeychainBonus, WeeklyTask, Prayer | Prayer, Upgrade |
| `Dung3Job` | 24 | 0..23 | — | — | — | Skill, PostOfficeUpgrades, Sigil | DungeonItem, DungeonEnemy, DungeonTrait |
| `UIboxUpg` | 24 | 0..23 | — | — | — | Skill, PostOfficeUpgrades, Sigil | BubbaUpgrade, SummonUpgrade, SushiStationUpgrade |
| `PetBullet` | 22 | 0..21 | — | — | — | WeeklyAction, Chip | PetUpgrade, PetGene, Pet |
| `HoleFountainUpg0_` | 20 | 0..19 | — | — | — | SkullShop, FishPool, PoppyUpgrade | FountainUpgrade, HoleBuilding, SushiStationUpgrade |
| `HoleFountainUpg1_` | 20 | 0..19 | — | — | — | SkullShop, FishPool, PoppyUpgrade | FountainUpgrade, HoleBuilding, SushiStationUpgrade |
| `HoleFountainUpg2_` | 20 | 0..19 | — | — | — | SkullShop, FishPool, PoppyUpgrade | FountainUpgrade, HoleBuilding, SushiStationUpgrade |
| `RankUpg` | 20 | 0..19 | — | — | — | SkullShop, FishPool, PoppyUpgrade | DreamUpgrade, FountainUpgrade, JadeUpgrade |
| `uiPatchTop` | 20 | 0..19 | — | — | — | SkullShop, FishPool, PoppyUpgrade | StarSign |
| `HolePOI` | 19 | 0..19 (gaps) | — | — | — | FlurboShop, EquipmentSet | HoleBuilding, FountainUpgrade, BellBonus |
| `CardBanner` | 18 | 1..18 | — | — | — | BossDetail, GuildBonus, LabBonus | CardBonus, CardSet, CardDropChance |
| `Gbonus` | 18 | 0..17 | — | — | — | BossDetail, GuildBonus, LabBonus | GuildBonus, EtcBonus, LabBonus |
| `LabBonus` | 18 | 0..17 | — | — | — | BossDetail, GuildBonus, LabBonus | LabBonus, CardBonus, BellBonus |
| `aShopItems` | 18 | 0..17 | — | — | — | BossDetail, GuildBonus, LabBonus | TaskShopDesc, ItemSet, Item |
| `CraftMat` | 17 | 1..17 | — | — | — | IslandInfo | Recipe |
| `EquipmentTools` (as `Equip`) | 16 | 1..16 | — | — | — | ArenaBonus, RiftTask, MarketInfo | EquipmentSet, ItemEquipNote |
| `Atom` | 15 | 0..14 | — | — | — | CardSet, AtomCollider, Tunnel | Tome, AtomCollider |
| `Cardsetbg` | 15 | 0..14 | — | — | — | CardSet, AtomCollider, Tunnel | CardSet, CardSetBonus, Card |
| `CaveDoor` | 15 | 0..14 | — | — | — | CardSet, AtomCollider, Tunnel | Vendor |
| `ChatBoxBOT` | 15 | 1..15 | — | — | — | CardSet, AtomCollider, Tunnel | TrapBox, GamingBox |
| `ChatBoxMID` | 15 | 1..15 | — | — | — | CardSet, AtomCollider, Tunnel | TrapBox, GamingBox |
| `ChatBoxTop` | 15 | 1..15 | — | — | — | CardSet, AtomCollider, Tunnel | TrapBox, GamingBox |
| `EquipmentBows` (as `Equip`) | 15 | 1..15 | — | — | — | CardSet, AtomCollider, Tunnel | EquipmentSet, ItemEquipNote |
| `EquipmentRingsChat` | 15 | 1..15 | — | — | — | CardSet, AtomCollider, Tunnel | EquipmentSet, ItemEquipNote |
| `FishTKlineIcon` | 15 | 0..14 | — | — | — | CardSet, AtomCollider, Tunnel | GuildIcon, FishingToolkit, BigFishBonus |
| `playerselect` | 15 | 0..14 | — | — | — | CardSet, AtomCollider, Tunnel | StorageOrder |
| `DropTblbg` | 14 | 0..13 | — | — | — | DungeonEnhancement, Anvil, DreamUpgrade | DropTable, DetDrops, CardDropChance |
| `ResPosty` | 14 | 0..13 | — | — | — | DungeonEnhancement, Anvil, DreamUpgrade | PostOffice, ResearchGridBonus, PostOfficeUpgrades |
| `TaskUpgArrow` | 14 | 1..14 | — | — | — | DungeonEnhancement, Anvil, DreamUpgrade | TaskUnlocks, CompassUpgrade, TaskDescription |
| `CardSet` | 13 | 0..26 (gaps) | — | — | — | CardSetBonus, PetUpgrade, RiftBonus | CardSet, CardSetBonus, Card |
| `UIAnvilItemTabs` | 13 | 1..13 | — | — | — | CardSetBonus, PetUpgrade, RiftBonus | Anvil, NinjaItem, ItemDetail |
| `UIAnvilScrollCircle` | 13 | 1..13 | — | — | — | CardSetBonus, PetUpgrade, RiftBonus | Anvil |
| `UIAnvilTitleCards` | 13 | 1..13 | — | — | — | CardSetBonus, PetUpgrade, RiftBonus | Anvil, CardSet, Card |
| `BubbaMF` | 12 | 0..11 | — | — | — | LampWish, EmperorBonus | Bubble, BubbaUpgrade |
| `HoleJarR` | 12 | 0..11 | — | — | — | LampWish, EmperorBonus | HoleBuilding, FountainUpgrade, BellBonus |
| `HoleLampUpg` | 12 | 0..11 | — | — | — | LampWish, EmperorBonus | DreamUpgrade, HoleBuilding, CompassUpgrade |
| `NjD` | 12 | 0..11 | — | — | — | LampWish, EmperorBonus | NinjaItem |
| `PetUpg` | 12 | 0..11 | — | — | — | LampWish, EmperorBonus | PetUpgrade, Pet, PetGene |
| `TaskTab` | 12 | 1..12 | — | — | — | LampWish, EmperorBonus | RiftTask, GuildTask, WeeklyTask |
| `TomeTop` | 12 | 0..11 | — | — | — | LampWish, EmperorBonus | Tome |
| `HoleWellSedi` | 11 | 0..10 | — | — | — | Critter, TalentEnhancement, SaltLick | HoleBuilding, BellBonus, FountainUpgrade |
| `PetUpgLv` | 11 | 1..11 | — | — | — | Critter, TalentEnhancement, SaltLick | PetUpgrade, Pet, PetGene |
| `TournyBracketSubTitle0_` | 11 | 0..10 | — | — | — | Critter, TalentEnhancement, SaltLick | SubTable |
| `TournyBracketSubTitle1_` | 11 | 0..10 | — | — | — | Critter, TalentEnhancement, SaltLick | SubTable |
| `TournyBracketSubTitle2_` | 11 | 0..10 | — | — | — | Critter, TalentEnhancement, SaltLick | SubTable |
| `TournyBracketSubTitle3_` | 11 | 0..10 | — | — | — | Critter, TalentEnhancement, SaltLick | SubTable |
| `TournyBracketSubTitle4_` | 11 | 0..10 | — | — | — | Critter, TalentEnhancement, SaltLick | SubTable |
| `UIclipHeader` | 11 | 0..101 (gaps) | — | — | — | Critter, TalentEnhancement, SaltLick | NpcHead |
| `CaveMainBG` | 10 | 0..9 | — | — | — | GamingBox, GodInfo, HarpNotes | MainQuest, ArenaBonus, MapScene |
| `CaveRockExit` | 10 | 0..9 | — | — | — | GamingBox, GodInfo, HarpNotes | Discovery |
| `CaveTile` | 10 | 0..9 | — | — | — | GamingBox, GodInfo, HarpNotes | Anvil |
| `HoleHarpNote` | 10 | 0..9 | — | — | — | GamingBox, GodInfo, HarpNotes | HarpNotes, ItemEquipNote, DeathNote |
| `PetBrd` | 10 | 0..9 | — | — | — | GamingBox, GodInfo, HarpNotes | Pet, PetUpgrade, PetGene |
| `PrizeCardWin` | 10 | 0..9 | — | — | — | GamingBox, GodInfo, HarpNotes | Card, CardBonus, CardSet |
| `ResSqH` | 10 | 0..9 | — | — | — | GamingBox, GodInfo, HarpNotes | ResearchGridBonus |
| `SushiButton` | 10 | 0..9 | — | — | — | GamingBox, GodInfo, HarpNotes | Sushi, SushiStationUpgrade, ButtonTask |
| `CoralPlant` | 9 | 0..8 | — | — | — | DungeonTrait, Vendor, CarryCapacity | CoralReefUpgrade |
| `DungStatTr` | 9 | 0..8 | — | — | — | DungeonTrait, Vendor, CarryCapacity | DungeonTrait, Statue, DungeonItem |
| `Gbutton` | 9 | 1..9 | — | — | — | DungeonTrait, Vendor, CarryCapacity | ButtonTask |
| `HoleUItab` | 9 | 0..8 | — | — | — | DungeonTrait, Vendor, CarryCapacity | HoleBuilding, FountainUpgrade, BellBonus |
| `TowerType` | 9 | 0..8 | — | — | — | DungeonTrait, Vendor, CarryCapacity | TowerTrait, Recipe, Worship |
| `FishTKrod` | 8 | 0..7 | — | — | — | Worship, DivinityStyle, SummonUnit | FishPool, FishingToolkit, BigFishBonus |
| `GamingItem` | 8 | 0..8 (gaps) | — | — | — | Worship, DivinityStyle, SummonUnit | GamingPalette, GamingSuperbits, GamingBox |
| `HoleFightAmp` | 8 | 0..7 | — | — | — | Worship, DivinityStyle, SummonUnit | HoleBuilding, TerritoryFight, FountainUpgrade |
| `HoleMineP` | 8 | 0..7 | — | — | — | Worship, DivinityStyle, SummonUnit | HoleBuilding, MineheadUpgrade, FountainUpgrade |
| `HolePOI10_` | 8 | 0..7 | — | — | — | Worship, DivinityStyle, SummonUnit | HoleBuilding, FountainUpgrade, BellBonus |
| `HoleUIvillager` | 8 | 0..7 | — | — | — | Worship, DivinityStyle, SummonUnit | HoleBuilding, BellBonus, FountainUpgrade |
| `RefTabs` | 8 | 1..8 | — | — | — | Worship, DivinityStyle, SummonUnit | RiftTask, RiftBonus |
| `ShopEZ` | 8 | 0..7 | — | — | — | Worship, DivinityStyle, SummonUnit | GemShop, TaskShopDesc, SkullShop |
| `SumCard` | 8 | 0..7 | — | — | — | Worship, DivinityStyle, SummonUnit | Card, CardSet, CardBonus |
| `SummC` | 8 | 1..8 | — | — | — | Worship, DivinityStyle, SummonUnit | SummonUnit, SummonUpgrade |
| `SummMob` | 8 | 0..7 | — | — | — | Worship, DivinityStyle, SummonUnit | SummonUnit, SummonUpgrade |
| `TournyReward` | 8 | 0..7 | — | — | — | Worship, DivinityStyle, SummonUnit | ArcadeReward |
| `UIbuttons_` | 8 | 1..8 | — | — | — | Worship, DivinityStyle, SummonUnit | ButtonTask |
| `UIclipSign` | 8 | 0..7 | — | — | — | Worship, DivinityStyle, SummonUnit | StarSign |
| `WorshipTop` | 8 | 0..7 | — | — | — | Worship, DivinityStyle, SummonUnit | Worship |
| `aBrewButton` | 8 | 0..7 | — | — | — | Worship, DivinityStyle, SummonUnit | ButtonTask |
| `Quest` | 120 | 1..120 | — | — | — | — | MainQuest, QuestName, Uses |
| `Mface` | 117 | 1..117 | — | — | — | — | MapScene |
| `Dung_Rank` | 91 | 0..90 | — | — | — | — | DungeonTrait, DungeonItem, DungeonEnemy |
| `PachiShopICON` | 75 | 0..74 | — | — | — | — | TaskShopDesc, GuildIcon, GemShop |
| `CardPlaying` | 52 | 0..51 | — | — | — | — | CardDropChance, Card, CardBonus |
| `Gflag` | 45 | 1..45 | — | — | — | SushiStationUpgrade | — |
| `NametagLeft_` | 43 | 0..42 | — | — | — | — | MapName, QuestName, Recipe |
| `NametagMiddle_` | 43 | 0..42 | — | — | — | — | MapName, QuestName, Recipe |
| `NametagRight_` | 43 | 0..42 | — | — | — | — | MapName, QuestName, Recipe |
| `CharFam` | 42 | 0..41 | — | — | — | GameClass | — |
| `EquipmentRings` (as `Equip`) | 38 | 1..38 | — | — | — | — | EquipmentSet, ItemEquipNote |
| `CookingSpiceB` | 30 | 0..29 | — | — | — | FishingToolkit, MineheadUpgrade | — |
| `UIChestTabs` | 27 | 1..27 | — | — | — | Building | — |
| `ConsoleJwl` | 24 | 0..23 | — | — | — | Skill, PostOfficeUpgrades, Sigil | — |
| `Popup` | 24 | 11..34 | — | — | — | Skill, PostOfficeUpgrades, Sigil | — |
| `menuserver` | 24 | 1..24 | — | — | — | Skill, PostOfficeUpgrades, Sigil | — |
| `menuservertab` | 24 | 1..24 | — | — | — | Skill, PostOfficeUpgrades, Sigil | — |
| `B2P` | 22 | 1..27 (gaps) | — | — | — | WeeklyAction, Chip | — |
| `PopupNum` | 22 | 1..23 (gaps) | — | — | — | WeeklyAction, Chip | — |
| `PopupNumRealz` | 21 | 10..30 | — | — | — | WeeklyShop | — |
| `B3P` | 19 | 1..19 | — | — | — | FlurboShop, EquipmentSet | — |
| `B1P` | 16 | 1..16 | — | — | — | ArenaBonus, RiftTask, MarketInfo | — |
| `EQtrans_` | 16 | 0..15 | — | — | — | ArenaBonus, RiftTask, MarketInfo | — |
| `TestObj` | 16 | 1..16 | — | — | — | ArenaBonus, RiftTask, MarketInfo | — |
| `FarmStFood` | 15 | 0..14 | — | — | — | CardSet, AtomCollider, Tunnel | — |
| `UIquickref` | 13 | 1..13 | — | — | — | CardSetBonus, PetUpgrade, RiftBonus | — |
| `Afkz` | 12 | 1..12 | — | — | — | LampWish, EmperorBonus | — |
| `CookingF` | 12 | 0..11 | — | — | — | LampWish, EmperorBonus | — |
| `RooMG` | 12 | 0..11 | — | — | — | LampWish, EmperorBonus | — |
| `CogSm_` | 10 | 0..9 | — | — | — | GamingBox, GodInfo, HarpNotes | — |
| `Feaz` | 10 | 0..9 | — | — | — | GamingBox, GodInfo, HarpNotes | — |
| `RefSlot` | 10 | 0..9 | — | — | — | GamingBox, GodInfo, HarpNotes | — |
| `aBuyBtn` | 10 | 0..9 | — | — | — | GamingBox, GodInfo, HarpNotes | — |
| `z_` | 10 | 0..9 | — | — | — | GamingBox, GodInfo, HarpNotes | — |
| `Gpopup` | 9 | 0..8 | — | — | — | DungeonTrait, Vendor, CarryCapacity | — |
| `RefRankOverlay` | 9 | 1..9 | — | — | — | DungeonTrait, Vendor, CarryCapacity | — |
| `RefSlotBG` | 9 | 1..9 | — | — | — | DungeonTrait, Vendor, CarryCapacity | — |
| `aBrewBoostSel` | 9 | 0..8 | — | — | — | DungeonTrait, Vendor, CarryCapacity | — |
| `FarmStickerB` | 8 | 0..7 | — | — | — | Worship, DivinityStyle, SummonUnit | — |
| `FarmStickerS` | 8 | 0..7 | — | — | — | Worship, DivinityStyle, SummonUnit | — |
| `TournyCDf` | 8 | 0..7 | — | — | — | Worship, DivinityStyle, SummonUnit | — |
| `aBrewBar` | 8 | 0..7 | — | — | — | Worship, DivinityStyle, SummonUnit | — |
| `aBrewBoostBar` | 8 | 0..7 | — | — | — | Worship, DivinityStyle, SummonUnit | — |
| `MfaceT` | 185 | 0..184 | — | — | — | — | — |
| `FarmPlant` | 43 | 0..42 | — | — | — | — | — |
| `aStirStick` | 43 | 0..310 (gaps) | — | — | — | — | — |
| `SLq` | 39 | 0..38 | — | — | — | — | — |
| `SLqB` | 39 | 0..38 | — | — | — | — | — |
