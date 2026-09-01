# The TypeScript export, against the 3.0 bot's

**4.0, 1.20d** against **3.0**. Written by `core.tools.port.ts_changelog`; do not hand-edit.

- Source read: `..\idleon-efficiency-main\data\domain`, newest file **2026-08-27**.
- Our export: **1.20d**.

There are three 3.0-side trees on disk and they are eighteen months apart, so the path above is part of the answer rather than a detail of the run. The fork's export was produced from a different build of the game, so a value that differs below may be one we changed or one the game changed; this says *what* changed, and `overrides/names/export_differences.toml` is where a person says which.

| | ours | theirs |
| --- | ---: | ---: |
| repositories | 168 | 161 |
| interfaces | 215 | 257 |
| enums | 13 | 18 |
| interfaces that inherit | 0 | 51 |
| rows across every repository | 43,236 | 23,411 |

Of the fields their rows carry, in the repositories both sides emit:

| | |
| --- | ---: |
| same name, same values | 435 |
| **same name, different values** | **88** |
| renamed, values intact | 120 |
| renamed, and a difference we made on purpose | 11 |
| value matches too repetitive to trust | 19 |
| **no counterpart in our rows** | **99** |
| only ours | 120 |

## Fields that kept their name and changed their values

The case no compiler catches on either side. Each is declared in `overrides/names/export_differences.toml` with a reason, and one that is not fails `test_export_differences`.

| Repository | Field | Rows differing |
| --- | --- | ---: |
| `AchievementRepo` | `rewards` | 118/420 |
| `ActiveTalentRepo` | `name` | 93/93 |
| `BellBonusRepo` | `value` | 7/7 |
| `BossDetailRepo` | `attacks` | 18/18 |
| `BribeRepo` | `amount` | 41/41 |
| `BribeRepo` | `cost` | 16/41 |
| `BuildingRepo` | `bonus` | 27/27 |
| `BuildingRepo` | `description` | 27/27 |
| `CardBonusRepo` | `bonus` | 95/96 |
| `CardDropChanceRepo` | `dropChance` | 28/228 |
| `CardRepo` | `category` | 1/274 |
| `CardRepo` | `effect` | 2/274 |
| `CardRepo` | `order` | 1/274 |
| `CardSetBonusRepo` | `bonus` | 13/13 |
| `ChipRepo` | `requirements` | 22/22 |
| `ColosseumRepo` | `waves` | 6/6 |
| `CompanionRepo` | `bonus` | 1/171 |
| `CompanionRepo` | `desc` | 1/171 |
| `CompanionRepo` | `x1` | 1/171 |
| `CompanionRepo` | `x3` | 1/171 |
| `CompanionRepo` | `x5` | 1/171 |
| `CompassUpgradeRepo` | `x2` | 173/173 |
| `CompassUpgradeRepo` | `x3` | 173/173 |
| `CompassUpgradeRepo` | `x4` | 173/173 |
| `CompassUpgradeRepo` | `x5` | 139/173 |
| `CosmoUpgradeRepo` | `name` | 31/33 |
| `CritterRepo` | `baseShinyRate` | 11/11 |
| `DetDropsRepo` | `sources` | 123/823 |
| `DreamUpgradeRepo` | `upgrade` | 10/14 |
| `DreamUpgradeRepo` | `x2` | 1/14 |
| `DropTableRepo` | `drops` | 49/49 |
| `EnemyNavRepo` | `next` | 6/146 |
| `EnemyRepo` | `details` | 403/403 |
| `EnemyRepo` | `drops` | 346/403 |
| `EnemyRepo` | `mapData` | 116/403 |
| `EnemyRepo` | `navigation` | 146/403 |
| `EnemyTableRepo` | `drops` | 365/365 |
| `FeatherRepo` | `x3` | 29/29 |
| `GamingSuperbitsRepo` | `description` | 5/68 |
| `GemShopRepo` | `cost` | 30/144 |
| `GemShopRepo` | `section` | 32/144 |
| `InfiniteTerritoryRepo` | `enemies` | 50/50 |
| `ItemDetailRepo` | `Type` | 1/2458 |
| `ItemDetailRepo` | `displayName` | 2/2458 |
| `ItemRepo` | `recipe` | 410/2419 |
| `ItemRepo` | `sources` | 2419/2419 |
| `JewelRepo` | `requirements` | 24/24 |
| `LabBonusRepo` | `bonusOff` | 18/18 |
| `LabBonusRepo` | `bonusOn` | 18/18 |
| `LampWishRepo` | `desc` | 4/11 |
| `MapDataRepo` | `map` | 327/327 |
| `MapNameRepo` | `name` | 1/165 |
| `NinjaItemRepo` | `x1` | 87/87 |
| `NinjaItemRepo` | `x2` | 87/87 |
| `NinjaItemRepo` | `x3` | 87/87 |
| `NpcRepo` | `dialogue` | 120/120 |
| `NpcRepo` | `head` | 120/120 |
| `NpcRepo` | `quests` | 120/120 |
| `PetRepo` | `shinyBonus` | 69/69 |
| `PetStatRepo` | `x1` | 12/69 |
| `PetUpgradeRepo` | `cost` | 1/13 |
| `PostOfficeUpgradesRepo` | `maxLevel` | 1/24 |
| `QuestNameRepo` | `difficulty` | 3/347 |
| `RandoListRepo` | `elements` | 3/115 |
| `RecipeRepo` | `detailedRecipe` | 410/410 |
| `RecipeRepo` | `levelReqToCraft` | 2/410 |
| `RecipeRepo` | `sellPrice` | 1/410 |
| `RecipeRepo` | `tab` | 2/410 |
| `RefineryCostRepo` | `cost` | 9/9 |
| `ShrineRepo` | `desc` | 9/9 |
| `SigilRepo` | `name` | 24/24 |
| `SourceRepo` | `sources` | 1640/1640 |
| `SpecificItemRepo` | `Type` | 1/2419 |
| `SpecificItemRepo` | `cardData` | 273/2419 |
| `SpecificItemRepo` | `description` | 2/2419 |
| `SpecificItemRepo` | `displayName` | 5/2419 |
| `SpecificItemRepo` | `dropChance` | 80/2419 |
| `SpecificItemRepo` | `fishingToolkit` | 28/2419 |
| `SpecificItemRepo` | `stampData` | 128/2419 |
| `SubTableRepo` | `sources` | 6/44 |
| `SushiStationUpgradeRepo` | `maxLevel` | 33/45 |
| `TaskDescriptionRepo` | `description` | 1/114 |
| `TerritoryFightRepo` | `enemies` | 25/28 |
| `UpgradeVaultRepo` | `name` | 30/88 |
| `UpgradeVaultRepo` | `x2` | 88/88 |
| `UsesRepo` | `uses` | 554/554 |
| `WeeklyShopRepo` | `name` | 19/20 |
| `WeeklyTaskRepo` | `requirement` | 18/25 |

### `AchievementRepo.rewards`

- theirs: `"*2% Arcade balls/hr"`
- ours: `"*{2% Arcade balls/hr"`

