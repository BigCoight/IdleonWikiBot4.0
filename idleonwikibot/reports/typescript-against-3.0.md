# The TypeScript export, against the 3.0 bot's

**4.0, 1.20d** against **3.0**. Written by `core.tools.port.ts_changelog`; do not hand-edit.

The fork's export was produced from an older build, so a difference below may be one we made or one the game made. This says *what* changed between the two outputs, which is what a consumer has to deal with either way; it does not say who changed it.

| | ours | theirs |
| --- | ---: | ---: |
| repositories | 168 | 114 |
| interfaces | 215 | 202 |
| enums | 13 | 18 |
| interfaces that inherit | 0 | 50 |
| rows across every repository | 43,236 | 19,071 |

Version exported: **1.20d**.

## Fields that look renamed

One field left and one arrived, in the same interface, with the same type. Two unrelated changes look the same, so these are worth a look rather than settled -- each is listed again below as an addition and a removal.

| Interface | Theirs | Ours | Type |
| --- | --- | --- | --- |
| `ChipModel` | `baseVal` | `baseValue` | `number` |
| `DropTableModel` | `subTable` | `name` | `string` |
| `JewelModel` | `range` | `reach` | `number` |
| `MapNameModel` | `intName` | `internalName` | `string` |
| `SeedInfoModel` | `lvlReq` | `levelReq` | `number` |
| `StampItemModel` | `ID` | `itemId` | `number` |
| `WeeklyActionModel` | `desc` | `description` | `string` |

## Repositories

99 in both.

**Only ours (69)**

`AccountWideQuestRepo`, `ArcadeRewardRepo`, `ArmoryUpgradeRepo`, `AssetRepo`, `BehaviourRepo`, `BellActionRepo`, `BellBonusRepo`, `BigFishBonusRepo`, `BubbaUpgradeRepo`, `ButtonTaskRepo`, `CarryCapacityRepo`, `ChapterRepo`, `CompassUpgradeRepo`, `ConstellationRepo`, `CoralReefUpgradeRepo`, `DeathNoteRepo`, `DiscoveryRepo`, `DungeonEnemyRepo`, `DungeonEnhancementRepo`, `DungeonItemRepo`, `DungeonPassiveRepo`, `DungeonTraitRepo`, `EmperorBonusRepo`, `EquipmentSetRepo`, `EtcBonusRepo`, `ExoticMarketRepo`, `FountainUpgradeRepo`, `GameAttributeRepo`, `GameClassRepo`, `GamingPaletteRepo`, `GuildIconRepo`, `GuildTaskRepo`, `HarpNotesRepo`, `ItemEquipNoteRepo`, `LegendTalentRepo`, `MainQuestRepo`, `MapLayoutRepo`, `MapSceneRepo`, `MineheadUpgradeRepo`, `MonsterRepo`, `NpcHeadRepo`, `ObolRarityRepo`, `ObolShapeRepo`, `OccurrenceRepo`, `OrbletMarketRepo`, `OrionUpgradeRepo`, `PoppyUpgradeRepo`, `ResearchGridBonusRepo`, `RiftBonusRepo`, `RiftMonsterRepo`, `RiftTaskRepo`, `RoyalResourceRepo`, `SkillRepo`, `StampBonusIndexRepo`, `StarSignRepo`, `SteamAchieveRepo`, `SteamAchievementRepo`, `SushiRepo`, `SushiStationUpgradeRepo`, `TalentEnhancementRepo`, `TalentRepo`, `TesseractUpgradeRepo`, `TitanRepo`, `TowerTraitRepo`, `TunnelRepo`, `UpgradeRepo`, `VialRepo`, `WorshipRepo`, `ZenithMarketRepo`

**Only theirs (15)**

`AmplifierStoneRepo`, `ConstellationsRepo`, `CourtCaseRepo`, `CustomSourceRepo`, `DungEnemyRepo`, `DungEnhanceRepo`, `DungItemRepo`, `DungPassivesRepo`, `DungTraitRepo`, `EctBonusRepo`, `EnemyDetailsRepo`, `StarSignsRepo`, `SummonEnemyBonusRepo`, `SummonEnemyRepo`, `TalentNameRepo`

## Interfaces

126 in both.

**Only ours (89)**

