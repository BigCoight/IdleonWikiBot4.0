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

**23 families confirmed**, covering 1471 assets. **330 left**, covering 8768.

## This round

The 20 best-evidenced of the 330 -- a sitting's review. Confirm
what you can, then regenerate: each binding that lands gives the next
round better evidence than this one had.

Every family here is built by name somewhere in the bundle. One that
matches a repository on size alone is not here and should not be -- 127
families match something by size, and most of those mean nothing.

### `EquipmentNametag` -- 37 files, 1..41

Built where the game reads `InventoryOrder`, `ChestOrder`, but no repository owning one of those is the right size. Which table does the number count through?

- Built in: `Gallery.InitializeNametagBonuses`
- Same size as: GamingPalette -- a hint only
- Name resembles: Recipe -- a hint only

```toml
[[family]]
prefix = "EquipmentNametag"
repo = "?"
offset = 1
evidence = "?"
```

### `EquipmentStatues` -- 32 files, 1..32

Built where the game reads `InventoryOrder`, `CurrentMap`, but no repository owning one of those is the right size. Which table does the number count through?

- Built in: `RandomEvent.BossKilledNice`, `WeeklySHOP`
- Same size as: Statue -- a hint only
- Name resembles: Statue -- a hint only

```toml
[[family]]
prefix = "EquipmentStatues"
repo = "?"
offset = 1
evidence = "?"
```

### `EquipmentKeychain` -- 30 files, 0..29

Built where the game reads `ItemMap`, but no repository owning one of those is the right size. Which table does the number count through?

- Built in: `GiveItem`
- Same size as: FishingToolkit -- a hint only
- Name resembles: KeychainBonus -- a hint only

```toml
[[family]]
prefix = "EquipmentKeychain"
repo = "?"
offset = 0
evidence = "?"
```

### `StampC` -- 29 files, 1..121

Built where the game reads `DummyNumbersStatManager`, `StampLevel`, but no repository owning one of those is the right size. Which table does the number count through?

- Built in: `RunCodeOfType.StampNames`, `StampDetails`
- Same size as: Feather, TerritoryFight, NinjaUpgrade -- a hint only
- Name resembles: StampDescription -- a hint only

```toml
[[family]]
prefix = "StampC"
repo = "?"
offset = 1
evidence = "?"
```

### `CardsZ` -- 28 files, 0..27

Built where the game reads `Cards`, `ItemDefinitionsGET`, but no repository owning one of those is the right size. Which table does the number count through?

- Built in: `performETCaction`
- Same size as: BubbaUpgrade -- a hint only
- Name resembles: Card, CardDropChance -- a hint only

```toml
[[family]]
prefix = "CardsZ"
repo = "?"
offset = 0
evidence = "?"
```

### `CardsJ` -- 25 files, 1..99

Built where the game reads `Cards`, `ItemDefinitionsGET`, but no repository owning one of those is the right size. Which table does the number count through?

- Built in: `OnPlayStart3`, `initialize2`
- Same size as: KeychainBonus, WeeklyTask, Prayer -- a hint only
- Name resembles: Card, CardDropChance -- a hint only

```toml
[[family]]
prefix = "CardsJ"
repo = "?"
offset = 1
evidence = "?"
```

### `NjItem` -- 15 files, 0..14

Built where the game reads `Ninja`, but no repository owning one of those is the right size. Which table does the number count through?

- Built in: `performETCaction`, `Ninja.GenerateItem`
- Same size as: AtomCollider -- a hint only
- Name resembles: DungeonItem, ItemDetail, SpecificItem -- a hint only

```toml
[[family]]
prefix = "NjItem"
repo = "?"
offset = 0
evidence = "?"
```

### `Fish` -- 14 files, 1..14

Built where the game reads `MonsterDefinitionsGET`, `MonsterAlive`, but no repository owning one of those is the right size. Which table does the number count through?

- Built in: `CreateMonster`, `ResourceGather`
- Same size as: DungeonEnhancement, DreamUpgrade -- a hint only
- Name resembles: BigFishBonus, FishingToolkit, CardDropChance -- a hint only

```toml
[[family]]
prefix = "Fish"
repo = "?"
offset = 1
evidence = "?"
```

### `FishingRod` -- 13 files, 1..13

Built where the game reads `MonsterDefinitionsGET`, `AFKtarget`, but no repository owning one of those is the right size. Which table does the number count through?

- Built in: `AFKgains`, `AFKfoodsTimeRedux`
- Same size as: PetUpgrade -- a hint only
- Name resembles: FishingToolkit, BigFishBonus, CardDropChance -- a hint only

```toml
[[family]]
prefix = "FishingRod"
repo = "?"
offset = 1
evidence = "?"
```

### `WorshipSkull` -- 12 files, 1..12

Built where the game reads `Platforms`, `ItemToDisplayStats`, but no repository owning one of those is the right size. Which table does the number count through?

- Built in: `SkillStats`, `skillstats2`
- Same size as: LampWish -- a hint only
- Name resembles: SkullShop -- a hint only

```toml
[[family]]
prefix = "WorshipSkull"
repo = "?"
offset = 1
evidence = "?"
```

### `CritterCard` -- 11 files, 1..11

Built where the game reads `CurrentMap`, but no repository owning one of those is the right size. Which table does the number count through?

- Built in: `TrappingStuffs`
- Same size as: SaltLick -- a hint only
- Name resembles: Card, CardDropChance -- a hint only

```toml
[[family]]
prefix = "CritterCard"
repo = "?"
offset = 1
evidence = "?"
```

### `PetEgg` -- 11 files, 1..11

Built where the game reads `Breeding`, `ItemQuantity`, but no repository owning one of those is the right size. Which table does the number count through?

- Built in: `SkullShopDesc`, `MonsterDrops`
- Same size as: SaltLick -- a hint only
- Name resembles: PetGene, PetUpgrade -- a hint only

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
- Same size as: DivinityStyle, SummonUnit -- a hint only
- Name resembles: DungeonItem, DungeonEnhancement, CardDropChance -- a hint only

```toml
[[family]]
prefix = "Dung"
repo = "?"
offset = 1
evidence = "?"
```

### `SoulCard` -- 8 files, 1..8

Built where the game reads `CurrentMap`, `PrayerInfo`, but no repository owning one of those is the right size. Which table does the number count through?

- Built in: `CastAttack2`
- Same size as: DivinityStyle, SummonUnit -- a hint only
- Name resembles: Card, CardDropChance -- a hint only

```toml
[[family]]
prefix = "SoulCard"
repo = "?"
offset = 1
evidence = "?"
```

### `StampB` -- 58 files, 1..58

Built where the game reads `DummyNumbersStatManager`, but no repository owning one of those is the right size. Which table does the number count through?