### `ActiveTalentRepo.name`

- theirs: `"Blah"`
- ours: `"BLAH"`

### `BellBonusRepo.value`

- theirs: `"0.5"`
- ours: `0.5`

### `BossDetailRepo.attacks`

- theirs: `[{"damage": 1250, "name": "Hammer"}, {"damage": 300, "name": "Scimitar"}, {"damage": ...`
- ours: `[{"damage": 1250, "index": 0, "name": "Hammer"}, {"damage": 300, "index": 1, "name": ...`

### `BribeRepo.amount`

- theirs: `2`
- ours: `"2"`

### `BribeRepo.cost`

- theirs: `20000000000.0`
- ours: `20000000000`

### `BuildingRepo.bonus`

- theirs: `" $ Player Slots Unlocked"`
- ours: `""`

### `BuildingRepo.description`

- theirs: `"Using the new Star Talent (on the 2nd tab of Star Talents), you can collect samples ...`
- ours: `"Using the new Star Talent (on the 2nd tab of Star Talents), you can collect samples ...`

### `CardBonusRepo.bonus`

- theirs: `"+{_Base_HP"`
- ours: `"+{ Base HP"`

### `CardDropChanceRepo.dropChance`

- theirs: `0.0025`
- ours: `0.01`

### `CardRepo.category`

- theirs: `"Event"`
- ours: `"Yum Yum Desert"`

### `CardRepo.effect`

- theirs: `"+{% Base HP"`
- ours: `"+{%"`

### `CardRepo.order`

- theirs: `32`
- ours: `15`

### `CardSetBonusRepo.bonus`

- theirs: `"{%_EXP_if_below_Lv_50"`
- ours: `"{% EXP if below Lv 50"`

### `ChipRepo.requirements`

- theirs: `[{"item": "GalaxyB2", "quantity": 100000}, {"mealNo": "31", "quantity": 100}, {"quant...`
- ours: `[{"item": "GalaxyB2", "kind": "Item", "quantity": 100000}, {"item": "31", "kind": "Me...`

### `ColosseumRepo.waves`

- theirs: `[{"enemies": [{"baseScore": 665, "enemy": "mushP", "platform": 0, "qty": 8}]}, {"enem...`
- ours: `[[{"baseScore": 665, "monster": "mushP", "platform": 0, "quantity": 8}], [{"baseScore...`

### `CompanionRepo.bonus`

- theirs: `1`
- ours: `3`

### `CompanionRepo.desc`

- theirs: `"Not officially in the game and may never be"`
- ours: `"4x Summoning EXP gain"`

### `CompanionRepo.x1`

- theirs: `0`
- ours: `-13`

### `CompanionRepo.x3`

- theirs: `0`
- ours: `-3`

### `CompanionRepo.x5`

- theirs: `100`
- ours: `160`

### `CompassUpgradeRepo.x2`

- theirs: `0`
- ours: `562`

### `CompassUpgradeRepo.x3`

- theirs: `562`
- ours: `822`

### `CompassUpgradeRepo.x4`

- theirs: `822`
- ours: `0`

### `CompassUpgradeRepo.x5`

- theirs: `0`
- ours: `2`

### `CosmoUpgradeRepo.name`

- theirs: `"Monumental_Vibes"`
- ours: `"Monumental Vibes"`

### `CritterRepo.baseShinyRate`

- theirs: `0.05`
- ours: `5`

### `DetDropsRepo.sources`

- theirs: `[{"chance": 0, "quantity": 1, "source": "Crystal0"}, {"chance": 0, "quantity": 1, "so...`
- ours: `[{"chance": 0, "quantity": 1, "source": "Crystal0"}, {"chance": 0, "quantity": 1, "so...`

### `DreamUpgradeRepo.upgrade`

- theirs: `"1 all talent LVs, as long as they have a single point invested @   @ Total Bonus:  A...`
- ours: `"{1 all talent LVs, as long as they have a single point invested @   @ Total Bonus: {...`

### `DreamUpgradeRepo.x2`

- theirs: `-1`
- ours: `null`

### `DropTableRepo.drops`

- theirs: `[{"chance": 0, "item": "COIN", "quantity": 1, "questLink": "N/A"}, {"chance": 0.008, ...`
- ours: `[{"chance": 0, "item": "COIN", "kind": "Coin", "quantity": 1, "questLink": null}, {"c...`

### `EnemyNavRepo.next`

- theirs: `"Blank"`
- ours: `null`

### `EnemyRepo.details`

- theirs: `{"AFKtype": "Choppin", "Damages": [0, 1], "DeathFrame": 6, "DefFor0": 0.22, "Defence"...`
- ours: `{"afkType": "CHOPPIN", "damages": [0, 1], "deathFrame": 6, "defence": 70000, "expGive...`

### `EnemyRepo.drops`

- theirs: `{"drops": [{"chance": 0, "item": "COIN", "quantity": 0, "questLink": "N/A"}, {"chance...`
- ours: `{"displayName": "Alien Tree", "drops": [{"chance": 0, "item": "COIN", "kind": "Coin",...`

### `EnemyRepo.mapData`

- theirs: `{"enemy": "Bug2", "map": {"id": 67, "intName": "zDesertCavernA", "name": "Bandit Bob'...`
- ours: `{"displayName": "Butterflies", "enemy": "Bug2", "map": {"id": 67, "internalName": "zD...`

### `EnemyRepo.navigation`

- theirs: `{"crystalName": "Crystal1", "hasCard": true, "hasCrystal": true, "next": "Blank", "pr...`
- ours: `{"crystalName": "Crystal1", "displayName": "Bandit Bob", "hasCard": true, "hasCrystal...`

### `EnemyTableRepo.drops`

- theirs: `[{"chance": 0, "item": "COIN", "quantity": 0, "questLink": "N/A"}, {"chance": 1e-05, ...`
- ours: `[{"chance": 0, "item": "COIN", "kind": "Coin", "quantity": 0, "questLink": null}, {"c...`

### `FeatherRepo.x3`

- theirs: `-1`
- ours: `"Nah"`

### `GamingSuperbitsRepo.description`

- theirs: `"1.02x Artifact chance per Spelunk Discovery.          Total Bonus: x"`
- ours: `"1.02x Artifact chance per Spelunk Discovery.          Total Bonus: {x"`

### `GemShopRepo.cost`

- theirs: `-1`
- ours: `null`

### `GemShopRepo.section`

- theirs: `"Blank"`
- ours: `""`

### `InfiniteTerritoryRepo.enemies`

- theirs: `[{"colour": 0, "health": 50, "id": "shovelR", "size": 200}, {"colour": 0, "health": 5...`
- ours: `[{"colour": 0, "health": 50, "id": "shovelR", "size": 200}, {"colour": 0, "health": 5...`

### `ItemDetailRepo.Type`

- theirs: `"Amazing Item"`
- ours: `"Pet Token"`

### `ItemDetailRepo.displayName`

- theirs: `"Bronze Div Ring"`
- ours: `"Silver Div Ring"`