`AccountWideQuestModel`, `ArcadeRewardModel`, `AssetModel`, `AttributeEntryModel`, `BehaviourBlockModel`, `BehaviourEventModel`, `BehaviourModel`, `BehaviourSettingModel`, `BellActionModel`, `BellBonusModel`, `BigFishBonusModel`, `BubbaUpgradeModel`, `ButtonTaskModel`, `CardModel`, `CarryCapacityBagModel`, `ChapterBonusModel`, `ColosseumEnemyModel`, `CompassUpgradeModel`, `CoralReefUpgradeModel`, `CustomRequirementModel`, `DeathNoteMobModel`, `DetailedComponentModel`, `DungeonEnemyModel`, `DungeonEnhancementModel`, `DungeonItemModel`, `DungeonPassiveModel`, `DungeonPassiveSetModel`, `DungeonTraitSetModel`, `EmperorBonusModel`, `EquipmentSetModel`, `ExoticMarketUpgradeModel`, `FishPoolEntryModel`, `FishingToolkitItemModel`, `FoodItemModel`, `FountainUpgradeModel`, `GameAttributeModel`, `GameClassModel`, `GamingPaletteModel`, `GuildIconModel`, `GuildTaskModel`, `HarpNoteModel`, `ItemDetailModel`, `ItemEquipNoteModel`, `ItemSourcesModel`, `ItemUsesModel`, `LegendTalentModel`, `MainQuestLineModel`, `MapLayerModel`, `MapLayoutModel`, `MapRegionModel`, `MapSceneModel`, `MapTransitionModel`, `MonsterModel`, `NamedIndexModel`, `NpcPlaceModel`, `OccurrenceModel`, `OrbletMarketUpgradeModel`, `OwlUpgradeModel`, `PlacedActorModel`, `PostOfficeBoxModel`, `PostOfficeExtraModel`, `PostOfficePartModel`, `ResearchGridBonusModel`, `RiftBonusModel`, `RiftMonsterModel`, `RiftTaskModel`, `RoyalResourceModel`, `SkillModel`, `SlabItemModel`, `SpelunkingChapterModel`, `SpelunkingDiscoveryModel`, `SpelunkingTunnelModel`, `SpelunkingUpgradeModel`, `StampBonusIndexModel`, `SteamAchieveRowModel`, `SteamAchievementModel`, `SubTableSourceModel`, `SushiModel`, `SushiStationUpgradeModel`, `TalentEnhancementModel`, `TaskShopEntryModel`, `TieredUpgradeModel`, `TitanModel`, `TowerTraitModel`, `VaultUpgradeModel`, `VendorStockModel`, `VialModel`, `WorshipTotemModel`, `ZenithMarketModel`

**Only theirs (76)**

`ACItemModel`, `AmplifierStoneModel`, `BaseNinjaItemModel`, `BonusItemModel`, `BuildModel`, `BuildTabModel`, `BuildTalentModel`, `CardDataModel`, `CardDropModel`, `CaseOutcomeModel`, `CauldronModel`, `CoinDropModel`, `CoinRewardModel`, `ColEnemyModel`, `ColWaveModel`, `CollectionModelModel`, `CommonItemModel`, `ComponentBaseModel`, `ConsumableItemModel`, `CourtCaseModel`, `CropComponentModel`, `CustomQuestModel`, `CustomReqModel`, `DetRecipeComponentModel`, `DungEnemyModel`, `DungEnhanceModel`, `DungItemModel`, `DungPassiveModel`, `DungPassivesModel`, `DungSetModel`, `DungTraitModel`, `EctBonusModel`, `EnemyDetailsModel`, `EquipItemModel`, `ExpRewardModel`, `FishPoolModel`, `FishingTKItemModel`, `GrimoireUpgradeModel`, `ItemDropModel`, `ItemQuestModel`, `ItemVendorsModel`, `JadeComponentModel`, `LiquidComponentModel`, `MealComponentModel`, `MiscUpgradeModel`, `NinjaPristineCharmModel`, `NinjaTrinketModel`, `NinjaWeaponModel`, `NoteModel`, `NpcNoteModel`, `PartModel`, `PostOfficeUpgradesModel`, `QtylessComponentModel`, `QuestItemModel`, `RecipeDropModel`, `RecipeRewardModel`, `SailTreasureComponentModel`, `SlabItemSortModel`, `SoulComponentModel`, `SourcesModel`, `SpiceComponentModel`, `StatItemModel`, `StorageOrdersModel`, `SubTableDropModel`, `SubTablesModel`, `SummonComponentModel`, `SummonEnemyBonusModel`, `SummonEnemyModel`, `TalentDropModel`, `TalentNameModel`, `TalentRewardModel`, `TaskShopDescModel`, `UpgradeVaultItemModel`, `UpgradeVaultModel`, `UsesModel`, `VendorsModel`