- Built in: `RunCodeOfType.StampNames`, `StampDetails`
- Name resembles: TrapBox, StampDescription -- a hint only

```toml
[[family]]
prefix = "StampB"
repo = "?"
offset = 1
evidence = "?"
```

### `StampA` -- 46 files, 1..129

Built where the game reads `DummyNumbersStatManager`, but no repository owning one of those is the right size. Which table does the number count through?

- Built in: `RunCodeOfType.StampNames`, `StampDetails`
- Name resembles: StampDescription -- a hint only

```toml
[[family]]
prefix = "StampA"
repo = "?"
offset = 1
evidence = "?"
```

### `InvStorage` -- 43 files, 1..99

Built where the game reads `InvStorageUsed`, `ItemDefinitionsGET`, but no repository owning one of those is the right size. Which table does the number count through?

- Built in: `performETCaction`
- Name resembles: StorageOrder -- a hint only

```toml
[[family]]
prefix = "InvStorage"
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

### `StatueG` -- 33 files, 1..33

Built where the game reads `StatueG`, `ItemDefinitionsGET`, but no repository owning one of those is the right size. Which table does the number count through?

- Built in: `QuestComplete`, `initialize2`
- Name resembles: Statue -- a hint only

```toml
[[family]]
prefix = "StatueG"
repo = "?"
offset = 1
evidence = "?"
```

### `Ribbon` -- 28 files, 0..27

Built where the game reads `Ribbon`, `Meals`, but no repository owning one of those is the right size. Which table does the number count through?

- Built in: `initialize3`, `ActionBlock`
- Same size as: BubbaUpgrade -- a hint only

```toml
[[family]]
prefix = "Ribbon"
repo = "?"
offset = 0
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
| `EquipmentNametag` | 37 | 1..41 (gaps) | — | `InventoryOrder`, `ChestOrder` | `Gallery.InitializeNametagBonuses` | GamingPalette | Recipe |
| `EquipmentStatues` | 32 | 1..32 | — | `InventoryOrder`, `CurrentMap` | `RandomEvent.BossKilledNice`, `WeeklySHOP` | Statue | Statue |
| `EquipmentKeychain` | 30 | 0..29 | — | `ItemMap` | `GiveItem` | FishingToolkit | KeychainBonus |
| `StampC` | 29 | 1..121 (gaps) | — | `DummyNumbersStatManager`, `StampLevel` | `RunCodeOfType.StampNames`, `StampDetails` | Feather, TerritoryFight, NinjaUpgrade | StampDescription |
| `CardsZ` | 28 | 0..27 | — | `Cards`, `ItemDefinitionsGET` | `performETCaction` | BubbaUpgrade | Card, CardDropChance |
| `CardsJ` (as `Cards`) | 25 | 1..99 (gaps) | — | `Cards`, `ItemDefinitionsGET` | `OnPlayStart3`, `initialize2` | KeychainBonus, WeeklyTask, Prayer | Card, CardDropChance |
| `NjItem` | 15 | 0..14 | — | `Ninja` | `performETCaction`, `Ninja.GenerateItem` | AtomCollider | DungeonItem, ItemDetail, SpecificItem |
| `Fish` | 14 | 1..14 | — | `MonsterDefinitionsGET`, `MonsterAlive` | `CreateMonster`, `ResourceGather` | DungeonEnhancement, DreamUpgrade | BigFishBonus, FishingToolkit, CardDropChance |
| `FishingRod` (as `Fishing`) | 13 | 1..13 | — | `MonsterDefinitionsGET`, `AFKtarget` | `AFKgains`, `AFKfoodsTimeRedux` | PetUpgrade | FishingToolkit, BigFishBonus, CardDropChance |
| `WorshipSkull` (as `Worship`) | 12 | 1..12 | — | `Platforms`, `ItemToDisplayStats` | `SkillStats`, `skillstats2` | LampWish | SkullShop |
| `CritterCard` (as `Critter`) | 11 | 1..11 | — | `CurrentMap` | `TrappingStuffs` | SaltLick | Card, CardDropChance |
| `PetEgg` | 11 | 1..11 | — | `Breeding`, `ItemQuantity` | `SkullShopDesc`, `MonsterDrops` | SaltLick | PetGene, PetUpgrade |
| `Dung` | 8 | 1..8 | — | `EquipmentOrder`, `InventoryOrder` | `TotalStats` | DivinityStyle, SummonUnit | DungeonItem, DungeonEnhancement, CardDropChance |
| `SoulCard` (as `Soul`) | 8 | 1..8 | — | `CurrentMap`, `PrayerInfo` | `CastAttack2` | DivinityStyle, SummonUnit | Card, CardDropChance |
| `StampB` | 58 | 1..58 | — | `DummyNumbersStatManager` | `RunCodeOfType.StampNames`, `StampDetails` | — | TrapBox, StampDescription |
| `StampA` | 46 | 1..129 (gaps) | — | `DummyNumbersStatManager` | `RunCodeOfType.StampNames`, `StampDetails` | — | StampDescription |
| `InvStorage` | 43 | 1..99 (gaps) | — | `InvStorageUsed`, `ItemDefinitionsGET` | `performETCaction` | — | StorageOrder |
| `NPCtoken` | 41 | 1..41 | — | `Cards` | `OnPlayStart3` | Bribe, Artifact | — |
| `StatueG` | 33 | 1..33 | — | `StatueG`, `ItemDefinitionsGET` | `QuestComplete`, `initialize2` | — | Statue |
| `Ribbon` | 28 | 0..27 | — | `Ribbon`, `Meals` | `initialize3`, `ActionBlock` | BubbaUpgrade | — |
| `Trophy` | 25 | 1..25 | — | `Spelunk`, `ItemDefinitionsGET` | `Gallery.InitializeTrophyBonuses` | KeychainBonus, WeeklyTask, Prayer | — |
| `CardsX` | 23 | 0..22 | — | `PixelHelperActor` | `dungeonKill` | — | Card, CardDropChance |
| `GemQ` (as `Gem`) | 19 | 1..19 | — | `CalcTalentDL1` | `TalentCalc`, `Labb.Dist` | FlurboShop | — |
| `StatusSkull` | 17 | 0..16 | — | `PixelHelperActor`, `Holes` | `MonsterKill`, `dungeonKill` | — | SkullShop |
| `Bug` | 15 | 1..15 | — | `MonsterDefinitionsGET`, `MapMonstersList` | `PlayerReach`, `NonDMGLinemonsterTypes` | AtomCollider | — |
| `FoodG` | 15 | 1..15 | — | `OptionsListAccount`, `ItemQuantity` | `QuestComplete`, `1second` | AtomCollider | — |
| `Line` | 15 | 1..15 | — | `DummyListDMGpixel`, `FishingToolkitOwned` | `CreateDmgPixel` | AtomCollider | — |
| `CatchingNet` (as `Catching`) | 13 | 1..13 | — | `MonsterDefinitionsGET`, `AFKtarget` | `AFKgains`, `CastAttack2` | PetUpgrade | — |
| `MaxCapBagB` (as `Max`) | 13 | 0..12 | — | `AFKtarget`, `MonsterDefinitionsGET` | `DamageDealed`, `RunCodeOfTypeXforThingY.OverkillStuffs` | PetUpgrade | — |
| `MaxCapBagF` (as `Max`) | 13 | 0..12 | — | `AFKtarget`, `MonsterDefinitionsGET` | `DamageDealed`, `RunCodeOfTypeXforThingY.OverkillStuffs` | PetUpgrade | — |
| `MaxCapBagFi` (as `Max`) | 13 | 0..12 | — | `AFKtarget`, `MonsterDefinitionsGET` | `DamageDealed`, `RunCodeOfTypeXforThingY.OverkillStuffs` | PetUpgrade | — |
| `MaxCapBagM` (as `Max`) | 13 | 1..13 | — | `AFKtarget`, `MonsterDefinitionsGET` | `DamageDealed`, `RunCodeOfTypeXforThingY.OverkillStuffs` | PetUpgrade | — |
| `MaxCapBagT` (as `Max`) | 13 | 0..12 | — | `AFKtarget`, `MonsterDefinitionsGET` | `DamageDealed`, `RunCodeOfTypeXforThingY.OverkillStuffs` | PetUpgrade | — |
| `MaxCapBagS` (as `Max`) | 12 | 0..11 | — | `AFKtarget`, `MonsterDefinitionsGET` | `DamageDealed`, `RunCodeOfTypeXforThingY.OverkillStuffs` | LampWish | — |
| `MaxCapBagTr` (as `Max`) | 12 | 0..11 | — | `AFKtarget`, `MonsterDefinitionsGET` | `DamageDealed`, `RunCodeOfTypeXforThingY.OverkillStuffs` | LampWish | — |
| `Critter` | 11 | 1..11 | — | `CurrentMap` | `TrappingStuffs` | SaltLick | — |
| `CogSma` (as `CogSm`) | 10 | 0..9 | — | `CogOrder`, `Number2Letter` | `ResearchStuff.SmallCogBonusTOTAL` | GamingBox, ZenithMarket | — |
| `CogSmb` (as `CogSm`) | 10 | 0..9 | — | `CogOrder`, `Number2Letter` | `ResearchStuff.SmallCogBonusTOTAL` | GamingBox, ZenithMarket | — |
| `MaxCapBag` (as `Max`) | 10 | 1..10 | — | `AFKtarget`, `MonsterDefinitionsGET` | `DamageDealed`, `RunCodeOfTypeXforThingY.OverkillStuffs` | GamingBox, ZenithMarket | — |
| `Timecandy` | 10 | 1..10 | — | `DummyNumbersStatManager`, `SteamAchieves` | `GenerateMonsterDrops` | GamingBox, ZenithMarket | — |
| `ChatPopup` (as `Chat`) | 9 | 1..9 | — | `Chat`, `DummyList2` | `initialize1`, `FriendsListREALz` | RefineryCost, Shrine, OrionUpgrade | — |
| `NjGem` | 8 | 0..7 | — | `OptionsListAccount`, `Ninja` | `Ninja.GemstoneBonus` | DivinityStyle, SummonUnit | — |
| `RGshard` | 8 | 0..7 | — | `StatueInfo`, `CurrentMap` | `MonsterKill`, `RoyalG.Statue_CanAfford` | DivinityStyle, SummonUnit | — |
| `Soul` | 8 | 1..8 | — | `CurrentMap`, `PrayerInfo` | `CastAttack2` | DivinityStyle, SummonUnit | — |
| `Tree` | 8 | 7..14 | — | `MonsterDefinitionsGET`, `MonsterAlive` | `PlayerReach`, `CreateMonster` | DivinityStyle, SummonUnit | — |
| `FarmCrop` | 330 | 0..329 | — | `FarmCrop`, `FarmUpg` | `removeitems`, `FarmingStuffs.CropSCbonus` | — | — |
| `Plat` | 203 | 0..202 | — | `Tasks`, `Platforms` | `ItemToCraftCostTYPE`, `5sec` | — | — |
| `VaultUpg` | 90 | 0..89 | — | `Research` | — | StorageOrder | JadeUpgrade, DreamUpgrade, NinjaUpgrade |
| `TaskAchA` (as `TaskAch`) | 70 | 1..70 | — | `Number2Letter` | — | ArcadeBonus | WeeklyTask |
| `TaskAchB` (as `TaskAch`) | 70 | 1..70 | — | `Number2Letter` | — | ArcadeBonus | WeeklyTask |
| `TaskAchC` (as `TaskAch`) | 70 | 1..70 | — | `Number2Letter` | — | ArcadeBonus | WeeklyTask |
| `TaskAchD` (as `TaskAch`) | 70 | 1..70 | — | `Number2Letter` | — | ArcadeBonus | WeeklyTask |
| `Sushi` | 63 | 0..62 | — | `Sushi`, `Research` | `initialize3`, `SushiStuff.FuelGen` | — | — |
| `GemP` (as `Gem`) | 55 | 1..57 (gaps) | — | `CalcTalentDL1` | `TalentCalc`, `Labb.Dist` | — | — |
| `PachiUpgBar` | 50 | 0..49 | — | `ArcadeShopInfo` | — | InfiniteTerritory, JadeUpgrade, LegendTalent | JadeUpgrade, Upgrade, DreamUpgrade |
| `BGselectIcon` | 48 | 0..47 | — | `BGselected` | — | DungeonItem | GuildIcon, Talent |
| `Arti` | 41 | 0..40 | — | `Sailing` | — | Bribe, Artifact | Artifact |
| `SailT` | 35 | 0..34 | — | `SailChests`, `CurrentMap` | — | Titan | SaltLick |
| `TaskAchF` (as `TaskAch`) | 35 | 1..35 | — | `Number2Letter` | — | Titan | WeeklyTask |
| `aUpgradesG` | 35 | 0..34 | — | `DummyNumber5` | — | Titan | Upgrade, JadeUpgrade, DreamUpgrade |
| `aUpgradesO` | 35 | 0..34 | — | `DummyNumber5` | — | Titan | Upgrade, JadeUpgrade, DreamUpgrade |
| `aUpgradesP` | 35 | 0..34 | — | `DummyNumber5` | — | Titan | Upgrade, JadeUpgrade, DreamUpgrade |
| `aUpgradesY` | 35 | 0..34 | — | `DummyNumber5` | — | Titan | Upgrade, JadeUpgrade, DreamUpgrade |
| `MineUpg` | 30 | 0..29 | — | `Lv0` | — | FishingToolkit | NinjaUpgrade, SummonUpgrade, GamingSuperbits |
| `PrayerSmol` | 25 | 0..24 | — | `PrayersActive` | — | KeychainBonus, WeeklyTask, Prayer | Prayer |
| `NjTrP` | 23 | 0..22 | — | `Ninja`, `DummyList2` | `Ninja.PristineBon`, `Ninja.GenerateItem` | — | — |
| `BubbaDice` | 20 | 1..20 | — | `Bubba` | — | SkullShop, PoppyUpgrade | BubbaUpgrade |
| `FishTKweight` | 18 | 0..17 | — | `PersonalValuesMap`, `FishingToolkit` | — | GuildBonus | FishingToolkit, BigFishBonus, CardDropChance |
| `GamingItem3_` | 16 | 0..15 | — | `GamingSprout` | — | MarketInfo | GamingPalette, GamingSuperbits, GamingBox |
| `CaveBoss` | 15 | 0..14 | — | `QuestComplete` | — | AtomCollider | ArcadeBonus |
| `FishTKline` | 15 | 0..14 | — | `PersonalValuesMap`, `FishingToolkit` | — | AtomCollider | Shrine, FishingToolkit, BigFishBonus |
| `Start` | 13 | 0..12 | — | `StartupImgInst` | — | PetUpgrade | Statue |
| `DivGod` | 11 | 0..10 | — | `Divinity`, `OptionsListAccount` | — | SaltLick | DivinityStyle |
| `TaskRank` | 11 | 0..10 | — | `Tasks` | — | SaltLick | WeeklyTask |
| `CaveRockd` (as `CaveRock`) | 10 | 0..9 | — | `Number2Letter` | — | GamingBox, ZenithMarket | Card |
| `GamingPlanta` (as `GamingPlant`) | 10 | 0..9 | — | `Number2Letter`, `GamingSprout` | — | GamingBox, ZenithMarket | GamingPalette, GamingUpgrade, GamingSuperbits |
| `GamingPlantb` (as `GamingPlant`) | 10 | 0..9 | — | `Number2Letter`, `GamingSprout` | — | GamingBox, ZenithMarket | GamingPalette, GamingBox, GamingUpgrade |
| `GamingPlantc` (as `GamingPlant`) | 10 | 0..9 | — | `Number2Letter`, `GamingSprout` | — | GamingBox, ZenithMarket | GamingPalette, GamingUpgrade, GamingSuperbits |
| `GamingPlantd` (as `GamingPlant`) | 10 | 0..9 | — | `Number2Letter`, `GamingSprout` | — | GamingBox, ZenithMarket | GamingPalette, GamingUpgrade, GamingSuperbits |
| `GamingPlante` (as `GamingPlant`) | 10 | 0..9 | — | `Number2Letter`, `GamingSprout` | — | GamingBox, ZenithMarket | GamingPalette, GamingUpgrade, GamingSuperbits |
| `GamingPlantf` (as `GamingPlant`) | 10 | 0..9 | — | `Number2Letter`, `GamingSprout` | — | GamingBox, ZenithMarket | GamingPalette, GamingUpgrade, GamingSuperbits |
| `GamingPlantg` (as `GamingPlant`) | 10 | 0..9 | — | `Number2Letter`, `GamingSprout` | — | GamingBox, ZenithMarket | GamingPalette, GamingUpgrade, GamingSuperbits |
| `GamingPlanth` (as `GamingPlant`) | 10 | 0..9 | — | `Number2Letter`, `GamingSprout` | — | GamingBox, ZenithMarket | GamingPalette, GamingUpgrade, GamingSuperbits |
| `GamingPlanti` (as `GamingPlant`) | 10 | 0..9 | — | `Number2Letter`, `GamingSprout` | — | GamingBox, ZenithMarket | GamingPalette, GamingUpgrade, GamingSuperbits |
| `GamingPlantj` (as `GamingPlant`) | 10 | 0..9 | — | `Number2Letter`, `GamingSprout` | — | GamingBox, ZenithMarket | GamingPalette, GamingUpgrade, GamingSuperbits |
| `ResShape` | 10 | 0..9 | — | `Research` | — | GamingBox, ZenithMarket | ResearchGridBonus |
| `Coral` | 9 | 0..8 | — | `Spelunk`, `PixelHelperActor` | — | RefineryCost, Shrine, OrionUpgrade | CoralReefUpgrade |
| `NjBorderS` | 9 | 1..9 | — | `Spelunk` | — | RefineryCost, Shrine, OrionUpgrade | StorageOrder |
| `DungeonA` | 8 | 1..8 | — | `PixelHelperActor`, `CurrentMap` | — | DivinityStyle, SummonUnit | DungeonItem, DungeonEnhancement, KeychainBonus |
| `SumUpgBr` | 8 | 0..7 | — | `SummonUPG` | — | DivinityStyle, SummonUnit | SummonUpgrade, Upgrade, DreamUpgrade |
| `SumUpgBt` | 8 | 0..7 | — | `SummonUPG` | — | DivinityStyle, SummonUnit | SummonUpgrade, GamingSuperbits, DreamUpgrade |
| `UIbuttons` | 8 | 1..8 | — | `Number2Letter`, `PlayerAutoMoveTOGGLE` | — | DivinityStyle, SummonUnit | GuildBonus |
| `CompassUpg` | 120 | 0..119 | — | `CustomMaps` | — | — | JadeUpgrade, DreamUpgrade, NinjaUpgrade |
| `HoleUIbuildUpg` | 107 | 0..106 | — | `HolesInfo` | — | — | BubbaUpgrade, JadeUpgrade, DreamUpgrade |
| `ResObj` | 80 | 0..79 | — | `Research` | — | — | ResearchGridBonus |
| `CookingM` | 74 | 0..73 | — | `OriginPixelActor` | — | Meal | — |
| `CookingMB` | 74 | 0..73 | — | `Cooking`, `DummyNumber4` | — | Meal | — |
| `ClassIcons` | 66 | 0..65 | — | `CharacterClass`, `Lv0` | — | — | GuildIcon, Talent |
| `EventShopBuy` | 54 | 0..53 | — | `Number2Letter` | — | — | SkullShop, FlurboShop, ArcadeBonus |
| `CardsF` | 51 | 1..51 | — | `CurrentMap` | — | — | Card, CardDropChance |
| `RGresB` | 50 | 0..49 | — | `RoyalG` | — | InfiniteTerritory, JadeUpgrade, LegendTalent | — |
| `SushiUpg` | 45 | 0..44 | — | `Research` | — | — | SummonUpgrade, NinjaUpgrade, BubbaUpgrade |
| `Dung2Map` | 43 | 0..42 | — | `Number2Letter` | — | — | DungeonItem, DungeonEnhancement, FlurboShop |
| `EquipmentNametagReplica` | 42 | 0..41 | — | `InventoryOrder`, `Spelunk` | — | — | Recipe |
| `StatueZ` | 40 | 1..40 | — | `StatueG` | — | — | Statue |
| `GeneFill` | 34 | 0..33 | — | `PetsStored` | — | — | PetGene |
| `GeneOver` | 34 | 0..33 | — | `PetsStored` | — | — | PetGene |
| `GeneReady` | 34 | 0..33 | — | `PetsStored` | — | — | PetGene |
| `TaskAchE` (as `TaskAch`) | 33 | 1..33 | — | `Number2Letter` | — | — | WeeklyTask |
| `DungEqs` | 31 | 0..30 | — | `DungUpg` | — | — | DungeonItem, DungeonEnhancement, CardDropChance |
| `CookingSpice` | 30 | 0..29 | — | `Territory`, `Meals` | — | FishingToolkit | — |
| `PaRew` | 29 | 0..28 | — | `ArcadeRewardPossibilities`, `RANDOlist` | — | Feather, TerritoryFight, NinjaUpgrade | — |
| `PetTerritoryBar` | 26 | 0..25 | — | `HolesInfo`, `Holes` | — | — | InfiniteTerritory, TerritoryFight, PetGene |
| `Coins` | 25 | 1..25 | — | `DummyNumber4` | — | KeychainBonus, WeeklyTask, Prayer | — |
| `Grass` | 24 | 0..25 (gaps) | — | `CurrentMap` | — | PostOfficeUpgrades, Sigil | — |
| `aSiga` | 24 | 0..23 | — | `CauldronP2W` | — | PostOfficeUpgrades, Sigil | — |
| `CardsD` | 21 | 1..21 | — | `CurrentMap` | — | — | Card, CardDropChance |
| `LevelReq` | 20 | 5..24 | — | `MiscText`, `NPCdialogue` | — | SkullShop, PoppyUpgrade | — |
| `FoodHealth` | 19 | 1..19 | — | `OtherPlayers` | — | FlurboShop | — |
| `CaveRocki` (as `CaveRock`) | 15 | 0..14 | — | `Number2Letter` | — | AtomCollider | — |
| `NjHat` | 15 | 0..14 | — | `CustomMaps` | — | AtomCollider | — |
| `Weight` | 15 | 1..15 | — | `FishingToolkitOwned`, `FamilyValuesMap` | — | AtomCollider | — |
| `CaveRockh` (as `CaveRock`) | 14 | 0..13 | — | `Number2Letter` | — | DungeonEnhancement, DreamUpgrade | — |
| `aVials` | 14 | 0..13 | — | `CauldronInfo` | — | DungeonEnhancement, DreamUpgrade | — |
| `aVialsOverlay` | 14 | 0..13 | — | `CauldronInfo` | — | DungeonEnhancement, DreamUpgrade | — |
| `CaveRockg` (as `CaveRock`) | 13 | 0..12 | — | `Number2Letter` | — | PetUpgrade | — |
| `CaveElix` | 12 | 0..11 | — | `Spelunk` | — | LampWish | — |
| `CaveRockf` (as `CaveRock`) | 12 | 0..11 | — | `Number2Letter` | — | LampWish | — |
| `HoleGshape` | 12 | 0..11 | — | `OptionsListAccount` | — | LampWish | — |
| `NjR` | 12 | 0..11 | — | `Ninja` | — | LampWish | — |
| `CaveRocke` (as `CaveRock`) | 11 | 0..10 | — | `Number2Letter` | — | SaltLick | — |
| `HoleWellFill` | 11 | 0..10 | — | `Holes` | — | SaltLick | — |
| `ChestB` | 10 | 1..11 (gaps) | — | `OptionsListAccount`, `ColosseumInfo` | — | GamingBox, ZenithMarket | — |
| `HoleFountainCoin` | 10 | 0..9 | — | `Holes` | — | GamingBox, ZenithMarket | — |
| `HoleJar` | 10 | 0..9 | — | `Jars` | — | GamingBox, ZenithMarket | — |
| `UIinventoryTabs` | 10 | 1..10 | — | `InventorySlotsOwned` | — | GamingBox, ZenithMarket | — |
| `CaveRockc` (as `CaveRock`) | 9 | 0..8 | — | `Number2Letter` | — | RefineryCost, Shrine, OrionUpgrade | — |
| `EquipmentRingsTempest` | 9 | 0..8 | — | `CustomMaps` | — | RefineryCost, Shrine, OrionUpgrade | — |
| `NjWep` | 9 | 0..8 | — | `CustomMaps` | — | RefineryCost, Shrine, OrionUpgrade | — |
| `CaveRockb` (as `CaveRock`) | 8 | 0..7 | — | `Number2Letter` | — | DivinityStyle, SummonUnit | — |
| `FarmLeaf` | 8 | 0..7 | — | `FarmPlot` | — | DivinityStyle, SummonUnit | — |
| `FarmStickerM` | 8 | 0..7 | — | `FarmPlot` | — | DivinityStyle, SummonUnit | — |
| `SumFam` | 8 | 0..7 | — | `Number2Letter` | — | DivinityStyle, SummonUnit | — |
| `UIbuttonsb` (as `UIbuttons`) | 8 | 1..8 | — | `Number2Letter`, `PlayerAutoMoveTOGGLE` | — | DivinityStyle, SummonUnit | — |
| `UIbuttonsc` (as `UIbuttons`) | 8 | 1..8 | — | `Number2Letter`, `PlayerAutoMoveTOGGLE` | — | DivinityStyle, SummonUnit | — |
| `UIbuttonsd` (as `UIbuttons`) | 8 | 1..8 | — | `Number2Letter`, `PlayerAutoMoveTOGGLE` | — | DivinityStyle, SummonUnit | — |
| `UImap` | 8 | 1..8 | — | `CurrentMap` | — | DivinityStyle, SummonUnit | — |
| `UIquickref14_` | 8 | 0..7 | — | `OptionsListAccount` | — | DivinityStyle, SummonUnit | — |
| `CookingPlate` | 215 | 0..214 | — | `Meals`, `DummyNumber4` | — | — | — |
| `EquipmentHats` | 140 | 1..140 | — | — | `performETCaction` | — | — |
| `RAupg` | 84 | 0..83 | — | `Research` | — | — | — |
| `SumUpgIc` | 82 | 0..81 | — | — | — | SummonUpgrade | SummonUpgrade, DreamUpgrade, BubbaUpgrade |
| `RGres` | 80 | 0..79 | — | `RoyalResources`, `ArmoryUpg` | — | — | — |
| `LegendTalentIcon` | 50 | 0..49 | — | — | — | InfiniteTerritory, JadeUpgrade, LegendTalent | LegendTalent, Talent, GuildIcon |
| `HoleJarC` | 40 | 0..39 | — | `Holes` | — | — | — |
| `Statue` | 32 | 1..32 | — | — | — | Statue | Statue |
| `StatueO` | 32 | 1..32 | — | — | — | Statue | Statue |
| `InvBag` | 31 | 1..115 (gaps) | — | `Cards`, `ItemDefinitionsGET` | — | — | — |
| `NjUpgI` | 29 | 0..28 | — | — | — | Feather, TerritoryFight, NinjaUpgrade | NinjaUpgrade, JadeUpgrade, Upgrade |
| `DungTraitA` | 28 | 0..27 | — | — | — | BubbaUpgrade | DungeonItem, DungeonEnhancement, FlurboShop |
| `DungTraitB` | 28 | 0..27 | — | — | — | BubbaUpgrade | DungeonItem, DungeonEnhancement, FlurboShop |
| `PetTerritory` | 28 | 0..27 | — | — | — | BubbaUpgrade | InfiniteTerritory, TerritoryFight, PetGene |
| `PetFightFloor` | 27 | 0..26 | — | — | — | Building | TerritoryFight, PetUpgrade, PetGene |
| `TrophyReplica` | 26 | 0..25 | — | `InventoryOrder`, `EquipmentOrder` | — | — | — |
| `CardsY` | 25 | 0..24 | — | — | — | KeychainBonus, WeeklyTask, Prayer | Card, CardDropChance |
| `Prayer` | 25 | 0..24 | — | — | — | KeychainBonus, WeeklyTask, Prayer | Prayer, Upgrade |
| `Dung3Job` | 24 | 0..23 | — | — | — | PostOfficeUpgrades, Sigil | DungeonItem, DungeonEnhancement, FlurboShop |
| `UIboxUpg` | 24 | 0..23 | — | — | — | PostOfficeUpgrades, Sigil | BubbaUpgrade, SummonUpgrade, NinjaUpgrade |
| `PetBullet` | 22 | 0..21 | — | — | — | WeeklyAction, Chip | PetUpgrade, PetGene |
| `HoleFountainUpg0_` | 20 | 0..19 | — | — | — | SkullShop, PoppyUpgrade | NinjaUpgrade, DreamUpgrade, BubbaUpgrade |
| `HoleFountainUpg1_` | 20 | 0..19 | — | — | — | SkullShop, PoppyUpgrade | NinjaUpgrade, DreamUpgrade, BubbaUpgrade |
| `HoleFountainUpg2_` | 20 | 0..19 | — | — | — | SkullShop, PoppyUpgrade | NinjaUpgrade, DreamUpgrade, BubbaUpgrade |
| `RankUpg` | 20 | 0..19 | — | — | — | SkullShop, PoppyUpgrade | DreamUpgrade, JadeUpgrade, Upgrade |
| `CardBanner` | 18 | 1..18 | — | — | — | GuildBonus | CardDropChance, Card |
| `Gbonus` | 18 | 0..17 | — | — | — | GuildBonus | GuildBonus, BigFishBonus, ArcadeBonus |
| `LabBonus` | 18 | 0..17 | — | — | — | GuildBonus | GuildBonus, ArcadeBonus, CaptainBonus |
| `aShopItems` | 18 | 0..17 | — | — | — | GuildBonus | SpecificItem, DungeonItem, SkullShop |
| `HoleJusticePpl` | 17 | 0..16 | — | `HolesInfo` | — | — | — |
| `SailProg` | 17 | 0..16 | — | `Boats` | — | — | — |
| `CardsC` | 16 | 1..16 | — | — | — | MarketInfo | Card, CardDropChance |
| `CardsE` | 16 | 0..15 | — | — | — | MarketInfo | Card, CardDropChance |
| `Atom` | 15 | 0..14 | — | — | — | AtomCollider | AtomCollider |
| `CardsI` | 15 | 1..15 | — | — | — | AtomCollider | Card, CardDropChance |
| `Cardsetbg` | 15 | 0..14 | — | — | — | AtomCollider | Card, CardDropChance |
| `ChatBoxBOT` | 15 | 1..15 | — | — | — | AtomCollider | TrapBox, GamingBox |
| `ChatBoxMID` | 15 | 1..15 | — | — | — | AtomCollider | TrapBox, GamingBox |
| `ChatBoxTop` | 15 | 1..15 | — | — | — | AtomCollider | TrapBox, GamingBox |
| `FishTKlineIcon` | 15 | 0..14 | — | — | — | AtomCollider | GuildIcon, FishingToolkit, BigFishBonus |
| `playerselect` | 15 | 0..14 | — | — | — | AtomCollider | StorageOrder |
| `CardsB` | 14 | 1..14 | — | — | — | DungeonEnhancement, DreamUpgrade | Card, CardDropChance |
| `CardsG` | 14 | 1..14 | — | — | — | DungeonEnhancement, DreamUpgrade | Card, CardDropChance |
| `DropTblbg` | 14 | 0..13 | — | — | — | DungeonEnhancement, DreamUpgrade | CardDropChance |
| `ResPosty` | 14 | 0..13 | — | — | — | DungeonEnhancement, DreamUpgrade | ResearchGridBonus, PostOfficeUpgrades |
| `TaskUpgArrow` | 14 | 1..14 | — | — | — | DungeonEnhancement, DreamUpgrade | JadeUpgrade, DreamUpgrade, NinjaUpgrade |
| `CardSet` | 13 | 0..26 (gaps) | — | — | — | PetUpgrade | Card, Asset, CardDropChance |
| `UIAnvilItemTabs` | 13 | 1..13 | — | — | — | PetUpgrade | ItemDetail, DungeonItem, SpecificItem |
| `UIAnvilTitleCards` | 13 | 1..13 | — | — | — | PetUpgrade | Card, CardDropChance |
| `BubbaMF` | 12 | 0..11 | — | — | — | LampWish | BubbaUpgrade |
| `HoleLampUpg` | 12 | 0..11 | — | — | — | LampWish | DreamUpgrade, LampWish, JadeUpgrade |
| `PetUpg` | 12 | 0..11 | — | — | — | LampWish | PetUpgrade, PetGene, JadeUpgrade |
| `TaskTab` | 12 | 1..12 | — | — | — | LampWish | WeeklyTask |
| `PetUpgLv` | 11 | 1..11 | — | — | — | SaltLick | PetUpgrade, PetGene, JadeUpgrade |
| `TrapBoxSet` | 11 | 1..11 | — | — | — | SaltLick | TrapBox, GamingBox |
| `PetBrd` | 10 | 0..9 | — | — | — | GamingBox, ZenithMarket | PetUpgrade, PetGene |
| `PrizeCardWin` | 10 | 0..9 | — | — | — | GamingBox, ZenithMarket | Card, CardDropChance |
| `ResSqH` | 10 | 0..9 | — | — | — | GamingBox, ZenithMarket | ResearchGridBonus |
| `CoralPlant` | 9 | 0..8 | — | — | — | RefineryCost, Shrine, OrionUpgrade | CoralReefUpgrade |
| `DungStatTr` | 9 | 0..8 | — | — | — | RefineryCost, Shrine, OrionUpgrade | Statue, DungeonItem, DungeonEnhancement |
| `TowerType` | 9 | 0..8 | — | — | — | RefineryCost, Shrine, OrionUpgrade | Recipe, Building |
| `FishTKrod` | 8 | 0..7 | — | — | — | DivinityStyle, SummonUnit | FishingToolkit, BigFishBonus, CardDropChance |
| `GamingItem` | 8 | 0..8 (gaps) | — | — | — | DivinityStyle, SummonUnit | GamingPalette, GamingSuperbits, GamingBox |
| `HoleFightAmp` | 8 | 0..7 | — | — | — | DivinityStyle, SummonUnit | TerritoryFight |
| `ShopEZ` | 8 | 0..7 | — | — | — | DivinityStyle, SummonUnit | SkullShop, FlurboShop, ArcadeBonus |
| `SumCard` | 8 | 0..7 | — | — | — | DivinityStyle, SummonUnit | Card, CardDropChance |
| `SummC` | 8 | 1..8 | — | — | — | DivinityStyle, SummonUnit | SummonUnit, SummonUpgrade |
| `SummMob` | 8 | 0..7 | — | — | — | DivinityStyle, SummonUnit | SummonUnit, SummonUpgrade |
| `Dung_Rank` | 91 | 0..90 | — | — | — | — | DungeonItem, DungeonEnhancement, CardDropChance |
| `PachiShopICON` | 75 | 0..74 | — | — | — | — | GuildIcon, SkullShop, FlurboShop |
| `CaveShopUpg` | 68 | 0..67 | — | — | — | — | JadeUpgrade, SummonUpgrade, SkullShop |
| `ArcaneUpg` | 63 | 0..62 | — | — | — | — | JadeUpgrade, DreamUpgrade, NinjaUpgrade |
| `GrimoireUpg` | 56 | 0..55 | — | — | — | — | DreamUpgrade, SummonUpgrade, JadeUpgrade |
| `Ccards` | 42 | 1..42 | — | — | — | — | Card, CardDropChance |
| `NametagLeft_` | 42 | 0..41 | — | — | — | — | Recipe |
| `NametagMiddle_` | 42 | 0..41 | — | — | — | — | Recipe |
| `NametagRight_` | 42 | 0..41 | — | — | — | — | Recipe |
| `EquipmentShirts` (as `Equip`) | 41 | 1..41 | — | — | — | Bribe, Artifact | — |
| `EquipmentShoes` (as `Equip`) | 41 | 1..41 | — | — | — | Bribe, Artifact | — |
| `MineTile` | 41 | 0..49 (gaps) | — | — | — | Bribe, Artifact | — |
| `EquipmentPendant` (as `Equip`) | 36 | 1..36 | — | — | — | PetGene | — |
| `VoteBon` | 35 | 0..34 | — | — | — | Titan | — |
| `MineH` | 32 | 0..31 | — | — | — | Statue | — |
| `CookingSpiceB` | 30 | 0..29 | — | — | — | FishingToolkit | — |
| `MeritBon` | 27 | 1..27 | — | — | — | Building | — |
| `UIChestTabs` | 27 | 1..27 | — | — | — | Building | — |
| `ConsoleChip` | 26 | 0..25 | — | — | — | — | Chip |
| `NjTr` | 25 | 0..24 | — | — | — | KeychainBonus, WeeklyTask, Prayer | — |
| `ConsoleJwl` | 24 | 0..23 | — | — | — | PostOfficeUpgrades, Sigil | — |
| `Popup` | 24 | 11..34 | — | — | — | PostOfficeUpgrades, Sigil | — |
| `menuserver` | 24 | 1..24 | — | — | — | PostOfficeUpgrades, Sigil | — |
| `menuservertab` | 24 | 1..24 | — | — | — | PostOfficeUpgrades, Sigil | — |
| `B2P` | 22 | 1..27 (gaps) | — | — | — | WeeklyAction, Chip | — |
| `PopupNum` | 22 | 1..23 (gaps) | — | — | — | WeeklyAction, Chip | — |
| `uiPatchTop` | 20 | 0..19 | — | — | — | SkullShop, PoppyUpgrade | — |
| `B3P` | 19 | 1..19 | — | — | — | FlurboShop | — |
| `HolePOI` | 19 | 0..19 (gaps) | — | — | — | FlurboShop | — |
| `CardsA` | 17 | 0..16 | — | — | — | — | Card, CardDropChance |
| `CardsH` | 17 | 1..17 | — | — | — | — | Card, CardDropChance |
| `CraftMat` | 17 | 1..17 | — | — | — | — | Recipe |
| `B1P` | 16 | 1..16 | — | — | — | MarketInfo | — |
| `EQtrans_` | 16 | 0..15 | — | — | — | MarketInfo | — |
| `EquipmentTools` (as `Equip`) | 16 | 1..16 | — | — | — | MarketInfo | — |
| `TestObj` | 16 | 1..16 | — | — | — | MarketInfo | — |
| `CaveDoor` | 15 | 0..14 | — | — | — | AtomCollider | — |
| `EquipmentBows` (as `Equip`) | 15 | 1..15 | — | — | — | AtomCollider | — |
| `EquipmentRingsChat` | 15 | 1..15 | — | — | — | AtomCollider | — |
| `FarmStFood` | 15 | 0..14 | — | — | — | AtomCollider | — |
| `EquipmentToolsHatchet` (as `Equip`) | 14 | 0..13 | — | — | — | DungeonEnhancement, DreamUpgrade | — |
| `EquipmentWands` (as `Equip`) | 14 | 1..14 | — | — | — | DungeonEnhancement, DreamUpgrade | — |
| `UIAnvilScrollCircle` | 13 | 1..13 | — | — | — | PetUpgrade | — |
| `UIquickref` | 13 | 1..13 | — | — | — | PetUpgrade | — |
| `Afkz` | 12 | 1..12 | — | — | — | LampWish | — |
| `CookingF` | 12 | 0..11 | — | — | — | LampWish | — |
| `EquipmentPunching` (as `Equip`) | 12 | 1..12 | — | — | — | LampWish | — |
| `HoleJarR` | 12 | 0..11 | — | — | — | LampWish | — |
| `NjD` | 12 | 0..11 | — | — | — | LampWish | — |
| `RooMG` | 12 | 0..11 | — | — | — | LampWish | — |
| `TomeTop` | 12 | 0..11 | — | — | — | LampWish | — |
| `w7A` | 12 | 1..12 | — | — | — | LampWish | — |
| `w7B` | 12 | 1..12 | — | — | — | LampWish | — |
| `HoleWellSedi` | 11 | 0..10 | — | — | — | SaltLick | — |
| `TournyBracketSubTitle0_` | 11 | 0..10 | — | — | — | SaltLick | — |
| `TournyBracketSubTitle1_` | 11 | 0..10 | — | — | — | SaltLick | — |
| `TournyBracketSubTitle2_` | 11 | 0..10 | — | — | — | SaltLick | — |
| `TournyBracketSubTitle3_` | 11 | 0..10 | — | — | — | SaltLick | — |
| `TournyBracketSubTitle4_` | 11 | 0..10 | — | — | — | SaltLick | — |
| `UIclipHeader` | 11 | 0..101 (gaps) | — | — | — | SaltLick | — |
| `CaveMainBG` | 10 | 0..9 | — | — | — | GamingBox, ZenithMarket | — |
| `CaveRockExit` | 10 | 0..9 | — | — | — | GamingBox, ZenithMarket | — |
| `CaveTile` | 10 | 0..9 | — | — | — | GamingBox, ZenithMarket | — |
| `CogSm_` | 10 | 0..9 | — | — | — | GamingBox, ZenithMarket | — |
| `EquipmentSword` (as `Equip`) | 10 | 1..10 | — | — | — | GamingBox, ZenithMarket | — |
| `Feaz` | 10 | 0..9 | — | — | — | GamingBox, ZenithMarket | — |
| `HoleHarpNote` | 10 | 0..9 | — | — | — | GamingBox, ZenithMarket | — |
| `RefSlot` | 10 | 0..9 | — | — | — | GamingBox, ZenithMarket | — |
| `SushiButton` | 10 | 0..9 | — | — | — | GamingBox, ZenithMarket | — |
| `aBuyBtn` | 10 | 0..9 | — | — | — | GamingBox, ZenithMarket | — |
| `z_` | 10 | 0..9 | — | — | — | GamingBox, ZenithMarket | — |
| `EquipmentGown` (as `Equip`) | 9 | 0..8 | — | — | — | RefineryCost, Shrine, OrionUpgrade | — |
| `Gbutton` | 9 | 1..9 | — | — | — | RefineryCost, Shrine, OrionUpgrade | — |
| `Gpopup` | 9 | 0..8 | — | — | — | RefineryCost, Shrine, OrionUpgrade | — |
| `HoleUItab` | 9 | 0..8 | — | — | — | RefineryCost, Shrine, OrionUpgrade | — |
| `RefRankOverlay` | 9 | 1..9 | — | — | — | RefineryCost, Shrine, OrionUpgrade | — |
| `RefSlotBG` | 9 | 1..9 | — | — | — | RefineryCost, Shrine, OrionUpgrade | — |
| `StoneW` | 9 | 1..9 | — | — | — | RefineryCost, Shrine, OrionUpgrade | — |
| `aBrewBoostSel` | 9 | 0..8 | — | — | — | RefineryCost, Shrine, OrionUpgrade | — |
| `FarmStickerB` | 8 | 0..7 | — | — | — | DivinityStyle, SummonUnit | — |
| `FarmStickerS` | 8 | 0..7 | — | — | — | DivinityStyle, SummonUnit | — |
| `FoodEvent` | 8 | 1..8 | — | — | — | DivinityStyle, SummonUnit | — |
| `HoleMineP` | 8 | 0..7 | — | — | — | DivinityStyle, SummonUnit | — |
| `HolePOI10_` | 8 | 0..7 | — | — | — | DivinityStyle, SummonUnit | — |
| `HoleUIvillager` | 8 | 0..7 | — | — | — | DivinityStyle, SummonUnit | — |
| `RefTabs` | 8 | 1..8 | — | — | — | DivinityStyle, SummonUnit | — |
| `StoneA` | 8 | 1..8 | — | — | — | DivinityStyle, SummonUnit | — |
| `StoneT` | 8 | 1..8 | — | — | — | DivinityStyle, SummonUnit | — |
| `TournyCDf` | 8 | 0..7 | — | — | — | DivinityStyle, SummonUnit | — |
| `TournyReward` | 8 | 0..7 | — | — | — | DivinityStyle, SummonUnit | — |
| `UIbuttons_` | 8 | 1..8 | — | — | — | DivinityStyle, SummonUnit | — |
| `UIclipSign` | 8 | 0..7 | — | — | — | DivinityStyle, SummonUnit | — |
| `WorshipTop` | 8 | 0..7 | — | — | — | DivinityStyle, SummonUnit | — |
| `aBrewBar` | 8 | 0..7 | — | — | — | DivinityStyle, SummonUnit | — |
| `aBrewBoostBar` | 8 | 0..7 | — | — | — | DivinityStyle, SummonUnit | — |
| `aBrewButton` | 8 | 0..7 | — | — | — | DivinityStyle, SummonUnit | — |
| `MfaceT` | 185 | 0..184 | — | — | — | — | — |
| `scene-` | 160 | 0..160 (gaps) | — | — | — | — | — |
| `Quest` | 120 | 1..120 | — | — | — | — | — |
| `Mface` | 117 | 1..117 | — | — | — | — | — |
| `aSteam` | 64 | 0..317 (gaps) | — | — | — | — | — |
| `aBubbles` | 46 | 0..311 (gaps) | — | — | — | — | — |
| `Gflag` | 45 | 1..45 | — | — | — | — | — |
| `UISkillTabs` | 44 | 0..43 | — | — | — | — | — |
| `FarmPlant` | 43 | 0..42 | — | — | — | — | — |
| `aStirStick` | 43 | 0..310 (gaps) | — | — | — | — | — |
| `CharFam` | 42 | 0..41 | — | — | — | — | — |
| `SLq` | 39 | 0..38 | — | — | — | — | — |
| `SLqB` | 39 | 0..38 | — | — | — | — | — |
| `EquipmentRings` (as `Equip`) | 38 | 1..38 | — | — | — | — | — |
| `EquipmentTransparent` | 33 | 1..208 (gaps) | — | — | — | — | — |
| `EquipmentPants` (as `Equip`) | 31 | 1..32 (gaps) | — | — | — | — | — |
| `EquipmentCape` (as `Equip`) | 23 | 0..22 | — | — | — | — | — |
| `PopupNumRealz` | 21 | 10..30 | — | — | — | — | — |