### `ItemRepo.recipe`

- theirs: `{"detailedRecipe": {"detRecipe": [{"indent": 0, "item": "NPCtoken28", "quantity": 1},...`
- ours: `{"components": [{"item": "NPCtoken28", "kind": "Item", "quantity": 1}, {"item": "NPCt...`

### `ItemRepo.sources`

- theirs: `{"questAss": [], "recipeFrom": [], "sources": [{"txtName": "Colosseum: Astro Silver C...`
- ours: `[{"chance": 0.5, "kind": "Drop", "name": "", "page": "", "quantity": 750, "reference"...`

### `JewelRepo.requirements`

- theirs: `[{"item": "Quest35", "quantity": 5}, {"mealNo": "3", "quantity": 2000}, {"quantity": ...`
- ours: `[{"item": "Quest35", "kind": "Item", "quantity": 5}, {"item": "3", "kind": "Meal", "q...`

### `LabBonusRepo.bonusOff`

- theirs: `1`
- ours: `0`

### `LabBonusRepo.bonusOn`

- theirs: `0`
- ours: `1`

### `LampWishRepo.desc`

- theirs: `"Infinite isn't a number, it's more of a concept... and conceptually my existence is ...`
- ours: `"Infinite is more of a concept... instead, I'll grant a #x bonus to Well and Harp res...`

### `MapDataRepo.map`

- theirs: `{"id": 0, "intName": "GrasslandaTown", "name": "Blunder Hills"}`
- ours: `{"id": 0, "internalName": "GrasslandaTown", "name": "Blunder Hills"}`

### `MapNameRepo.name`

- theirs: `"fillername"`
- ours: `"Ancient Fissure"`

### `NinjaItemRepo.x1`

- theirs: `null`
- ours: `"0"`

### `NinjaItemRepo.x2`

- theirs: `null`
- ours: `"0"`

### `NinjaItemRepo.x3`

- theirs: `null`
- ours: `"0"`

### `NpcRepo.dialogue`

- theirs: `[{"DialogueText": "---BANG!---", "Name": "", "NextIndex": 0, "Type": "NoQuest"}, {"Di...`
- ours: `[{"index": 0, "kind": "None", "levelRequirement": null, "levelType": null, "name": ""...`

### `NpcRepo.head`

- theirs: `{"location": "Bandit Bob's Hideout", "noQuest": 3, "notes": "[[Bandit Bob]] is found ...`
- ours: `{"birthWeight": 5.09, "kind": "", "location": "Bandit Bob's Hideout", "mothersMaidenN...`

### `NpcRepo.quests`

- theirs: `{"Bob's Brand New Bandana": {"ConsumeItems": true, "DialogueText": "But you gotta do ...`
- ours: `[{"consumeItems": true, "customRequirements": [], "difficulty": 3, "index": 7, "inter...`

### `PetRepo.shinyBonus`

- theirs: `{"bonusPerLvl": 3, "shinyBonusDesc": "+{% Faster Shiny Pet Lv Up Rate", "shinyIndex":...`
- ours: `{"description": "+{% Faster Shiny Mob Lv Up Rate", "index": 16, "perLevel": 3}`

### `PetStatRepo.x1`

- theirs: `-1`
- ours: `null`

### `PetUpgradeRepo.cost`

- theirs: `-1`
- ours: `null`

### `PostOfficeUpgradesRepo.maxLevel`

- theirs: `100000`
- ours: `100000.1`

### `QuestNameRepo.difficulty`

- theirs: `1`
- ours: `10`

### `RandoListRepo.elements`

- theirs: `["Royal_Guardian_v1.20;*The_newest_masterclass_is_here,_the_ROYAL_GUARDIAN!_Unlock_th...`
- ours: `["Royal_Guardian_v1.20", "*The_newest_masterclass_is_here,_the_ROYAL_GUARDIAN!_Unlock...`

### `RecipeRepo.detailedRecipe`

- theirs: `{"detRecipe": [{"indent": 0, "item": "NPCtoken28", "quantity": 1}, {"indent": 1, "ite...`
- ours: `{"steps": [{"indent": 0, "item": "NPCtoken28", "quantity": 1}, {"indent": 1, "item": ...`

### `RecipeRepo.levelReqToCraft`

- theirs: `90`
- ours: `80`

### `RecipeRepo.sellPrice`

- theirs: `6e+34`
- ours: `60000000000000001896764932096500000`

### `RecipeRepo.tab`

- theirs: `7`
- ours: `6`

### `RefineryCostRepo.cost`

- theirs: `[{"item": "Grasslands1", "quantity": 10}, {"item": "Copper", "quantity": 5}]`
- ours: `[{"item": "Grasslands1", "kind": "Item", "quantity": 10}, {"item": "Copper", "kind": ...`

### `ShrineRepo.desc`

- theirs: `"Boosts Drop Rate of players on this map by +%. @ AFK Time to next Lv: @"`
- ours: `"Boosts Drop Rate of players on this map by +{%. @ AFK Time to next Lv: @ }"`

### `SigilRepo.name`

- theirs: `"Loot Pile"`
- ours: `"LOOT PILE"`

### `SourceRepo.sources`

- theirs: `[{"txtName": "Colosseum: Astro Silver Chest(W4)", "wikiName": "[[Colosseum/Astro#Silv...`
- ours: `[{"chance": 0.5, "kind": "Drop", "name": "", "page": "", "quantity": 750, "reference"...`

### `SpecificItemRepo.Type`

- theirs: `"Amazing Item"`
- ours: `"Pet Token"`

### `SpecificItemRepo.cardData`

- theirs: `{"bonus": 12, "cardID": "A0", "category": "Blunder Hills", "effect": "+{ Base HP", "o...`
- ours: `{"category": "Blunder Hills", "displayName": "Green Mushroom Card", "effect": "+{ Bas...`

### `SpecificItemRepo.description`

- theirs: `"Hold down on this candle to see the 5th Birthday Lucky Pet winners list! There's a n...`
- ours: `"Hold down on this candle to see the Lucky Pet winners list! Who knows, maybe you'll ...`

### `SpecificItemRepo.displayName`

- theirs: `"Magma Geode Card"`
- ours: `"Crystal Capybara Card"`

### `SpecificItemRepo.dropChance`

- theirs: `0.0025`
- ours: `0.01`

### `SpecificItemRepo.fishingToolkit`

- theirs: `{"depth1": 0, "depth2": 3, "depth3": 5, "depth4": 0, "fishingExp": 0, "fishingPower":...`
- ours: `{"depth1": 0, "depth2": 3, "depth3": 5, "depth4": 0, "displayName": "Copper Twine", "...`

### `SpecificItemRepo.stampData`

- theirs: `{"cCostExp": 1.2, "effect": "BaseDmg", "function": "add", "i10": 0, "i12": 3, "mCostE...`
- ours: `{"coinCostExponent": 1.2, "effect": "BaseDmg", "function": "add", "i10": 0, "i12": 3,...`

### `SubTableRepo.sources`