## Enums

7 in both.

**Only ours (6)**

`AssetKindEnum`, `ComponentKindEnum`, `DropKindEnum`, `NamedByEnum`, `PlacementEvidenceEnum`, `SourceKindEnum`

**Only theirs (11)**

`AFKTypeEnum`, `CaseOutcomeTypeEnum`, `CosmoTypeEnum`, `CourtCheckTypeEnum`, `EnemyTypeEnum`, `NinjaItemTypeEnum`, `PoolTypeEnum`, `QuestTypeEnum`, `RandoListDescriptionsEnum`, `SedimentTypeEnum`, `TomeScalingEnum`

## Interfaces whose fields moved

86 of them.

### `AchievementModel`

- only ours: `quantity`, `description`
- only theirs: `qty`, `desc`

### `ActiveTalentModel`

- only ours: `k`, `d`, `afkRange`, `afkType`, `afkActivity`
- only theirs: `K`, `D`, `AFKrange`, `AFKtype`, `AFKactivity`

### `AnvilProduceModel`

- only ours: `levelRequirement`, `slot`, `displayName`
- only theirs: `no`, `levelReq`

### `ArenaBonusModel`

- only ours: `rank`, `description`
- only theirs: `desc`

### `ArmourItemModel`

- only ours: `levelReqToCraft`, `levelReqToEquip`, `itemClass`, `weaponPower`, `strength`, `agility`, `wisdom`, `luck`, `defence`, `misc1`, `misc2`, `upgradeSlotsLeft`, `skill`, `skillPower`
- only theirs: `Skill`, `Skill_Power`, `lvReqToCraft`, `lvReqToEquip`, `Class`, `Weapon_Power`, `STR`, `AGI`, `WIS`, `LUK`, `Defence`, `miscUp1`, `miscUp2`, `Upgrade_Slots_Left`

### `ArtifactModel`

- only ours: `omnipotentBonus`, `omnipotentBonusQty`, `transcendentBonus`, `transcendentBonusQty`

### `BossAttackModel`

- only ours: `index`

### `BossDetailsModel`

- only ours: `internalName`, `displayName`

### `BribeModel`

- `amount`: `number` -> `string`

### `BubbleModel`

- only ours: `index`, `scaling`
- only theirs: `func`
- `requirements`: `ComponentBaseModel[]` -> `ComponentModel[]`

### `BuildingModel`

- only ours: `levelUpReq`, `maxLevel`, `costIncrement`, `bonusIncrement`
- only theirs: `lvlUpReq`, `maxLvl`, `costInc`, `bonusInc`

### `CardDropChanceModel`

- only ours: `displayName`

### `CardItemModel`

- `cardData`: `CardDataModel` -> `CardModel`

### `CardSetModel`

- only ours: `name`

### `ChipModel`

- only ours: `baseValue`
- only theirs: `baseVal`
- `requirements`: `ComponentBaseModel[]` -> `ComponentModel[]`

### `ColosseumModel`

- only ours: `x1`, `x2`, `x3`, `x4`, `x5`, `x6`, `reward1`, `reward2`, `reward3`, `x7`, `x8`, `x9`, `x10`, `x11`, `x12`
- only theirs: `map`, `node`, `colMap`, `keyCost`, `infoX`, `infoY`, `bronzeScore`, `silverScore`, `goldScore`, `bronzeNode`, `silverNode`, `goldNode`, `bronzeX`, `silverX`, `goldX`
- `waves`: `ColWaveModel[]` -> `ColosseumEnemyModel[][]`

### `CompanionModel`

- only ours: `x5`, `displayName`

### `ComponentModel`

- only ours: `kind`

### `ConstellationModel`

- only ours: `mapIndex`, `x1`, `x2`, `x3`, `kind`
- only theirs: `area`, `num1`, `num2`, `num3`, `type`

### `CosmoUpgradeModel`

- only ours: `group`, `index`, `bonusPerLevel`, `description`
- only theirs: `perLvl`, `zero`, `desc`, `cosmoType`

### `CritterModel`