- theirs: `[{"chance": 0.0024, "name": "Crystal0", "quantity": 1}, {"chance": 1.2e-05, "name": "...`
- ours: `[{"chance": 0.0024, "name": "Crystal0", "quantity": 1}, {"chance": 1.2e-05, "name": "...`

### `SushiStationUpgradeRepo.maxLevel`

- theirs: `9999`
- ours: `1`

### `TaskDescriptionRepo.description`

- theirs: `"Collect a total of { Traps. +2% shiny chance each time you complete this! "`
- ours: `"Collect a total of { Traps. +2% shiny chance each time you complete this!"`

### `TerritoryFightRepo.enemies`

- theirs: `[{"colour": 0, "health": 50, "id": "shovelR", "size": 200}, {"colour": 0, "health": 5...`
- ours: `[{"colour": 0, "health": 50, "id": "shovelR", "size": 200}, {"colour": 0, "health": 5...`

### `UpgradeVaultRepo.name`

- theirs: `"Bullseye \u88fd"`
- ours: `"Bullseye"`

### `UpgradeVaultRepo.x2`

- theirs: `"0"`
- ours: `0`

### `UsesRepo.uses`

- theirs: `[{"amount": 90000, "key": "EquipmentSword4", "name": "Slimsharp Fin Recipe", "repoSou...`
- ours: `[{"key": "EquipmentSword4", "quantity": 90000, "repository": "RecipeRepo"}, {"key": "...`

### `WeeklyShopRepo.name`

- theirs: `"Pink_Headband"`
- ours: `"Pink Headband"`

### `WeeklyTaskRepo.requirement`

- theirs: `"Max HP of"`
- ours: `"Max HP of {"`

## Fields of theirs with no counterpart in our rows

99 of them. A field here is either a rename the value match could not see, a column that moved to another repository, or a real loss -- and which it is is declared, not guessed.

- `AchievementRepo.desc`
- `ArcadeBonusRepo.barType`
- `BigFishBonusRepo.filler`
- `BuildingRepo.lvlUpReq`
- `CompanionRepo.bonus2`
- `CompanionRepo.desc2`
- `CompanionRepo.x6`
- `CompanionRepo.x7`
- `CompassUpgradeRepo.upgradeType`
- `CompassUpgradeRepo.x6`
- `CosmoUpgradeRepo.cosmoType`
- `CosmoUpgradeRepo.desc`
- `CosmoUpgradeRepo.maxEnhance`
- `CosmoUpgradeRepo.zero`
- `CritterRepo.location`
- `CritterRepo.shiny`
- `EnemyRepo.bossData`
- `FountainUpgradeRepo.marbleizeEligible`
- `GemShopRepo.desc`
- `GemShopRepo.itemDisplayName`
- `GrimoireUpgradeRepo.tooltip_text`
- `HoleBuildingRepo.costCalcType`
- `HoleBuildingRepo.costType`
- `IslandInfoRepo.cloudsUnlocked`
- `ItemDetailRepo.AGI`
- `ItemDetailRepo.Amount`
- `ItemDetailRepo.Class`
- `ItemDetailRepo.Cooldown`
- `ItemDetailRepo.Defence`
- `ItemDetailRepo.Effect`
- `ItemDetailRepo.LUK`
- `ItemDetailRepo.Reach`
- `ItemDetailRepo.STR`
- `ItemDetailRepo.Speed`
- `ItemDetailRepo.Trigger`
- `ItemDetailRepo.UQ1txt`
- `ItemDetailRepo.UQ1val`
- `ItemDetailRepo.UQ2txt`
- `ItemDetailRepo.UQ2val`
- `ItemDetailRepo.Upgrade_Slots_Left`
- `ItemDetailRepo.WIS`
- `ItemDetailRepo.Weapon_Power`
- `ItemDetailRepo.desc_line1`
- `ItemDetailRepo.desc_line2`
- `ItemDetailRepo.desc_line3`
- `ItemDetailRepo.desc_line4`
- `ItemDetailRepo.desc_line5`
- `ItemDetailRepo.desc_line6`
- `ItemDetailRepo.desc_line7`
- `ItemDetailRepo.desc_line8`
- `ItemDetailRepo.lvReqToEquip`
- `ItemRepo.anvilProduction`
- `ItemRepo.detDrops`
- `ItemRepo.item`
- `ItemRepo.itemSet`
- `ItemRepo.notes`
- `ItemRepo.slabSort`
- `ItemRepo.vendors`
- `ItemSetRepo.set`
- `JadeUpgradeRepo.filler1`
- `JadeUpgradeRepo.filler2`
- `NinjaItemRepo.bonus`
- `NinjaItemRepo.desc`
- `NinjaItemRepo.filler`
- `NinjaItemRepo.itemId`
- `NinjaItemRepo.itemType`
- `NinjaUpgradeRepo.bonusPerLvl`
- `PetRepo.gene`
- `PetRepo.stats`
- `PostOfficeRepo.coinRewards`
- `RecipeRepo.recipe`
- `RecipeRepo.recipeFrom`
- `SlabItemSortRepo.item`
- `SourceRepo.questAss`
- `SourceRepo.recipeFrom`
- `SpecificItemRepo.lvReqToCraft`
- `SpecificItemRepo.lvReqToEquip`
- `SpecificItemRepo.miscUp1`
- `SpecificItemRepo.trapBoxData`
- `SummonUpgradeRepo.filler`
- `SushiStationUpgradeRepo.bonusPerLevel`
- `SushiStationUpgradeRepo.index`
- `TaskDescriptionRepo.descLine2`
- `TaskDescriptionRepo.extraStr`
- `TaskShopDescRepo.meritCost`
- `TaskShopDescRepo.text1`
- `TaskShopDescRepo.text2`
- `TaskUnlocksRepo.unlocks`
- `TerritoryFightRepo.filler1`
- `TerritoryFightRepo.filler2`
- `TerritoryFightRepo.filler3`
- `TesseractUpgradeRepo.tooltip_text`
- `TomeRepo.desc`
- `UpgradeVaultRepo.tooltip_text`
- `UsesRepo.type`
- `UsesRepo.typeGen`
- `VendorRepo.area`
- `VendorRepo.items`
- `WeeklyBossRepo.possibleTasks`

## Fields renamed, values intact

131 of them, found by the values rather than by the names, so a consumer codemods an identifier and nothing else. `levelled` means the column also carries a difference this project made on purpose -- a number the game wrote as a string, or a sentinel standing in for a blank -- and is listed here rather than as a change because the column is the same column.