- only ours: `mapIndex`, `x1`, `internalName`, `x2`, `efficiencyForBonus`, `displayName`
- only theirs: `location`, `shiny`, `effForBonus`

### `DetDropsModel`

- only ours: `item`, `displayName`

### `DetailedRecipeModel`

- only ours: `steps`, `totals`
- only theirs: `detRecipe`, `detRecipeTotals`

### `DialogueLineModel`

- only ours: `index`, `kind`, `text`, `nextIndex`, `levelRequirement`, `levelType`, `questIndex`, `name`
- only theirs: `Type`, `DialogueText`, `NextIndex`, `Name`

### `DropModel`

- only ours: `kind`

### `DropTableModel`

- only ours: `name`
- only theirs: `subTable`

### `EnemyModel`

- only ours: `internalName`, `displayName`, `boss`
- only theirs: `bossData`
- `details`: `EnemyDetailsModel` -> `MonsterModel`

### `EnemyNavModel`

- only ours: `internalName`, `displayName`

### `EnemyTableModel`

- only ours: `monster`, `displayName`

### `FeatherModel`

- `x3`: `number` -> `string`

### `FishingToolkitModel`

- only ours: `displayName`

### `GemShopItemModel`

- only ours: `item`, `shopName`, `description`, `x1`, `quantity`
- only theirs: `name`, `mtxName`, `itemDisplayName`, `desc`, `no`, `qty`

### `HoleBuildingModel`

- only ours: `x1`, `x2`, `maxLevel`, `x3`, `description`, `displayOrder`
- only theirs: `squareImageType`, `costType`, `baseCost`, `costCalcType`, `desc`, `order`

### `IslandInfoModel`

- only ours: `unlockQuantity`, `x1`, `position`, `artifacts`
- only theirs: `unlockQty`, `cloudsUnlocked`, `xYPointer`, `artifactsPerIsland`

### `ItemModel`

- only ours: `internalName`, `displayName`, `setName`, `slabOrder`
- only theirs: `item`, `notes`, `vendors`, `anvilProduction`, `detDrops`, `slabSort`, `itemSet`
- `sources`: `SourcesModel` -> `SourceModel[]`

### `ItemSetModel`

- only ours: `item`, `setName`, `members`, `displayName`
- only theirs: `set`

### `JadeUpgradeModel`

- only ours: `cost`, `costMultiplier`
- only theirs: `costA`, `costB`, `filler1`, `filler2`

### `JewelModel`

- only ours: `reach`
- only theirs: `range`
- `requirements`: `ComponentBaseModel[]` -> `ComponentModel[]`

### `KeychainBonusesModel`

- only ours: `name`, `displayName`

### `KeychainItemModel`

- only ours: `levelReqToCraft`, `levelReqToEquip`, `itemClass`, `weaponPower`, `strength`, `agility`, `wisdom`, `luck`, `defence`, `misc1`, `misc2`, `upgradeSlotsLeft`
- only theirs: `lvReqToCraft`, `lvReqToEquip`, `Class`, `Weapon_Power`, `STR`, `AGI`, `WIS`, `LUK`, `Defence`, `miscUp1`, `miscUp2`, `Upgrade_Slots_Left`

### `LabBonusModel`

- only ours: `number`, `reach`
- only theirs: `no`, `range`

### `MapDataModel`

- only ours: `displayName`

### `MapNameModel`

- only ours: `internalName`
- only theirs: `intName`

### `MarketInfoModel`

- only ours: `maxLevel`, `bonusPerLevel`
- only theirs: `maxLvl`, `bonusPerLvl`

### `NinjaItemModel`

- only ours: `internalName`, `kind`, `x1`, `x2`, `x3`, `x4`
- only theirs: `desc`, `filler`, `internalId`, `itemTypeId`, `itemType`, `itemId`

### `NinjaUpgradeModel`

- only ours: `bonusPerLevel`
- only theirs: `bonusPerLvl`

### `NpcHeadModel`

- only ours: `kind`, `rolled`
- only theirs: `noQuest`, `type`, `notes`

### `NpcModel`

- only ours: `internalName`, `name`, `derivedMaps`
- `quests`: `Record<string` -> `QuestModel[]`

### `ObolItemModel`