| Repository | Theirs | Ours | Match |
| --- | --- | --- | --- |
| `AchievementRepo` | `qty` | `quantity` | same values |
| `ActiveTalentRepo` | `AFKactivity` | `afkActivity` | same values |
| `ActiveTalentRepo` | `AFKrange` | `afkRange` | same values |
| `ActiveTalentRepo` | `AFKtype` | `afkType` | same values |
| `ActiveTalentRepo` | `D` | `d` | same values |
| `ActiveTalentRepo` | `K` | `k` | same values |
| `AnvilRepo` | `levelReq` | `levelRequirement` | same values |
| `AnvilRepo` | `no` | `slot` | same values |
| `ArenaBonusRepo` | `desc` | `description` | levelled |
| `BellActionRepo` | `actionType` | `name` | same values |
| `BigFishBonusRepo` | `desc` | `description` | same values |
| `BuildingRepo` | `bonusInc` | `bonusIncrement` | same values |
| `BuildingRepo` | `costInc` | `costIncrement` | same values |
| `BuildingRepo` | `maxLvl` | `maxLevel` | same values |
| `ButtonTaskRepo` | `baseRequirement` | `target` | same values |
| `ButtonTaskRepo` | `cycleIndexes` | `cycles` | same values |
| `ButtonTaskRepo` | `scalingValue` | `scalingRate` | same values |
| `CardRepo` | `bonus` | `x2` | same values |
| `CardRepo` | `cardID` | `id` | same values |
| `CardRepo` | `perTier` | `x1` | levelled |
| `ChipRepo` | `baseVal` | `baseValue` | same values |
| `ColosseumRepo` | `bronzeScore` | `reward1` | same values |
| `ColosseumRepo` | `bronzeX` | `x10` | same values |
| `ColosseumRepo` | `colMap` | `x3` | same values |
| `ColosseumRepo` | `goldNode` | `x9` | same values |
| `ColosseumRepo` | `goldScore` | `reward3` | same values |
| `ColosseumRepo` | `goldX` | `x12` | same values |
| `ColosseumRepo` | `infoX` | `x5` | same values |
| `ColosseumRepo` | `infoY` | `x6` | same values |
| `ColosseumRepo` | `keyCost` | `x4` | same values |
| `ColosseumRepo` | `map` | `x1` | same values |
| `ColosseumRepo` | `node` | `x2` | same values |
| `ColosseumRepo` | `silverScore` | `reward2` | same values |
| `ColosseumRepo` | `silverX` | `x11` | same values |
| `CompassUpgradeRepo` | `costMult` | `costScaling` | same values |
| `CosmoUpgradeRepo` | `perLvl` | `bonusPerLevel` | same values |
| `CritterRepo` | `effForBonus` | `efficiencyForBonus` | same values |
| `DropTableRepo` | `subTable` | `name` | same values |
| `EmperorBonusRepo` | `bonusId` | `id` | same values |
| `EmperorBonusRepo` | `bonusName` | `bonus` | same values |
| `EmperorBonusRepo` | `bonusValue` | `value` | same values |
| `EmperorBonusRepo` | `levelMappings` | `awardedAt` | same values |
| `FishPoolRepo` | `damageDelt` | `damageDealt` | same values |
| `FishPoolRepo` | `efficiency` | `efficiencyRequired` | same values |
| `FountainUpgradeRepo` | `costCurrencyIndex` | `currency` | same values |
| `FountainUpgradeRepo` | `prerequisiteIndex` | `unlockedBy` | same values |
| `FountainUpgradeRepo` | `uiPosition` | `x1` | same values |
| `GemShopRepo` | `name` | `item` | same values |
| `GemShopRepo` | `no` | `x1` | same values |
| `GemShopRepo` | `mtxName` | `shopName` | levelled |
| `GrimoireUpgradeRepo` | `base_cost` | `baseCost` | same values |
| `GrimoireUpgradeRepo` | `max_level` | `maxLevel` | same values |
| `GrimoireUpgradeRepo` | `scaling_factor` | `costScaling` | same values |
| `GrimoireUpgradeRepo` | `unlock_req` | `unlockRequirement` | same values |
| `HarpNotesRepo` | `noteId` | `index` | same values |
| `HarpNotesRepo` | `noteName` | `name` | same values |
| `HoleBuildingRepo` | `desc` | `description` | same values |
| `HoleBuildingRepo` | `order` | `displayOrder` | same values |
| `HoleBuildingRepo` | `squareImageType` | `x1` | same values |
| `HoleBuildingRepo` | `baseCost` | `maxLevel` | levelled |
| `IslandInfoRepo` | `artifactsPerIsland` | `artifacts` | same values |
| `IslandInfoRepo` | `unlockQty` | `unlockQuantity` | same values |
| `IslandInfoRepo` | `xYPointer` | `position` | same values |
| `ItemDetailRepo` | `internalID` | `internalName` | same values |
| `ItemDetailRepo` | `lvReqToCraft` | `levelReqToCraft` | levelled |
| `LabBonusRepo` | `no` | `number` | same values |
| `MapNameRepo` | `intName` | `internalName` | same values |
| `MarketInfoRepo` | `bonusPerLvl` | `bonusPerLevel` | same values |
| `MarketInfoRepo` | `maxLvl` | `maxLevel` | same values |
| `NinjaItemRepo` | `internalId` | `internalName` | same values |
| `NinjaItemRepo` | `itemTypeId` | `kind` | same values |
| `OrionUpgradeRepo` | `desc` | `description` | same values |
| `PoppyUpgradeRepo` | `desc` | `description` | same values |
| `RecipeRepo` | `intID` | `internalName` | same values |
| `RecipeRepo` | `no` | `craftNumber` | same values |
| `ResearchGridBonusRepo` | `bonusPerLevel` | `x2` | same values |
| `ResearchGridBonusRepo` | `description` | `bonus` | same values |
| `ResearchGridBonusRepo` | `index` | `square` | same values |
| `ResearchGridBonusRepo` | `maxLevel` | `x1` | same values |
| `SeedInfoRepo` | `lvlReq` | `levelReq` | same values |
| `SpecificItemRepo` | `AGI` | `agility` | same values |
| `SpecificItemRepo` | `Class` | `itemClass` | same values |
| `SpecificItemRepo` | `Defence` | `defence` | same values |
| `SpecificItemRepo` | `ID` | `itemId` | same values |
| `SpecificItemRepo` | `LUK` | `luck` | same values |
| `SpecificItemRepo` | `Reach` | `reach` | same values |
| `SpecificItemRepo` | `STR` | `strength` | same values |
| `SpecificItemRepo` | `Skill` | `skill` | same values |
| `SpecificItemRepo` | `Skill_Power` | `skillPower` | same values |
| `SpecificItemRepo` | `Speed` | `speed` | same values |
| `SpecificItemRepo` | `Upgrade_Slots_Left` | `upgradeSlotsLeft` | same values |
| `SpecificItemRepo` | `WIS` | `wisdom` | same values |
| `SpecificItemRepo` | `Weapon_Power` | `weaponPower` | same values |
| `SpecificItemRepo` | `miscUp2` | `misc2` | levelled |
| `SummonUnitRepo` | `colRadius` | `collisionRadius` | same values |
| `SummonUnitRepo` | `maxQty` | `maxQuantity` | same values |
| `SummonUnitRepo` | `qtyText` | `quantityText` | same values |
| `SummonUpgradeRepo` | `bonusQty` | `bonusQuantity` | same values |
| `SummonUpgradeRepo` | `maxLvl` | `maxLevel` | same values |
| `SushiRepo` | `knowledgeBonusBase` | `knowledgeBase` | levelled |
| `SushiRepo` | `knowledgeBonusCategory` | `knowledgeLabel` | levelled |
| `SushiStationUpgradeRepo` | `costExponent` | `costScaling` | same values |
| `SushiStationUpgradeRepo` | `costMultiplier` | `x1` | same values |
| `TaskDescriptionRepo` | `number1` | `x2` | same values |
| `TaskDescriptionRepo` | `numbers` | `thresholds` | levelled |
| `TaskShopDescRepo` | `bonusPerLevel` | `x7` | same values |
| `TaskShopDescRepo` | `descLine1` | `description1` | same values |
| `TaskShopDescRepo` | `descLine2` | `description2` | same values |
| `TaskShopDescRepo` | `extraStr` | `x6` | same values |
| `TaskShopDescRepo` | `icon` | `reward` | same values |
| `TaskShopDescRepo` | `totalLevels` | `x4` | same values |
| `TerritoryFightRepo` | `img` | `image` | same values |
| `TesseractUpgradeRepo` | `base_cost` | `baseCost` | same values |
| `TesseractUpgradeRepo` | `max_level` | `maxLevel` | same values |
| `TesseractUpgradeRepo` | `scaling_factor` | `costScaling` | same values |
| `TesseractUpgradeRepo` | `unlock_req` | `unlockRequirement` | same values |
| `TomeRepo` | `keyQty` | `keyQuantity` | same values |
| `TomeRepo` | `scalingType` | `scaling` | same values |
| `TomeRepo` | `totalVal` | `totalValue` | same values |
| `TomeRepo` | `uiPositionIndex` | `uiPosition` | same values |
| `UpgradeVaultRepo` | `description_line1` | `description` | same values |
| `UpgradeVaultRepo` | `description_line2` | `description2` | same values |
| `UpgradeVaultRepo` | `max_level` | `maxLevel` | same values |
| `UpgradeVaultRepo` | `scaling_factor` | `costScaling` | same values |
| `UpgradeVaultRepo` | `unlock_req` | `unlockRequirement` | same values |
| `UpgradeVaultRepo` | `base_cost` | `baseCost` | levelled |
| `WeeklyActionRepo` | `desc` | `description` | same values |
| `WeeklyBossRepo` | `healthMult` | `healthMultiplier` | same values |
| `WeeklyBossRepo` | `xOff` | `xOffset` | same values |
| `WeeklyShopRepo` | `intName` | `internalName` | same values |
| `WeeklyShopRepo` | `desc` | `description` | levelled |