- only ours: `levelReqToCraft`, `levelReqToEquip`, `itemClass`, `weaponPower`, `strength`, `agility`, `wisdom`, `luck`, `defence`, `misc1`, `misc2`, `upgradeSlotsLeft`, `skill`, `skillPower`
- only theirs: `Skill`, `Skill_Power`, `lvReqToCraft`, `lvReqToEquip`, `Class`, `Weapon_Power`, `STR`, `AGI`, `WIS`, `LUK`, `Defence`, `miscUp1`, `miscUp2`, `Upgrade_Slots_Left`

### `PetModel`

- only ours: `petId`, `unlockOrder`, `geneIndex`
- only theirs: `stats`, `gene`

### `PetStatModel`

- only ours: `displayName`

### `PostOfficeModel`

- only ours: `index`, `name`, `extra`
- only theirs: `coinRewards`
- `orders`: `PartModel[]` -> `PostOfficePartModel[]`
- `rewards`: `PartModel[]` -> `PostOfficePartModel[]`

### `QuestModel`

- only ours: `index`, `internalName`, `name`, `difficulty`, `text`, `consumeItems`, `inventorySpacesNeeded`, `noSpaceIndex`, `itemRequirements`, `customRequirements`, `rewards`
- only theirs: `ConsumeItems`, `InventorySpacesNeeded`, `NoSpaceIndex`, `Rewards`, `QuestName`, `Difficulty`, `note`, `Type`, `DialogueText`, `NextIndex`, `Name`

### `QuestNameModel`

- only ours: `npc`, `dialogueIndex`, `internalName`, `reclaimable`

### `RandoListModel`

- only ours: `index`, `name`

### `RecipeModel`

- only ours: `internalName`, `components`, `displayName`, `craftNumber`
- only theirs: `intID`, `recipe`, `no`, `recipeFrom`

### `RefineryCostModel`

- only ours: `name`, `displayName`
- `cost`: `ComponentBaseModel[]` -> `ComponentModel[]`

### `SaltLickModel`

- only ours: `displayName`

### `SeedInfoModel`

- only ours: `levelReq`
- only theirs: `lvlReq`

### `ShinyBonusModel`

- only ours: `index`, `description`, `perLevel`
- only theirs: `shinyIndex`, `shinyBonusDesc`, `bonusPerLvl`

### `SigilModel`

- only ours: `x3`, `x4`, `x5`, `x6`

### `SkullItemModel`

- only ours: `levelReqToCraft`, `levelReqToEquip`, `itemClass`, `weaponPower`, `strength`, `agility`, `wisdom`, `luck`, `defence`, `misc1`, `misc2`, `upgradeSlotsLeft`, `skill`, `skillPower`, `speed`
- only theirs: `Skill`, `Skill_Power`, `Speed`, `lvReqToCraft`, `lvReqToEquip`, `Class`, `Weapon_Power`, `STR`, `AGI`, `WIS`, `LUK`, `Defence`, `miscUp1`, `miscUp2`, `Upgrade_Slots_Left`

### `SourceModel`

- only ours: `kind`, `reference`, `name`, `page`, `quantity`, `chance`
- only theirs: `wikiName`, `txtName`

### `StampDataModel`

- only ours: `startValue`, `materialCostExponent`, `coinCostExponent`
- only theirs: `startV`, `mCostExp`, `cCostExp`
- `material`: `QtylessComponentModel` -> `ComponentModel`

### `StampItemModel`

- only ours: `itemId`
- only theirs: `ID`

### `StarSignModel`

- only ours: `index`, `bonuses`, `previousRequired`
- only theirs: `text`, `prevReq`

### `StorageOrderModel`

- only ours: `displayName`

### `SubTableModel`

- only ours: `sources`
- only theirs: `chance`, `quantity`

### `SummonUnitModel`

- only ours: `collisionRadius`, `quantityText`, `minQuantity`, `maxQuantity`
- only theirs: `colRadius`, `qtyText`, `minQty`, `maxQty`

### `SummonUpgradeModel`

- only ours: `bonusQuantity`, `summonLevelReq`, `maxLevel`
- only theirs: `bonusQty`, `summonLvlReq`, `maxLvl`, `filler`

### `TalentModel`

- only ours: `id`, `bonus`
- only theirs: `x1`, `x2`, `funcX`, `y1`, `y2`, `funcY`, `lvlUpText`, `skillIndex`, `activeData`

### `TalentTreeModel`

- only ours: `name`, `special`
- `talents`: `Record<string` -> `number[]`

### `TaskDescriptionModel`