## Value matches too repetitive to trust

19 of them. A column of two distinct values matches every other column of two distinct values, so these are not published as renames -- they are the honest edge of the measurement, and some of them are real. Each is counted as a field with no counterpart above only if nothing else claimed it.

| Repository | Theirs | Ours | Distinct values |
| --- | --- | --- | ---: |
| `ButtonTaskRepo` | `scalingType` | `scaling` | 3 |
| `ButtonTaskRepo` | `x4` | `x1` | 2 |
| `ColosseumRepo` | `bronzeNode` | `x7` | 2 |
| `ColosseumRepo` | `silverNode` | `x8` | 2 |
| `FountainUpgradeRepo` | `waterIndex` | `group` | 3 |
| `GemShopRepo` | `qty` | `quantity` | 2 |
| `GrimoireUpgradeRepo` | `has_tooltip` | `hasTooltip` | 2 |
| `JadeUpgradeRepo` | `costA` | `cost` | 1 |
| `JadeUpgradeRepo` | `costB` | `costMultiplier` | 1 |
| `JewelRepo` | `range` | `reach` | 3 |
| `LabBonusRepo` | `range` | `reach` | 1 |
| `SummonUnitRepo` | `minQty` | `minQuantity` | 1 |
| `SummonUpgradeRepo` | `summonLvlReq` | `summonLevelReq` | 1 |
| `TaskShopDescRepo` | `number1` | `x1` | 2 |
| `TaskShopDescRepo` | `number2` | `x2` | 3 |
| `TaskShopDescRepo` | `number3` | `x3` | 3 |
| `TesseractUpgradeRepo` | `has_tooltip` | `hasTooltip` | 2 |
| `UpgradeVaultRepo` | `has_tooltip` | `hasTooltip` | 2 |
| `WeeklyShopRepo` | `itemType` | `x1` | 2 |

## How the rows were paired

By the key each side declares its rows with, never by position. Where that is unavailable the pairing is named below rather than assumed: `position` pairs the *n*th row of each and is only reached when the two are the same length, and `none` means the two repositories do not hold the same thing -- a structural difference, not a missing field.

| Repository | Pairing | Rows |
| --- | --- | ---: |
| `BubbleRepo` | none | 0 |
| `TalentTreeRepo` | none | 0 |
| `VendorRepo` | position | 9 |

## Interfaces where one field left and one arrived

The same type, in the same interface. Two unrelated changes look identical, so this is a place to look rather than a finding; the value comparison above settles which of them are renames.

| Interface | Theirs | Ours | Type |
| --- | --- | --- | --- |
| `BellActionModel` | `actionType` | `name` | `string` |
| `ChipModel` | `baseVal` | `baseValue` | `number` |
| `DropTableModel` | `subTable` | `name` | `string` |
| `JewelModel` | `range` | `reach` | `number` |
| `MapNameModel` | `intName` | `internalName` | `string` |
| `SeedInfoModel` | `lvlReq` | `levelReq` | `number` |
| `StampItemModel` | `ID` | `itemId` | `number` |
| `WeeklyActionModel` | `desc` | `description` | `string` |

## Repositories

117 in both.

**Only ours (51)**

`AccountWideQuestRepo`, `ArcadeRewardRepo`, `ArmoryUpgradeRepo`, `AssetRepo`, `BehaviourRepo`, `CarryCapacityRepo`, `ChapterRepo`, `ConstellationRepo`, `DeathNoteRepo`, `DiscoveryRepo`, `DungeonEnemyRepo`, `DungeonEnhancementRepo`, `DungeonItemRepo`, `DungeonPassiveRepo`, `DungeonTraitRepo`, `EquipmentSetRepo`, `EtcBonusRepo`, `ExoticMarketRepo`, `GameAttributeRepo`, `GameClassRepo`, `GuildIconRepo`, `GuildTaskRepo`, `ItemEquipNoteRepo`, `LegendTalentRepo`, `MainQuestRepo`, `MapLayoutRepo`, `MapSceneRepo`, `MineheadUpgradeRepo`, `MonsterRepo`, `NpcHeadRepo`, `ObolRarityRepo`, `ObolShapeRepo`, `OccurrenceRepo`, `OrbletMarketRepo`, `RiftBonusRepo`, `RiftMonsterRepo`, `RiftTaskRepo`, `RoyalResourceRepo`, `SkillRepo`, `StampBonusIndexRepo`, `StarSignRepo`, `SteamAchieveRepo`, `SteamAchievementRepo`, `TalentEnhancementRepo`, `TalentRepo`, `TitanRepo`, `TowerTraitRepo`, `TunnelRepo`, `UpgradeRepo`, `VialRepo`, `WorshipRepo`

**Only theirs (44)**

`AmplifierStoneRepo`, `BellImprovementRepo`, `BubbaCharismaBonusRepo`, `BubbaGiftRepo`, `BubbaMegafleshRepo`, `ButtonBonusRepo`, `ClamworksBonusRepo`, `ConstellationsRepo`, `CourtCaseRepo`, `CustomSourceRepo`, `DancingCoralBonusRepo`, `DungEnemyRepo`, `DungEnhanceRepo`, `DungItemRepo`, `DungPassivesRepo`, `DungTraitRepo`, `EctBonusRepo`, `EnemyDetailsRepo`, `EquipmentSetsRepo`, `EventShopBonusRepo`, `FountainCurrencyRepo`, `GambitBonusRepo`, `HarpStringsRepo`, `HoleJarBonusRepo`, `HoleJarRepo`, `LegendTalentsRepo`, `MeasurementRepo`, `MeritocratyBonusRepo`, `MonumentRepo`, `OrionMegafeatherRepo`, `PoppyMegafishRepo`, `SedimentRepo`, `SpelunkingChapterRepo`, `SpelunkingDiscoveryRepo`, `SpelunkingElixirRepo`, `SpelunkingTunnelRepo`, `SpelunkingUpgradeRepo`, `StarSignsRepo`, `StudyRepo`, `SummonEnemyBonusRepo`, `SummonEnemyRepo`, `TalentNameRepo`, `TomeEpilogueBonusRepo`, `VoteBonusRepo`

## Interfaces

147 in both.

**Only ours (68)**

`AccountWideQuestModel`, `ArcadeRewardModel`, `AssetModel`, `AttributeEntryModel`, `BehaviourBlockModel`, `BehaviourEventModel`, `BehaviourModel`, `BehaviourSettingModel`, `CardModel`, `CarryCapacityBagModel`, `ColosseumEnemyModel`, `CustomRequirementModel`, `DeathNoteMobModel`, `DetailedComponentModel`, `DungeonEnemyModel`, `DungeonEnhancementModel`, `DungeonItemModel`, `DungeonPassiveModel`, `DungeonPassiveSetModel`, `DungeonTraitSetModel`, `EquipmentSetModel`, `ExoticMarketUpgradeModel`, `FishPoolEntryModel`, `FishingToolkitItemModel`, `FoodItemModel`, `GameAttributeModel`, `GameClassModel`, `GuildIconModel`, `GuildTaskModel`, `ItemDetailModel`, `ItemEquipNoteModel`, `ItemSourcesModel`, `ItemUsesModel`, `MainQuestLineModel`, `MapLayerModel`, `MapLayoutModel`, `MapRegionModel`, `MapSceneModel`, `MapTransitionModel`, `MonsterModel`, `NamedIndexModel`, `NpcPlaceModel`, `OccurrenceModel`, `OrbletMarketUpgradeModel`, `OwlUpgradeModel`, `PlacedActorModel`, `PostOfficeBoxModel`, `PostOfficeExtraModel`, `PostOfficePartModel`, `RiftBonusModel`, `RiftMonsterModel`, `RiftTaskModel`, `RoyalResourceModel`, `SkillModel`, `SlabItemModel`, `StampBonusIndexModel`, `SteamAchieveRowModel`, `SteamAchievementModel`, `SubTableSourceModel`, `TalentEnhancementModel`, `TaskShopEntryModel`, `TieredUpgradeModel`, `TitanModel`, `TowerTraitModel`, `VaultUpgradeModel`, `VendorStockModel`, `VialModel`, `WorshipTotemModel`

**Only theirs (110)**

`ACItemModel`, `AmplifierStoneModel`, `BaseNinjaItemModel`, `BellImprovementModel`, `BonusItemModel`, `BubbaCharismaBonusModel`, `BubbaGiftModel`, `BubbaMegafleshModel`, `BuildModel`, `BuildTabModel`, `BuildTalentModel`, `ButtonBonusModel`, `CardDataModel`, `CardDropModel`, `CaseOutcomeModel`, `CauldronModel`, `ClamworksBonusModel`, `ClickerMegarewardModel`, `ClickerUpgradeModel`, `CoinDropModel`, `CoinRewardModel`, `ColEnemyModel`, `ColWaveModel`, `CollectionModelModel`, `CommonItemModel`, `ComponentBaseModel`, `ConsumableItemModel`, `CourtCaseModel`, `CropComponentModel`, `CustomQuestModel`, `CustomReqModel`, `DancingCoralBonusModel`, `DetRecipeComponentModel`, `DungEnemyModel`, `DungEnhanceModel`, `DungItemModel`, `DungPassiveModel`, `DungPassivesModel`, `DungSetModel`, `DungTraitModel`, `EctBonusModel`, `EnemyDetailsModel`, `EquipItemModel`, `EquipmentSetsModel`, `EventShopBonusModel`, `ExpRewardModel`, `FishPoolModel`, `FishingTKItemModel`, `FountainCurrencyModel`, `GambitBonusModel`, `GrimoireUpgradeModel`, `HarpStringModel`, `HoleJarBonusModel`, `HoleJarModel`, `ItemDropModel`, `ItemQuestModel`, `ItemRequirementModel`, `ItemVendorsModel`, `JadeComponentModel`, `LiquidComponentModel`, `MealComponentModel`, `MeasurementModel`, `MeasurementTypeModel`, `MeritocratyBonusModel`, `MiscUpgradeModel`, `MonumentBonusModel`, `MonumentModel`, `MonumentUnlockModel`, `NinjaPristineCharmModel`, `NinjaSymbolModel`, `NinjaTrinketModel`, `NinjaWeaponModel`, `NoteModel`, `NpcNoteModel`, `OrionMegafeatherModel`, `OrionUpgradeModel`, `PartModel`, `PoppyMegafishModel`, `PoppyUpgradeModel`, `PostOfficeUpgradesModel`, `QtylessComponentModel`, `QuestItemModel`, `RecipeDropModel`, `RecipeRewardModel`, `SailTreasureComponentModel`, `SedimentModel`, `SlabItemSortModel`, `SoulComponentModel`, `SourcesModel`, `SpelunkingElixirModel`, `SpiceComponentModel`, `StatItemModel`, `StorageOrdersModel`, `StudyModel`, `SubTableDropModel`, `SubTablesModel`, `SummonComponentModel`, `SummonEnemyBonusModel`, `SummonEnemyModel`, `TalentDropModel`, `TalentNameModel`, `TalentRewardModel`, `TaskShopDescModel`, `TesseractUpgradeModel`, `TomeEpilogueBonusModel`, `UpgradeVaultItemModel`, `UpgradeVaultModel`, `UsesModel`, `VendorsModel`, `VoteBonusModel`

## Enums

7 in both.

**Only ours (6)**