- only ours: `x1`, `x2`, `secondLine`, `thresholds`, `group`
- only theirs: `extraStr`, `number1`, `descLine2`, `numbers`

### `TaskUnlockModel`

- only ours: `tab`, `recipe`
- only theirs: `tabNo`, `recipNo`

### `TaskUnlocksModel`

- only ours: `world`, `tiers`
- only theirs: `unlocks`

### `TerritoryFightModel`

- only ours: `image`
- only theirs: `img`, `filler1`, `filler2`, `filler3`

### `TomeModel`

- only ours: `keyQuantity`, `scaling`, `totalValue`, `description`, `uiPosition`
- only theirs: `keyQty`, `scalingType`, `totalVal`, `desc`

### `ToolItemModel`

- only ours: `levelReqToCraft`, `levelReqToEquip`, `itemClass`, `weaponPower`, `strength`, `agility`, `wisdom`, `luck`, `defence`, `misc1`, `misc2`, `upgradeSlotsLeft`, `skill`, `skillPower`, `speed`
- only theirs: `Skill`, `Skill_Power`, `Speed`, `lvReqToCraft`, `lvReqToEquip`, `Class`, `Weapon_Power`, `STR`, `AGI`, `WIS`, `LUK`, `Defence`, `miscUp1`, `miscUp2`, `Upgrade_Slots_Left`

### `TrapBoxItemModel`

- only ours: `levelReqToCraft`, `levelReqToEquip`, `itemClass`, `weaponPower`, `strength`, `agility`, `wisdom`, `luck`, `defence`, `misc1`, `misc2`, `upgradeSlotsLeft`, `skill`, `skillPower`, `speed`, `trapBox`
- only theirs: `trapBoxData`, `Skill`, `Skill_Power`, `Speed`, `lvReqToCraft`, `lvReqToEquip`, `Class`, `Weapon_Power`, `STR`, `AGI`, `WIS`, `LUK`, `Defence`, `miscUp1`, `miscUp2`, `Upgrade_Slots_Left`

### `TrapBoxModel`

- only ours: `displayName`

### `UseModel`

- only ours: `repository`, `quantity`
- only theirs: `repoSource`, `name`, `amount`, `type`

### `VendorModel`

- only ours: `mapIndex`, `stock`
- only theirs: `vendor`, `item`, `quantity`, `no`, `purchasePrice`

### `WeaponItemModel`

- only ours: `levelReqToCraft`, `levelReqToEquip`, `itemClass`, `weaponPower`, `strength`, `agility`, `wisdom`, `luck`, `defence`, `misc1`, `misc2`, `upgradeSlotsLeft`, `speed`, `reach`
- only theirs: `Speed`, `Reach`, `lvReqToCraft`, `lvReqToEquip`, `Class`, `Weapon_Power`, `STR`, `AGI`, `WIS`, `LUK`, `Defence`, `miscUp1`, `miscUp2`, `Upgrade_Slots_Left`

### `WeeklyActionModel`

- only ours: `description`
- only theirs: `desc`

### `WeeklyBossModel`

- only ours: `taskIndices`, `healthMultiplier`, `xOffset`
- only theirs: `possibleTasks`, `healthMult`, `xOff`

### `WeeklyShopModel`

- only ours: `internalName`, `description`, `x1`
- only theirs: `intName`, `desc`, `itemType`

## Enums whose members moved

3 of them.

### `AbilityTypeEnum`

- `Red`: `"Red"` -> `"0"`
- `Green`: `"Green"` -> `"1"`
- `Special`: `"Special"` -> `"2"`
- `Unsure`: `"Unsure"` -> `"3"`

### `ActionTypeEnum`

- `Attack`: `"Attack"` -> `"ATTACK"`
- `Buff`: `"Buff"` -> `"BUFF"`
- `Misc`: `"Misc"` -> `"MISC"`

### `ExpTypeEnum`

- `Class`: `"Class"` -> `"0"`
- `Mining`: `"Mining"` -> `"1"`
- `Smithing`: `"Smithing"` -> `"2"`
- `Choppin`: `"Choppin"` -> `"3"`
- `Fishing`: `"Fishing"` -> `"4"`
- `Alchemy`: `"Alchemy"` -> `"5"`
- `Catching`: `"Catching"` -> `"6"`
- `Trapping`: `"Trapping"` -> `"7"`
- `Construction`: `"Construction"` -> `"8"`
- `Worship`: `"Worship"` -> `"9"`