`AssetKindEnum`, `ComponentKindEnum`, `DropKindEnum`, `NamedByEnum`, `PlacementEvidenceEnum`, `SourceKindEnum`

**Only theirs (11)**

`AFKTypeEnum`, `CaseOutcomeTypeEnum`, `CosmoTypeEnum`, `CourtCheckTypeEnum`, `EnemyTypeEnum`, `NinjaItemTypeEnum`, `PoolTypeEnum`, `QuestTypeEnum`, `RandoListDescriptionsEnum`, `SedimentTypeEnum`, `TomeScalingEnum`

## Interfaces whose fields moved

100 of them.

### `AchievementModel`

- only ours: `quantity`, `description`
- only theirs: `qty`, `desc`

### `ActiveTalentModel`

- only ours: `k`, `d`, `afkRange`, `afkType`, `afkActivity`
- only theirs: `K`, `D`, `AFKrange`, `AFKtype`, `AFKactivity`

### `AnvilProduceModel`

- only ours: `levelRequirement`, `slot`, `displayName`
- only theirs: `no`, `levelReq`

### `ArcadeBonusModel`

- only theirs: `barType`

### `ArenaBonusModel`

- only ours: `rank`, `description`
- only theirs: `desc`

### `ArmourItemModel`

- only ours: `levelReqToCraft`, `levelReqToEquip`, `itemClass`, `weaponPower`, `strength`, `agility`, `wisdom`, `luck`, `defence`, `misc1`, `misc2`, `upgradeSlotsLeft`, `skill`, `skillPower`
- only theirs: `Skill`, `Skill_Power`, `lvReqToCraft`, `lvReqToEquip`, `Class`, `Weapon_Power`, `STR`, `AGI`, `WIS`, `LUK`, `Defence`, `miscUp1`, `miscUp2`, `Upgrade_Slots_Left`

### `BellActionModel`

- only ours: `name`
- only theirs: `actionType`

### `BellBonusModel`

- `value`: `string` -> `number`

### `BigFishBonusModel`

- only ours: `description`
- only theirs: `desc`, `filler`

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

### `ButtonTaskModel`

- only ours: `target`, `scaling`, `scalingRate`, `x1`, `cycles`
- only theirs: `baseRequirement`, `scalingType`, `scalingValue`, `x4`, `cycleIndexes`

### `CardDropChanceModel`

- only ours: `displayName`

### `CardItemModel`

- `cardData`: `CardDataModel` -> `CardModel`

### `CardSetModel`

- only ours: `name`

### `ChapterBonusModel`

- only ours: `name`, `scaling`, `x6`
- only theirs: `bonus`, `func`, `requiredPages`

### `ChipModel`

- only ours: `baseValue`
- only theirs: `baseVal`
- `requirements`: `ComponentBaseModel[]` -> `ComponentModel[]`

### `ColosseumModel`

- only ours: `x1`, `x2`, `x3`, `x4`, `x5`, `x6`, `reward1`, `reward2`, `reward3`, `x7`, `x8`, `x9`, `x10`, `x11`, `x12`
- only theirs: `map`, `node`, `colMap`, `keyCost`, `infoX`, `infoY`, `bronzeScore`, `silverScore`, `goldScore`, `bronzeNode`, `silverNode`, `goldNode`, `bronzeX`, `silverX`, `goldX`
- `waves`: `ColWaveModel[]` -> `ColosseumEnemyModel[][]`

### `CompanionModel`

- only ours: `displayName`
- only theirs: `x6`, `x7`, `desc2`, `bonus2`

### `CompassUpgradeModel`

- only ours: `costScaling`, `x1`, `group`
- only theirs: `costMult`, `x6`, `upgradeType`

### `ComponentModel`

- only ours: `kind`

### `ConstellationModel`

- only ours: `mapIndex`, `x1`, `x2`, `x3`, `kind`
- only theirs: `area`, `num1`, `num2`, `num3`, `type`

### `CosmoUpgradeModel`

- only ours: `group`, `index`, `bonusPerLevel`, `description`
- only theirs: `perLvl`, `zero`, `desc`, `cosmoType`, `maxEnhance`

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

### `EmperorBonusModel`

- only ours: `id`, `bonus`, `value`, `awardedAt`
- only theirs: `bonusId`, `bonusName`, `bonusValue`, `levelMappings`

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

### `FountainUpgradeModel`

- only ours: `group`, `unlockedBy`, `x1`, `currency`
- only theirs: `waterIndex`, `prerequisiteIndex`, `uiPosition`, `costCurrencyIndex`, `marbleizeEligible`

### `GemShopItemModel`

- only ours: `item`, `shopName`, `description`, `x1`, `quantity`
- only theirs: `name`, `mtxName`, `itemDisplayName`, `desc`, `no`, `qty`

### `HarpNoteModel`

- only ours: `index`, `name`
- only theirs: `noteId`, `noteName`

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

- only ours: `kind`, `birthWeight`, `starSign`, `mothersMaidenName`, `rolled`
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

### `ResearchGridBonusModel`

- only ours: `square`, `x1`, `x2`, `bonus`
- only theirs: `index`, `maxLevel`, `bonusPerLevel`, `description`

### `SaltLickModel`

- only ours: `displayName`

### `SeedInfoModel`

- only ours: `levelReq`
- only theirs: `lvlReq`

### `ShinyBonusModel`

- only ours: `index`, `description`, `perLevel`
- only theirs: `shinyIndex`, `shinyBonusDesc`, `bonusPerLvl`

### `SkullItemModel`

- only ours: `levelReqToCraft`, `levelReqToEquip`, `itemClass`, `weaponPower`, `strength`, `agility`, `wisdom`, `luck`, `defence`, `misc1`, `misc2`, `upgradeSlotsLeft`, `skill`, `skillPower`, `speed`
- only theirs: `Skill`, `Skill_Power`, `Speed`, `lvReqToCraft`, `lvReqToEquip`, `Class`, `Weapon_Power`, `STR`, `AGI`, `WIS`, `LUK`, `Defence`, `miscUp1`, `miscUp2`, `Upgrade_Slots_Left`

### `SourceModel`

- only ours: `kind`, `reference`, `name`, `page`, `quantity`, `chance`
- only theirs: `wikiName`, `txtName`

### `SpelunkingChapterModel`

- only ours: `index`

### `SpelunkingDiscoveryModel`

- only ours: `tunnel`, `chance`, `value`
- only theirs: `tunnelIndex`, `x6`, `x7`

### `SpelunkingTunnelModel`

- `discoveries`: `SpelunkingDiscoveryModel[]` -> `string[]`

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

### `SushiModel`

- only ours: `knowledgeCategory`, `knowledgeLabel`, `knowledgeBase`
- only theirs: `knowledgeBonusCategory`, `knowledgeBonusBase`

### `SushiStationUpgradeModel`

- only ours: `baseCost`, `costScaling`, `x1`
- only theirs: `index`, `costExponent`, `bonusPerLevel`, `costMultiplier`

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
- only theirs: `keyQty`, `scalingType`, `totalVal`, `desc`, `uiPositionIndex`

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

