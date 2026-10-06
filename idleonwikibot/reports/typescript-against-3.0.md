# The TypeScript export, against the 3.0 bot's

**4.0, 1.20d** against **3.0**. Written by `core.tools.port.ts_changelog`; do not hand-edit.

- Source read: `..\idleon-efficiency-main\data\domain`, newest file **2026-08-27**.
- Our export: **1.20d**.

There are three 3.0-side trees on disk and they are eighteen months apart, so the path above is part of the answer rather than a detail of the run. The fork's export was produced from a different build of the game, so a value that differs below may be one we changed or one the game changed; this says *what* changed, and `overrides/names/export_differences.toml` is where a person says which.

| | ours | theirs |
| --- | ---: | ---: |
| repositories | 249 | 161 |
| interfaces | 318 | 257 |
| enums | 19 | 18 |
| interfaces that inherit | 0 | 51 |
| rows across every repository | 49,359 | 23,411 |

Of the fields their rows carry, in the repositories both sides emit:

| | |
| --- | ---: |
| same name, same values | 296 |
| same name, same text in the other form | 110 |
| **same name, different values** | **81** |
| renamed, values intact | 142 |
| renamed, and a difference we made on purpose | 32 |
| value matches too repetitive to trust | 44 |
| **no counterpart in our rows** | **119** |
| only ours | 205 |

## Fields that kept their name and changed their values

The case no compiler catches on either side. Each is declared in `overrides/names/export_differences.toml` with a reason, and one that is not fails `test_export_differences`.

| Repository | Field | Rows differing |
| --- | --- | ---: |
| `AchievementRepo` | `rewards` | 118/420 |
| `ActiveTalentRepo` | `name` | 93/93 |
| `AlchemySigilRepo` | `name` | 24/24 |
| `AnvilRecipeRepo` | `detailedRecipe` | 410/410 |
| `AnvilRecipeRepo` | `levelReqToCraft` | 2/410 |
| `AnvilRecipeRepo` | `sellPrice` | 1/410 |
| `AnvilRecipeRepo` | `tab` | 2/410 |
| `BellBonusRepo` | `value` | 7/7 |
| `BossDetailRepo` | `attacks` | 18/18 |
| `BreedingInfiniteTerritoryRepo` | `enemies` | 50/50 |
| `BreedingPetRepo` | `shinyBonus` | 69/69 |
| `BreedingTerritoryFightRepo` | `enemies` | 19/26 |
| `BreedingUpgradeRepo` | `cost` | 1/13 |
| `BribeRepo` | `amount` | 34/34 |
| `BribeRepo` | `cost` | 1/34 |
| `ButtonTaskRepo` | `description` | 18/57 |
| `CardDropChanceRepo` | `dropChance` | 28/228 |
| `CardRepo` | `category` | 1/274 |
| `CardRepo` | `effect` | 2/274 |
| `CardRepo` | `order` | 1/274 |
| `ColosseumRepo` | `waves` | 6/6 |
| `CompanionRepo` | `bonus` | 1/171 |
| `CompanionRepo` | `bonus2` | 87/171 |
| `CompanionRepo` | `desc` | 1/171 |
| `CompanionRepo` | `desc2` | 90/171 |
| `ConstructionShrineRepo` | `desc` | 9/9 |
| `DetDropsRepo` | `sources` | 823/823 |
| `DropTableRepo` | `drops` | 49/49 |
| `DropTableSourceRepo` | `sources` | 44/44 |
| `DungeonFlurboShopRepo` | `description` | 1/14 |
| `DungeonFlurboShopRepo` | `displayName` | 1/14 |
| `DungeonFlurboShopRepo` | `intId` | 1/14 |
| `EnemyNavRepo` | `next` | 6/146 |
| `EnemyRepo` | `details` | 403/403 |
| `EnemyRepo` | `drops` | 346/403 |
| `EnemyRepo` | `mapData` | 116/403 |
| `EnemyRepo` | `navigation` | 146/403 |
| `EquinoxUpgradeRepo` | `upgrade` | 10/14 |
| `GambitBonusRepo` | `description` | 19/19 |
| `GamingSuperbitRepo` | `description` | 5/72 |
| `GemShopItemRepo` | `cost` | 30/144 |
| `GemShopItemRepo` | `section` | 96/144 |
| `HoleMeasurementRepo` | `description` | 1/17 |
| `ItemDetailRepo` | `Type` | 1/2458 |
| `ItemDetailRepo` | `displayName` | 2/2458 |
| `ItemRepo` | `itemSet` | 684/2419 |
| `ItemRepo` | `recipe` | 410/2419 |
| `ItemRepo` | `sources` | 2419/2419 |
| `ItemSourceRepo` | `sources` | 1765/1765 |
| `ItemUsageRepo` | `uses` | 554/554 |
| `LabBonusRepo` | `bonusOff` | 18/18 |
| `LabBonusRepo` | `bonusOn` | 18/18 |
| `LabChipRepo` | `requirements` | 22/22 |
| `LabJewelRepo` | `requirements` | 24/24 |
| `LampWishRepo` | `desc` | 5/12 |
| `LampWishRepo` | `name` | 1/12 |
| `MapNameRepo` | `name` | 1/165 |
| `MonsterDropRepo` | `drops` | 365/365 |
| `MonsterMapRepo` | `map` | 327/327 |
| `NpcRepo` | `dialogue` | 120/120 |
| `NpcRepo` | `head` | 120/120 |
| `NpcRepo` | `quests` | 120/120 |
| `PostOfficeBoxUpgradeRepo` | `bonuses` | 24/24 |
| `PostOfficeBoxUpgradeRepo` | `maxLevel` | 1/24 |
| `QuestNameRepo` | `difficulty` | 3/348 |
| `RandoListRepo` | `elements` | 3/115 |
| `RefineryCostRepo` | `cost` | 9/9 |
| `SkullShopItemRepo` | `description` | 7/20 |
| `SneakingItemRepo` | `bonus` | 11/87 |
| `SpecificItemRepo` | `Type` | 1/2419 |
| `SpecificItemRepo` | `cardData` | 273/2419 |
| `SpecificItemRepo` | `description` | 2/2419 |
| `SpecificItemRepo` | `displayName` | 13/2419 |
| `SpecificItemRepo` | `dropChance` | 80/2419 |
| `SpecificItemRepo` | `fishingToolkit` | 28/2419 |
| `SpecificItemRepo` | `stampData` | 128/2419 |
| `SpelunkingChapterRepo` | `bonuses` | 7/7 |
| `SpelunkingTunnelRepo` | `discoveries` | 6/11 |
| `StampDescriptionRepo` | `descriptions` | 3/3 |
| `VaultUpgradeRepo` | `name` | 30/90 |
| `WeeklyTaskRepo` | `requirement` | 18/25 |

### `AchievementRepo.rewards`

- theirs: `"*2% Arcade balls/hr"`
- ours: `"*{2%_Arcade_balls/hr"`

### `ActiveTalentRepo.name`

- theirs: `"Blah"`
- ours: `"BLAH"`

### `AlchemySigilRepo.name`

- theirs: `"Big Muscle"`
- ours: `"BIG_MUSCLE"`

### `AnvilRecipeRepo.detailedRecipe`

- theirs: `{"detRecipe": [{"indent": 0, "item": "NPCtoken28", "quantity": 1}, {"indent": 1, "ite...`
- ours: `{"steps": [{"indent": 0, "item": "NPCtoken28", "quantity": 1}, {"indent": 1, "item": ...`

### `AnvilRecipeRepo.levelReqToCraft`

- theirs: `90`
- ours: `80`

### `AnvilRecipeRepo.sellPrice`

- theirs: `6e+34`
- ours: `60000000000000001896764932096500000`

### `AnvilRecipeRepo.tab`

- theirs: `7`
- ours: `6`

### `BellBonusRepo.value`

- theirs: `"10"`
- ours: `10`

### `BossDetailRepo.attacks`

- theirs: `[{"damage": 1250, "name": "Hammer"}, {"damage": 300, "name": "Scimitar"}, {"damage": ...`
- ours: `[{"damage": 1250, "index": 0, "name": "Hammer"}, {"damage": 300, "index": 1, "name": ...`

### `BreedingInfiniteTerritoryRepo.enemies`

- theirs: `[{"colour": 0, "health": 50, "id": "shovelR", "size": 200}, {"colour": 0, "health": 5...`
- ours: `[{"colour": 0, "health": 50, "id": "shovelR", "size": 200}, {"colour": 0, "health": 5...`

### `BreedingPetRepo.shinyBonus`

- theirs: `{"bonusPerLvl": 3, "shinyBonusDesc": "+{% Faster Shiny Pet Lv Up Rate", "shinyIndex":...`
- ours: `{"description": "+{%_Faster_Shiny_Mob_Lv_Up_Rate", "index": 16, "perLevel": 3}`

### `BreedingTerritoryFightRepo.enemies`

- theirs: `[{"colour": 0, "health": 200, "id": "goblinG", "size": 200}, {"colour": 0, "health": ...`
- ours: `[{"colour": 0, "health": 200, "id": "goblinG", "size": 200}, {"colour": 0, "health": ...`

### `BreedingUpgradeRepo.cost`

- theirs: `-1`
- ours: `null`

### `BribeRepo.amount`

- theirs: `2.2`
- ours: `"2.2"`

### `BribeRepo.cost`

- theirs: `12121200000000.0`
- ours: `12121212121212`

### `ButtonTaskRepo.description`

- theirs: `"Level up your LUMBERBOB Statue to at least LV"`
- ours: `"Level_up_your_LUMBERBOB_Statue_to_at_least_LV_{"`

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

### `ColosseumRepo.waves`

- theirs: `[{"enemies": [{"baseScore": 665, "enemy": "mushP", "platform": 0, "qty": 8}]}, {"enem...`
- ours: `[[{"baseScore": 665, "monster": "mushP", "platform": 0, "quantity": 8}], [{"baseScore...`

### `CompanionRepo.bonus`

- theirs: `1`
- ours: `3`

### `CompanionRepo.bonus2`

- theirs: `1`
- ours: `null`

### `CompanionRepo.desc`

- theirs: `"Not officially in the game and may never be"`
- ours: `"4x_Summoning_EXP_gain"`

### `CompanionRepo.desc2`

- theirs: `"Not officially in the game and may never be"`
- ours: `null`

### `ConstructionShrineRepo.desc`

- theirs: `"Boosts Total Damage of players on this map by +%. @ AFK Time to next Lv: @"`
- ours: `"Boosts_Total_Damage_of_players_on_this_map_by_+{%._@_AFK_Time_to_next_Lv:_@_}"`

### `DetDropsRepo.sources`

- theirs: `[{"chance": 0.5, "quantity": 750, "source": "ChestB4"}]`
- ours: `[{"chance": 0.5, "quantity": 750, "rolls": null, "route": "Direct", "source": "ChestB...`

### `DropTableRepo.drops`

- theirs: `[{"chance": 0, "item": "COIN", "quantity": 1, "questLink": "N/A"}, {"chance": 0.008, ...`
- ours: `[{"chance": 0, "item": "COIN", "kind": "Coin", "quantity": 1, "questLink": null}, {"c...`

### `DropTableSourceRepo.sources`

- theirs: `[{"chance": 0.6, "name": "Crystal0", "quantity": 1}, {"chance": 0.003, "name": "mushG...`
- ours: `[{"chance": 0.6, "name": "Crystal0", "rolls": 1, "through": "DropTable1"}, {"chance":...`

### `DungeonFlurboShopRepo.description`

- theirs: `"This ring requires Class Lv. 40 to equip, and boosts skill efficiency."`
- ours: `"Gives_you_this_star_talent_book_with_random_Max_Lv_between_1_and_100."`

### `DungeonFlurboShopRepo.displayName`

- theirs: `"Rex Ring"`
- ours: `"Milkyway_Candies|Talent"`

### `DungeonFlurboShopRepo.intId`

- theirs: `"EquipmentRings20"`
- ours: `"TalentBook1"`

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

### `EquinoxUpgradeRepo.upgrade`

- theirs: `"1 all talent LVs, as long as they have a single point invested @   @ Total Bonus:  A...`
- ours: `"{1_all_talent_LVs,_as_long_as_they_have_a_single_point_invested_@___@_Total_Bonus:_{...`

### `GambitBonusRepo.description`

- theirs: `"Press the star button in a summoning upgrade to DOUBLE it! Get more Gambit Points to...`
- ours: `"{_Summoning_Doublers_\u68a6(TAP_ME)"`

### `GamingSuperbitRepo.description`

- theirs: `"x1.03\u20a3 per Achievement you've unlocked ().   Total bonus: x\u20a3"`
- ours: `"x1.03\u20a3_per_Achievement_you've_unlocked_(}).___Total_bonus:_x{\u20a3"`

### `GemShopItemRepo.cost`

- theirs: `-1`
- ours: `null`

### `GemShopItemRepo.section`

- theirs: `"Hats"`
- ours: `"Caverns"`

### `HoleMeasurementRepo.description`

- theirs: `"+{% BELL RING  PING RATE"`
- ours: `"+{%_BELL_RING|\u8bbf_PING_RATE"`

### `ItemDetailRepo.Type`

- theirs: `"Amazing Item"`
- ours: `"Pet Token"`

### `ItemDetailRepo.displayName`

- theirs: `"Bronze Div Ring"`
- ours: `"Silver_Div_Ring"`

### `ItemRepo.itemSet`

- theirs: `{"set": "Magma"}`
- ours: `{"bonus": 100, "displayName": null, "effect": "+{% Lab and Divinity EXP Gain", "item"...`

### `ItemRepo.recipe`

- theirs: `{"detailedRecipe": {"detRecipe": [{"indent": 0, "item": "NPCtoken28", "quantity": 1},...`
- ours: `{"components": [{"item": "NPCtoken28", "kind": "Item", "quantity": 1}, {"item": "NPCt...`

### `ItemRepo.sources`

- theirs: `{"questAss": [], "recipeFrom": [], "sources": [{"txtName": "Colosseum: Astro Silver C...`
- ours: `[{"chance": 0.5, "kind": "Drop", "name": "Silver Chest(W4)", "namedBy": "Monster", "o...`

### `ItemSourceRepo.sources`

- theirs: `[{"txtName": "Colosseum: Astro Silver Chest(W4)", "wikiName": "[[Colosseum/Astro#Silv...`
- ours: `[{"chance": 0.5, "kind": "Drop", "name": "Silver Chest(W4)", "namedBy": "Monster", "o...`

### `ItemUsageRepo.uses`

- theirs: `[{"amount": 90000, "key": "EquipmentSword4", "name": "Slimsharp Fin Recipe", "repoSou...`
- ours: `[{"key": "EquipmentSword4", "kind": "Recipe", "quantity": 90000, "repository": "Anvil...`

### `LabBonusRepo.bonusOff`

- theirs: `1`
- ours: `0`

### `LabBonusRepo.bonusOn`

- theirs: `0`
- ours: `1`

### `LabChipRepo.requirements`

- theirs: `[{"item": "Fish1", "quantity": 20000}, {"mealNo": "3", "quantity": 100}, {"quantity":...`
- ours: `[{"item": "Fish1", "kind": "Item", "quantity": 20000}, {"item": "3", "kind": "Meal", ...`

### `LabJewelRepo.requirements`

- theirs: `[{"item": "Quest66", "quantity": 5}, {"mealNo": "1", "quantity": 2000}, {"quantity": ...`
- ours: `[{"item": "Quest66", "kind": "Item", "quantity": 5}, {"item": "1", "kind": "Meal", "q...`

### `LampWishRepo.desc`

- theirs: `"Bah, you should start with wishing for World 7 in the first place! We both know it d...`
- ours: `"Hmm..._I_suspect_you're_wanting_things_like_+{%_total_Spelunking_Amber,_and_maybe_a_...`

### `LampWishRepo.name`

- theirs: `"World 7 Stuff"`
- ours: `"World_7_Watsinames"`

### `MapNameRepo.name`

- theirs: `"fillername"`
- ours: `"Ancient_Fissure"`

### `MonsterDropRepo.drops`

- theirs: `[{"chance": 0, "item": "COIN", "quantity": 0, "questLink": "N/A"}, {"chance": 1e-05, ...`
- ours: `[{"chance": 0, "item": "COIN", "kind": "Coin", "quantity": 0, "questLink": null}, {"c...`

### `MonsterMapRepo.map`

- theirs: `{"id": 0, "intName": "GrasslandaTown", "name": "Blunder Hills"}`
- ours: `{"id": 0, "internalName": "GrasslandaTown", "name": "Blunder_Hills"}`

### `NpcRepo.dialogue`

- theirs: `[{"DialogueText": "---BANG!---", "Name": "", "NextIndex": 0, "Type": "NoQuest"}, {"Di...`
- ours: `[{"index": 0, "kind": "None", "levelRequirement": null, "levelType": null, "name": ""...`

### `NpcRepo.head`

- theirs: `{"location": "Bandit Bob's Hideout", "noQuest": 3, "notes": "[[Bandit Bob]] is found ...`
- ours: `{"birthWeight": 5.09, "kind": "", "location": "Bandit Bob's Hideout", "mothersMaidenN...`

### `NpcRepo.quests`

- theirs: `{"Bob's Brand New Bandana": {"ConsumeItems": true, "DialogueText": "But you gotta do ...`
- ours: `[{"accountWide": false, "consumeItems": true, "customRequirements": [], "difficulty":...`

### `PostOfficeBoxUpgradeRepo.bonuses`

- theirs: `[{"bonus": "Base Damage", "bonusKey": "basedmg", "func": "add", "investmentReq": 0, "...`
- ours: `[{"bonus": "_Base_Damage", "bonusKey": "basedmg", "investmentReq": 0, "scaling": {"fu...`

### `PostOfficeBoxUpgradeRepo.maxLevel`

- theirs: `100000`
- ours: `100000.1`

### `QuestNameRepo.difficulty`

- theirs: `1`
- ours: `10`

### `RandoListRepo.elements`

- theirs: `["Royal_Guardian_v1.20;*The_newest_masterclass_is_here,_the_ROYAL_GUARDIAN!_Unlock_th...`
- ours: `["Royal_Guardian_v1.20", "*The_newest_masterclass_is_here,_the_ROYAL_GUARDIAN!_Unlock...`

### `RefineryCostRepo.cost`

- theirs: `[{"item": "Grasslands1", "quantity": 10}, {"item": "Copper", "quantity": 5}]`
- ours: `[{"item": "Grasslands1", "kind": "Item", "quantity": 10}, {"item": "Copper", "kind": ...`

### `SkullShopItemRepo.description`

- theirs: `"Permanently boosts Artifact Find Chance! Current bonus is x"`
- ours: `"Permanently_boosts_Artifact_Find|Chance!_Current_bonus_is_{x"`

### `SneakingItemRepo.bonus`

- theirs: `"Hold down to add this Gemstone to your collection. View collection and bonuses in Ni...`
- ours: `null`

### `SpecificItemRepo.Type`

- theirs: `"Amazing Item"`
- ours: `"Pet Token"`

### `SpecificItemRepo.cardData`

- theirs: `{"bonus": 12, "cardID": "A0", "category": "Blunder Hills", "effect": "+{ Base HP", "o...`
- ours: `{"bonus": 12, "category": "Blunder Hills", "displayName": "Green Mushroom Card", "eff...`

### `SpecificItemRepo.description`

- theirs: `"Hold down on this candle to see the 5th Birthday Lucky Pet winners list! There's a n...`
- ours: `"Hold down on this candle to see the Lucky Pet winners list! Who knows, maybe you'll ...`

### `SpecificItemRepo.displayName`

- theirs: `"FILLER"`
- ours: `null`

### `SpecificItemRepo.dropChance`

- theirs: `0.0025`
- ours: `0.01`

### `SpecificItemRepo.fishingToolkit`

- theirs: `{"depth1": 0, "depth2": 3, "depth3": 5, "depth4": 0, "fishingExp": 0, "fishingPower":...`
- ours: `{"depth1": 0, "depth2": 3, "depth3": 5, "depth4": 0, "displayName": "Copper Twine", "...`

### `SpecificItemRepo.stampData`

- theirs: `{"cCostExp": 1.2, "effect": "BaseDmg", "function": "add", "i10": 0, "i12": 3, "mCostE...`
- ours: `{"coinCostBase": 10, "coinCostGrowth": 1.2, "effect": "BaseDmg", "material": {"item":...`

### `SpelunkingChapterRepo.bonuses`

- theirs: `[{"bonus": "+{ Base Spelunking Efficiency", "func": "add", "requiredPages": 100, "x1"...`
- ours: `[{"artifactBoosted": 1, "name": "+{_Base|Spelunking_Efficiency", "particleHue": 320, ...`

### `SpelunkingTunnelRepo.discoveries`

- theirs: `[{"name": "Lil Peeper", "tunnelIndex": 6, "x1": 1, "x2": 2, "x3": 1200, "x4": 0, "x5"...`
- ours: `["Lil Peeper", "Snoozebox", "Stuckstream", "Stacked Gaze", "Upstairs", "Oz Mirror", "...`

### `StampDescriptionRepo.descriptions`

- theirs: `["+{ Base Damage", "+{ Base HP", "+{ Base MP", "+{% Total Damage", "+{ Base Accuracy"...`
- ours: `["+{_Base_Damage", "+{_Base_HP", "+{_Base_MP", "+{%_Total_Damage", "+{_Base_Accuracy"...`

### `VaultUpgradeRepo.name`

- theirs: `"Natural Talent \u88fd (Tap for Info)"`
- ours: `"Natural_Talent"`

### `WeeklyTaskRepo.requirement`

- theirs: `"Mining LV of"`
- ours: `"Mining_LV_of_{"`

## Fields of theirs with no counterpart in our rows

119 of them. A field here is either a rename the value match could not see, a column that moved to another repository, or a real loss -- and which it is is declared, not guessed.

- `AchievementRepo.desc`
- `AnvilRecipeRepo.recipe`
- `AnvilRecipeRepo.recipeFrom`
- `ArcadeBonusRepo.barType`
- `ArcadeBonusRepo.func`
- `ArcadeBonusRepo.x1`
- `ArcadeBonusRepo.x2`
- `BigFishBonusRepo.filler`
- `BreedingPetRepo.gene`
- `BreedingPetRepo.stats`
- `BreedingTerritoryFightRepo.filler1`
- `BreedingTerritoryFightRepo.filler2`
- `BreedingTerritoryFightRepo.filler3`
- `BubbaGiftRepo.desc`
- `ButtonTaskRepo.baseRequirement`
- `ButtonTaskRepo.scalingType`
- `ButtonTaskRepo.scalingValue`
- `CompanionRepo.x1`
- `CompanionRepo.x3`
- `CompanionRepo.x5`
- `CompanionRepo.x6`
- `CompanionRepo.x7`
- `CompassUpgradeRepo.upgradeType`
- `ConstructionBuildingRepo.lvlUpReq`
- `CosmoUpgradeRepo.cosmoType`
- `CosmoUpgradeRepo.zero`
- `EnemyRepo.bossData`
- `EquipmentSetMemberRepo.set`
- `FountainUpgradeRepo.marbleizeEligible`
- `GambitBonusRepo.name`
- `GambitBonusRepo.x1`
- `GemShopItemRepo.desc`
- `GemShopItemRepo.itemDisplayName`
- `GrimoireUpgradeRepo.tooltip_text`
- `GuildBonusRepo.func`
- `GuildBonusRepo.x1`
- `GuildBonusRepo.x2`
- `HoleBuildingRepo.costType`
- `HoleBuildingRepo.order`
- `HoleMeasurementRepo.formula`
- `HoleMeasurementRepo.formulaType`
- `HoleMeasurementRepo.itemRequirement`
- `HoleMeasurementRepo.measurementType`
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
- `ItemRepo.notes`
- `ItemRepo.slabSort`
- `ItemRepo.vendors`
- `ItemSourceRepo.questAss`
- `ItemSourceRepo.recipeFrom`
- `ItemUsageRepo.type`
- `ItemUsageRepo.typeGen`
- `JadeEmporiumUpgradeRepo.filler1`
- `JadeEmporiumUpgradeRepo.filler2`
- `LampWishRepo.x1`
- `LampWishRepo.x2`
- `OrionFeatherRepo.x3`
- `PostOfficeOrderRepo.coinRewards`
- `SailingIslandRepo.cloudsUnlocked`
- `SlabItemOrderRepo.item`
- `SneakingItemRepo.desc`
- `SneakingItemRepo.filler`
- `SneakingItemRepo.itemId`
- `SneakingItemRepo.itemType`
- `SneakingItemRepo.itemTypeId`
- `SneakingItemRepo.x1`
- `SneakingItemRepo.x3`
- `SneakingUpgradeRepo.bonusPerLvl`
- `SpecificItemRepo.lvReqToCraft`
- `SpecificItemRepo.lvReqToEquip`
- `SpecificItemRepo.miscUp1`
- `SpecificItemRepo.trapBoxData`
- `SpelunkingElixirRepo.index`
- `SummoningUpgradeRepo.filler`
- `SushiRepo.knowledgeBonusBase`
- `SushiRepo.knowledgeBonusCategory`
- `SushiStationUpgradeRepo.index`
- `TaskShopUpgradeRepo.meritCost`
- `TaskShopUpgradeRepo.text1`
- `TaskShopUpgradeRepo.text2`
- `TaskUnlockRepo.unlocks`
- `TesseractUpgradeRepo.tooltip_text`
- `TomeLineRepo.desc`
- `TrappingCritterRepo.location`
- `TrappingCritterRepo.shiny`
- `VaultUpgradeRepo.tooltip_text`
- `VaultUpgradeRepo.x2`
- `VendorRepo.area`
- `VendorRepo.items`
- `WeeklyBossRepo.possibleTasks`
- `WellSedimentRepo.name`

## Fields renamed, values intact

174 of them, found by the values rather than by the names, so a consumer codemods an identifier and nothing else. `levelled` means the column also carries a difference this project made on purpose -- a number the game wrote as a string, or a sentinel standing in for a blank -- and is listed here rather than as a change because the column is the same column.

| Repository | Theirs | Ours | Match |
| --- | --- | --- | --- |
| `AchievementRepo` | `qty` | `quantity` | same values |
| `ActiveTalentRepo` | `AFKactivity` | `afkActivity` | same values |
| `ActiveTalentRepo` | `AFKrange` | `afkRange` | same values |
| `ActiveTalentRepo` | `AFKtype` | `afkType` | same values |
| `ActiveTalentRepo` | `D` | `d` | same values |
| `ActiveTalentRepo` | `K` | `k` | same values |
| `AlchemySigilRepo` | `x1` | `level2Cost` | same values |
| `AlchemySigilRepo` | `x2` | `level2Bonus` | same values |
| `AlchemySigilRepo` | `x3` | `level3Cost` | same values |
| `AlchemySigilRepo` | `x4` | `level3Bonus` | same values |
| `AlchemySigilRepo` | `x6` | `level4Bonus` | same values |
| `AlchemySigilRepo` | `x5` | `level4Cost` | levelled |
| `AnvilProductionRepo` | `levelReq` | `levelRequirement` | same values |
| `AnvilProductionRepo` | `no` | `slot` | same values |
| `AnvilRecipeRepo` | `intID` | `internalName` | same values |
| `AnvilRecipeRepo` | `no` | `craftNumber` | same values |
| `BellActionRepo` | `actionType` | `name` | same values |
| `BigFishBonusRepo` | `x0` | `maxBonus` | same values |
| `BigFishBonusRepo` | `x1` | `costExponent` | same values |
| `BigFishBonusRepo` | `desc` | `description` | levelled |
| `BreedingArenaBonusRepo` | `desc` | `description` | levelled |
| `BreedingGeneRepo` | `x2` | `abilityCooldown` | same values |
| `BreedingPetStatRepo` | `x1` | `baseGeneType` | levelled |
| `BreedingTerritoryFightRepo` | `img` | `image` | same values |
| `BubbaGiftRepo` | `value` | `bonus` | same values |
| `BubbaUpgradeRepo` | `x0` | `costMultiplier` | same values |
| `ButtonTaskRepo` | `cycleIndexes` | `cycles` | same values |
| `CardRepo` | `cardID` | `id` | same values |
| `CardRepo` | `perTier` | `tierRequirement` | levelled |
| `ColosseumRepo` | `bronzeX` | `c1X` | same values |
| `ColosseumRepo` | `colMap` | `arenaMap` | same values |
| `ColosseumRepo` | `goldNode` | `c3Node` | same values |
| `ColosseumRepo` | `goldX` | `c3X` | same values |
| `ColosseumRepo` | `map` | `entryMap` | same values |
| `ColosseumRepo` | `node` | `entryNode` | same values |
| `ColosseumRepo` | `silverX` | `c2X` | same values |
| `CompanionRepo` | `x2` | `largeSpriteOffsetY` | same values |
| `CompanionRepo` | `x4` | `recycleCrystals` | same values |
| `CompassUpgradeRepo` | `costMult` | `costScaling` | same values |
| `CompassUpgradeRepo` | `x3` | `mapX` | same values |
| `CompassUpgradeRepo` | `x4` | `mapY` | same values |
| `CompassUpgradeRepo` | `x6` | `path` | same values |
| `ConstructionBuildingRepo` | `bonusInc` | `bonusIncrement` | same values |
| `ConstructionBuildingRepo` | `costInc` | `costIncrement` | same values |
| `ConstructionBuildingRepo` | `maxLvl` | `maxLevel` | same values |
| `CoralReefUpgradeRepo` | `x0` | `maxLevel` | same values |
| `CoralReefUpgradeRepo` | `x10` | `descriptionX` | same values |
| `CoralReefUpgradeRepo` | `x11` | `descriptionY` | same values |
| `CoralReefUpgradeRepo` | `x2` | `costScaling` | same values |
| `CoralReefUpgradeRepo` | `x3` | `descriptionWidth` | same values |
| `CoralReefUpgradeRepo` | `x4` | `backgroundX` | same values |
| `CoralReefUpgradeRepo` | `x5` | `backgroundY` | same values |
| `CoralReefUpgradeRepo` | `x6` | `levelX` | same values |
| `CoralReefUpgradeRepo` | `x7` | `levelY` | same values |
| `CoralReefUpgradeRepo` | `x8` | `levelOffsetX` | same values |
| `CosmoUpgradeRepo` | `maxEnhance` | `enhanceMaxLevel` | same values |
| `CosmoUpgradeRepo` | `perLvl` | `bonusPerLevel` | same values |
| `CosmoUpgradeRepo` | `desc` | `description` | levelled |
| `DropTableRepo` | `subTable` | `name` | same values |
| `EmperorBonusRepo` | `bonusId` | `id` | same values |
| `EmperorBonusRepo` | `bonusValue` | `value` | same values |
| `EmperorBonusRepo` | `levelMappings` | `awardedAt` | same values |
| `EmperorBonusRepo` | `bonusName` | `bonus` | levelled |
| `EquinoxUpgradeRepo` | `x1` | `maxLevel` | same values |
| `EquinoxUpgradeRepo` | `x2` | `bonusPerLevel` | levelled |
| `FarmingMarketUpgradeRepo` | `bonusPerLvl` | `bonusPerLevel` | same values |
| `FarmingMarketUpgradeRepo` | `maxLvl` | `maxLevel` | same values |
| `FarmingSeedRepo` | `lvlReq` | `levelReq` | same values |
| `FishingPoolRepo` | `damageDelt` | `damageDealt` | same values |
| `FishingPoolRepo` | `efficiency` | `efficiencyRequired` | same values |
| `FountainUpgradeRepo` | `costCurrencyIndex` | `currency` | same values |
| `FountainUpgradeRepo` | `prerequisiteIndex` | `unlockedBy` | same values |
| `FountainUpgradeRepo` | `uiPosition` | `position` | same values |
| `GambitBonusRepo` | `x0` | `value` | same values |
| `GamingSuperbitRepo` | `x1` | `costMantissa` | same values |
| `GamingSuperbitRepo` | `x2` | `costExponent` | same values |
| `GemShopItemRepo` | `name` | `item` | same values |
| `GemShopItemRepo` | `no` | `purchaseIndex` | same values |
| `GemShopItemRepo` | `mtxName` | `shopName` | levelled |
| `GrimoireUpgradeRepo` | `base_cost` | `baseCost` | same values |
| `GrimoireUpgradeRepo` | `max_level` | `maxLevel` | same values |
| `GrimoireUpgradeRepo` | `scaling_factor` | `costScaling` | same values |
| `GrimoireUpgradeRepo` | `unlock_req` | `unlockRequirement` | same values |
| `GrimoireUpgradeRepo` | `x1` | `costType` | same values |
| `HarpNoteRepo` | `noteId` | `index` | same values |
| `HarpNoteRepo` | `noteName` | `name` | same values |
| `HoleBuildingRepo` | `squareImageType` | `frame` | same values |
| `HoleBuildingRepo` | `baseCost` | `flatCost` | levelled |
| `HoleBuildingRepo` | `desc` | `description` | levelled |
| `ItemDetailRepo` | `internalID` | `internalName` | same values |
| `ItemDetailRepo` | `lvReqToCraft` | `levelReqToCraft` | levelled |
| `LabBonusRepo` | `no` | `number` | same values |
| `LabChipRepo` | `baseVal` | `baseValue` | same values |
| `MapNameRepo` | `intName` | `internalName` | same values |
| `OrionFeatherRepo` | `x2` | `costExponent` | same values |
| `OrionFeatherRepo` | `x4` | `bonusPerLevel` | same values |
| `OrionFeatherRepo` | `x1` | `cost` | levelled |
| `OrionUpgradeRepo` | `x1` | `costExponent` | same values |
| `OrionUpgradeRepo` | `desc` | `description` | levelled |
| `OrionUpgradeRepo` | `x0` | `cost` | levelled |
| `PoppyUpgradeRepo` | `x1` | `costExponent` | same values |
| `PoppyUpgradeRepo` | `x2` | `bonusPerLevel` | same values |
| `PoppyUpgradeRepo` | `desc` | `description` | levelled |
| `PoppyUpgradeRepo` | `x0` | `cost` | levelled |
| `ResearchGridBonusRepo` | `index` | `square` | same values |
| `ResearchGridBonusRepo` | `description` | `bonus` | levelled |
| `SailingIslandRepo` | `artifactsPerIsland` | `artifacts` | same values |
| `SailingIslandRepo` | `unlockQty` | `unlockQuantity` | same values |
| `SailingIslandRepo` | `xYPointer` | `position` | same values |
| `SneakingItemRepo` | `internalId` | `internalName` | same values |
| `SneakingItemRepo` | `x2` | `equippedValue` | levelled |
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
| `SpelunkingDiscoveryRepo` | `tunnelIndex` | `tunnel` | same values |
| `SpelunkingDiscoveryRepo` | `x1` | `powBase` | same values |
| `SpelunkingDiscoveryRepo` | `x2` | `health` | same values |
| `SpelunkingDiscoveryRepo` | `x3` | `amberMultiplier` | same values |
| `SpelunkingDiscoveryRepo` | `x5` | `powMulti` | same values |
| `SpelunkingDiscoveryRepo` | `x6` | `minimumDepth` | same values |
| `SpelunkingDiscoveryRepo` | `x7` | `tunnelPowFactor` | levelled |
| `SpelunkingUpgradeRepo` | `requiredUpgrades` | `unlockedBy` | same values |
| `SpelunkingUpgradeRepo` | `x2` | `tier` | same values |
| `SummoningUnitRepo` | `colRadius` | `collisionRadius` | same values |
| `SummoningUnitRepo` | `maxQty` | `maxQuantity` | same values |
| `SummoningUnitRepo` | `qtyText` | `quantityText` | same values |
| `SummoningUpgradeRepo` | `bonusQty` | `bonusQuantity` | same values |
| `SummoningUpgradeRepo` | `maxLvl` | `maxLevel` | same values |
| `TaskRepo` | `number1` | `pointsBase` | same values |
| `TaskRepo` | `descLine2` | `secondLine` | levelled |
| `TaskRepo` | `extraStr` | `levelText` | levelled |
| `TaskRepo` | `numbers` | `thresholds` | levelled |
| `TaskShopUpgradeRepo` | `icon` | `reward` | same values |
| `TaskShopUpgradeRepo` | `totalLevels` | `maxLevel` | same values |
| `TaskShopUpgradeRepo` | `descLine1` | `description1` | levelled |
| `TaskShopUpgradeRepo` | `descLine2` | `description2` | levelled |
| `TaskShopUpgradeRepo` | `extraStr` | `levelText` | levelled |
| `TesseractUpgradeRepo` | `base_cost` | `baseCost` | same values |
| `TesseractUpgradeRepo` | `max_level` | `maxLevel` | same values |
| `TesseractUpgradeRepo` | `scaling_factor` | `costScaling` | same values |
| `TesseractUpgradeRepo` | `unlock_req` | `unlockRequirement` | same values |
| `TesseractUpgradeRepo` | `x1` | `costType` | same values |
| `TomeEpilogueBonusRepo` | `x0` | `bonusMax` | same values |
| `TomeEpilogueBonusRepo` | `x1` | `tomeScoreThreshold` | same values |
| `TomeLineRepo` | `keyQty` | `keyQuantity` | same values |
| `TomeLineRepo` | `scalingType` | `scaling` | same values |
| `TomeLineRepo` | `totalVal` | `totalValue` | same values |
| `TomeLineRepo` | `uiPositionIndex` | `uiPosition` | same values |
| `TrappingCritterRepo` | `effForBonus` | `efficiencyForBonus` | same values |
| `VaultUpgradeRepo` | `max_level` | `maxLevel` | same values |
| `VaultUpgradeRepo` | `scaling_factor` | `costScaling` | same values |
| `VaultUpgradeRepo` | `unlock_req` | `unlockRequirement` | same values |
| `VaultUpgradeRepo` | `base_cost` | `baseCost` | levelled |
| `VaultUpgradeRepo` | `description_line1` | `description` | levelled |
| `VaultUpgradeRepo` | `description_line2` | `description2` | levelled |
| `WeeklyBossActionRepo` | `desc` | `description` | levelled |
| `WeeklyBossRepo` | `healthMult` | `healthMultiplier` | same values |
| `WeeklyBossRepo` | `xOff` | `xOffset` | same values |
| `WeeklyBossShopRepo` | `desc` | `description` | same values |
| `WeeklyBossShopRepo` | `intName` | `internalName` | same values |
| `WellSedimentRepo` | `unlockRequirement` | `rocksToClear` | levelled |
| `WorshipPrayerRepo` | `x1` | `baseQuantity` | same values |
| `WorshipPrayerRepo` | `x2` | `curseQuantityPerLevel` | same values |

## Value matches too repetitive to trust

44 of them. A column of two distinct values matches every other column of two distinct values, so these are not published as renames -- they are the honest edge of the measurement, and some of them are real. Each is counted as a field with no counterpart above only if nothing else claimed it.

| Repository | Theirs | Ours | Distinct values |
| --- | --- | --- | ---: |
| `BreedingPetStatRepo` | `x2` | `filler1` | 1 |
| `BreedingPetStatRepo` | `x3` | `filler2` | 1 |
| `BreedingPetStatRepo` | `x4` | `filler3` | 1 |
| `BubbaUpgradeRepo` | `x2` | `unreadColumn5` | 1 |
| `BubbaUpgradeRepo` | `x3` | `unreadColumn5` | 1 |
| `ButtonTaskRepo` | `x4` | `filler` | 2 |
| `ColosseumRepo` | `bronzeNode` | `c1Node` | 2 |
| `ColosseumRepo` | `silverNode` | `c2Node` | 2 |
| `CompassUpgradeRepo` | `x2` | `unreadColumn6` | 1 |
| `CompassUpgradeRepo` | `x5` | `circleShaped` | 2 |
| `CoralReefUpgradeRepo` | `x1` | `costBase` | 3 |
| `CoralReefUpgradeRepo` | `x9` | `levelOffsetY` | 3 |
| `FountainUpgradeRepo` | `waterIndex` | `group` | 3 |
| `GamingPaletteRepo` | `x9` | `filler` | 1 |
| `GamingUpgradeRepo` | `x1` | `unreadColumn1` | 1 |
| `GamingUpgradeRepo` | `x2` | `unreadColumn1` | 1 |
| `GamingUpgradeRepo` | `x3` | `unreadColumn1` | 1 |
| `GamingUpgradeRepo` | `x4` | `unreadColumn1` | 1 |
| `GemShopItemRepo` | `qty` | `quantity` | 2 |
| `GrimoireUpgradeRepo` | `has_tooltip` | `hasTooltip` | 2 |
| `GrimoireUpgradeRepo` | `x2` | `unreadColumn7` | 1 |
| `HoleBuildingRepo` | `costCalcType` | `flatCostApplies` | 2 |
| `JadeEmporiumUpgradeRepo` | `costA` | `cost` | 1 |
| `JadeEmporiumUpgradeRepo` | `costB` | `costMultiplier` | 1 |
| `LabBonusRepo` | `range` | `reach` | 1 |
| `LabJewelRepo` | `range` | `reach` | 3 |
| `LampWishRepo` | `x3` | `unreadColumn3` | 2 |
| `OrionUpgradeRepo` | `x2` | `bonusPerLevel` | 1 |
| `ResearchGridBonusRepo` | `x3` | `unreadColumn3` | 1 |
| `ResearchGridBonusRepo` | `x4` | `unreadColumn3` | 1 |
| `SpelunkingDiscoveryRepo` | `x4` | `infinitePowScaling` | 2 |
| `SpelunkingUpgradeRepo` | `x1` | `unreadColumn5` | 1 |
| `SpelunkingUpgradeRepo` | `x3` | `maxLevelUnrounded` | 2 |
| `SummoningUnitRepo` | `minQty` | `minQuantity` | 1 |
| `SummoningUpgradeRepo` | `summonLvlReq` | `summonLevelReq` | 1 |
| `TaskShopUpgradeRepo` | `number1` | `requiresTask` | 2 |
| `TaskShopUpgradeRepo` | `number2` | `requiredTask` | 3 |
| `TaskShopUpgradeRepo` | `number3` | `requiredTaskCount` | 3 |
| `TesseractUpgradeRepo` | `has_tooltip` | `hasTooltip` | 2 |
| `TesseractUpgradeRepo` | `x2` | `filler1` | 1 |
| `VaultUpgradeRepo` | `has_tooltip` | `hasTooltip` | 2 |
| `VaultUpgradeRepo` | `x1` | `filler1` | 1 |
| `WeeklyBossShopRepo` | `itemType` | `grantsNamedItem` | 2 |
| `ZenithMarketUpgradeRepo` | `x1` | `filler` | 1 |

## How the rows were paired

By the key each side declares its rows with, never by position. Where that is unavailable the pairing is named below rather than assumed: `position` pairs the *n*th row of each and is only reached when the two are the same length, and `none` means the two repositories do not hold the same thing -- a structural difference, not a missing field.

| Repository | Pairing | Rows |
| --- | --- | ---: |
| `AlchemyBubbleRepo` | none | 0 |
| `PostOfficeBoxUpgradeRepo` | position | 24 |
| `QuestNameRepo` | position | 348 |
| `TalentTreeRepo` | none | 0 |
| `VendorRepo` | position | 9 |

## Repositories only they emit

94 of them: **11 we emit under another name**, 1 deliberately dropped, and 82 not matched here. The first two come from `overrides/names/port_map.toml`, where a rename has to name a 4.0 repository that exists and reads a section the source read -- name similarity is not evidence and is refused on its own.

**The last count is by exported file and `still-to-port.md`'s is by source file, so the two differ and both are right.** The fork's exported file is named after its repository *class* and its source file after a different stem: `DiscoveryRepo.py` holds `SpelunkingDiscoveryRepo`. Six rows below are that mismatch and are already emitted -- the four Spelunking tables, the Spelunking upgrades, and the legend talents -- and one, `FountainCurrencyRepo`, is not in the fork's tree at all: the consumer's vendored copy is two repositories newer than `IdleonWikiBot3.0-master`.

| Repository | | |
| --- | --- | --- |
| `AmplifierStoneRepo` | outstanding | not ported; see `still-to-port.md` |
| `AnvilRepo` | outstanding | not ported; see `still-to-port.md` |
| `ArenaBonusRepo` | outstanding | not ported; see `still-to-port.md` |
| `ArtifactRepo` | outstanding | not ported; see `still-to-port.md` |
| `BellImprovementRepo` | outstanding | not ported; see `still-to-port.md` |
| `BubbaCharismaBonusRepo` | outstanding | not ported; see `still-to-port.md` |
| `BubbaMegafleshRepo` | outstanding | not ported; see `still-to-port.md` |
| `BubbleRepo` | outstanding | not ported; see `still-to-port.md` |
| `BuildingRepo` | outstanding | not ported; see `still-to-port.md` |
| `ButtonBonusRepo` | outstanding | not ported; see `still-to-port.md` |
| `CaptainBonusRepo` | outstanding | not ported; see `still-to-port.md` |
| `ChipRepo` | outstanding | not ported; see `still-to-port.md` |
| `ClamworksBonusRepo` | outstanding | not ported; see `still-to-port.md` |
| `ConstellationsRepo` | renamed | emitted as `StarChartConstellationRepo` |
| `CourtCaseRepo` | outstanding | not ported; see `still-to-port.md` |
| `CritterRepo` | outstanding | not ported; see `still-to-port.md` |
| `CustomSourceRepo` | dropped | decision 3 -- hand-written data, not a parsed section |
| `DancingCoralBonusRepo` | outstanding | not ported; see `still-to-port.md` |
| `DreamChallengeRepo` | outstanding | not ported; see `still-to-port.md` |
| `DreamUpgradeRepo` | outstanding | not ported; see `still-to-port.md` |
| `DungEnemyRepo` | renamed | emitted as `DungeonEnemyRepo` |
| `DungEnhanceRepo` | renamed | emitted as `DungeonEnhancementRepo` |
| `DungItemRepo` | renamed | emitted as `DungeonItemRepo` |
| `DungPassivesRepo` | renamed | emitted as `DungeonPassiveRepo` |
| `DungTraitRepo` | renamed | emitted as `DungeonTraitRepo` |
| `EctBonusRepo` | renamed | emitted as `EtcBonusRepo` |
| `EnemyDetailsRepo` | renamed | emitted as `MonsterRepo` |
| `EnemyTableRepo` | outstanding | not ported; see `still-to-port.md` |
| `EquipmentSetsRepo` | renamed | emitted as `EquipmentSetRepo` |
| `EventShopBonusRepo` | outstanding | not ported; see `still-to-port.md` |
| `FeatherRepo` | outstanding | not ported; see `still-to-port.md` |
| `FishPoolRepo` | outstanding | not ported; see `still-to-port.md` |
| `FlurboShopRepo` | outstanding | not ported; see `still-to-port.md` |
| `FountainCurrencyRepo` | outstanding | not ported; see `still-to-port.md` |
| `GamingSuperbitsRepo` | outstanding | not ported; see `still-to-port.md` |
| `GemShopRepo` | outstanding | not ported; see `still-to-port.md` |
| `GodInfoRepo` | outstanding | not ported; see `still-to-port.md` |
| `HarpNotesRepo` | outstanding | not ported; see `still-to-port.md` |
| `HarpStringsRepo` | outstanding | not ported; see `still-to-port.md` |
| `HoleJarBonusRepo` | outstanding | not ported; see `still-to-port.md` |
| `HoleJarRepo` | outstanding | not ported; see `still-to-port.md` |
| `InfiniteTerritoryRepo` | outstanding | not ported; see `still-to-port.md` |
| `IslandInfoRepo` | outstanding | not ported; see `still-to-port.md` |
| `ItemSetRepo` | outstanding | not ported; see `still-to-port.md` |
| `JadeUpgradeRepo` | outstanding | not ported; see `still-to-port.md` |
| `JewelRepo` | outstanding | not ported; see `still-to-port.md` |
| `KeychainBonusRepo` | outstanding | not ported; see `still-to-port.md` |
| `LegendTalentsRepo` | outstanding | not ported; see `still-to-port.md` |
| `MapDataRepo` | outstanding | not ported; see `still-to-port.md` |
| `MapPortalsRepo` | outstanding | not ported; see `still-to-port.md` |
| `MarketInfoRepo` | outstanding | not ported; see `still-to-port.md` |
| `MealRepo` | outstanding | not ported; see `still-to-port.md` |
| `MeasurementRepo` | outstanding | not ported; see `still-to-port.md` |
| `MeritocratyBonusRepo` | outstanding | not ported; see `still-to-port.md` |
| `MonumentRepo` | outstanding | not ported; see `still-to-port.md` |
| `NinjaItemRepo` | outstanding | not ported; see `still-to-port.md` |
| `NinjaUpgradeRepo` | outstanding | not ported; see `still-to-port.md` |
| `OrionMegafeatherRepo` | outstanding | not ported; see `still-to-port.md` |
| `PetGeneRepo` | outstanding | not ported; see `still-to-port.md` |
| `PetRepo` | outstanding | not ported; see `still-to-port.md` |
| `PetStatRepo` | outstanding | not ported; see `still-to-port.md` |
| `PetUpgradeRepo` | outstanding | not ported; see `still-to-port.md` |
| `PoppyMegafishRepo` | outstanding | not ported; see `still-to-port.md` |
| `PostOfficeRepo` | outstanding | not ported; see `still-to-port.md` |
| `PostOfficeUpgradesRepo` | outstanding | not ported; see `still-to-port.md` |
| `PrayerRepo` | outstanding | not ported; see `still-to-port.md` |
| `RecipeRepo` | outstanding | not ported; see `still-to-port.md` |
| `SedimentRepo` | outstanding | not ported; see `still-to-port.md` |
| `SeedInfoRepo` | outstanding | not ported; see `still-to-port.md` |
| `ShrineRepo` | outstanding | not ported; see `still-to-port.md` |
| `SigilRepo` | outstanding | not ported; see `still-to-port.md` |
| `SkullShopRepo` | outstanding | not ported; see `still-to-port.md` |
| `SlabItemSortRepo` | outstanding | not ported; see `still-to-port.md` |
| `SourceRepo` | outstanding | not ported; see `still-to-port.md` |
| `StarSignsRepo` | renamed | emitted as `StarSignRepo` |
| `StudyRepo` | outstanding | not ported; see `still-to-port.md` |
| `SubTableRepo` | outstanding | not ported; see `still-to-port.md` |
| `SummonEnemyBonusRepo` | outstanding | not ported; see `still-to-port.md` |
| `SummonEnemyRepo` | outstanding | not ported; see `still-to-port.md` |
| `SummonUnitRepo` | outstanding | not ported; see `still-to-port.md` |
| `SummonUpgradeRepo` | outstanding | not ported; see `still-to-port.md` |
| `TalentNameRepo` | renamed | emitted as `TalentDetailRepo` |
| `TaskDescriptionRepo` | outstanding | not ported; see `still-to-port.md` |
| `TaskShopDescRepo` | outstanding | not ported; see `still-to-port.md` |
| `TaskUnlocksRepo` | outstanding | not ported; see `still-to-port.md` |
| `TerritoryFightRepo` | outstanding | not ported; see `still-to-port.md` |
| `TomeRepo` | outstanding | not ported; see `still-to-port.md` |
| `TrapBoxRepo` | outstanding | not ported; see `still-to-port.md` |
| `UpgradeVaultRepo` | outstanding | not ported; see `still-to-port.md` |
| `UsesRepo` | outstanding | not ported; see `still-to-port.md` |
| `VoteBonusRepo` | outstanding | not ported; see `still-to-port.md` |
| `WeeklyActionRepo` | outstanding | not ported; see `still-to-port.md` |
| `WeeklyShopRepo` | outstanding | not ported; see `still-to-port.md` |
| `ZenithMarketRepo` | outstanding | not ported; see `still-to-port.md` |

## Interfaces where one field left and one arrived

The same type, in the same interface. Two unrelated changes look identical, so this is a place to look rather than a finding; the value comparison above settles which of them are renames.

| Interface | Theirs | Ours | Type |
| --- | --- | --- | --- |
| `BellActionModel` | `actionType` | `name` | `string` |
| `DropTableModel` | `subTable` | `name` | `string` |
| `GamingPaletteModel` | `x9` | `filler` | `number` |
| `MapNameModel` | `intName` | `internalName` | `string` |

## Repositories

67 in both.

**Only ours (182)**

`AccountWideQuestRepo`, `AlchemyBubbleRepo`, `AlchemySigilRepo`, `AlchemyVialLevelRepo`, `AlchemyVialRepo`, `AnvilPointCostRepo`, `AnvilProductionRepo`, `AnvilRecipeRepo`, `ArcadeRewardRepo`, `ArmoryUpgradeRepo`, `AssetRepo`, `BallotBonusRepo`, `BehaviourRepo`, `BellMethodRepo`, `BogLogGuessRepo`, `BolaiaStudyRepo`, `BraveryEnemyRepo`, `BraveryLineRepo`, `BreedingArenaBonusRepo`, `BreedingGeneRepo`, `BreedingInfiniteTerritoryRepo`, `BreedingPetRepo`, `BreedingPetStatRepo`, `BreedingTerritoryFightRepo`, `BreedingUpgradeRepo`, `BubbaBonusRepo`, `CardPackRepo`, `CarryCapacityRepo`, `CharacterSlotRepo`, `ClamworksPromotionRepo`, `ClamworksUpgradeRepo`, `CompanionBundleRepo`, `CompanionLegacyOddsFacts`, `CompanionOddsRepo`, `CompanionPoolRepo`, `CompassTitanRepo`, `ConstructionBuildingRepo`, `ConstructionCogBoostAreaRepo`, `ConstructionFlagRequirementRepo`, `ConstructionShrineRepo`, `CookingMealRepo`, `CoralKidUpgradeRepo`, `CoralReefFishRepo`, `CoveUpgradeRepo`, `CrossoverRewardRepo`, `DailyDigRepo`, `DancingCoralUpgradeRepo`, `DeathNoteMonsterRepo`, `DenAmplifierRepo`, `DialogueLineRepo`, `DisplayNameRepo`, `DivinityGodRepo`, `DropTableSourceRepo`, `DungeonEnemyRepo`, `DungeonEnhancementRepo`, `DungeonFlurboShopRepo`, `DungeonItemRepo`, `DungeonJobRepo`, `DungeonKeychainBonusRepo`, `DungeonPassiveRepo`, `DungeonRoomRepo`, `DungeonTraitRepo`, `EquinoxChallengeRepo`, `EquinoxUpgradeRepo`, `EquipmentSetMemberRepo`, `EquipmentSetRepo`, `EtcBonusRepo`, `EventBoxDropRepo`, `EventBoxRepo`, `EventMinigamePrizeRepo`, `EventShopLineupRepo`, `EventShopUpgradeRepo`, `ExoticMarketUpgradeRepo`, `FarmingLandRankUpgradeRepo`, `FarmingMarketUpgradeRepo`, `FarmingSeedRepo`, `FarmingStickerRepo`, `FishingPoolRepo`, `ForgeUpgradeRepo`, `GameAttributeRepo`, `GameClassRepo`, `GamingImportRepo`, `GamingMutationRepo`, `GamingPaletteTipRepo`, `GamingSuperbitRepo`, `GemShopItemRepo`, `GuildIconRepo`, `GuildTaskRepo`, `HarpNoteRepo`, `HarpStringRepo`, `HoleMeasurementRepo`, `ItemCodeGrantRepo`, `ItemEquipNoteRepo`, `ItemSourceRepo`, `ItemUsageRepo`, `ItemUseOutcomeRepo`, `JadeEmporiumUpgradeRepo`, `JarCollectibleRepo`, `JarTypeRepo`, `JusticeCaseRepo`, `LabChipRepo`, `LabJewelRepo`, `LegendTalentRepo`, `MainQuestRepo`, `MapLayoutRepo`, `MapPortalRepo`, `MapRepo`, `MapSceneRepo`, `MeritocracyBonusRepo`, `MineheadOpponentRepo`, `MineheadUpgradeRepo`, `MonsterDropRepo`, `MonsterMapRepo`, `MonsterRepo`, `MonumentRewardRepo`, `MonumentUnlockRepo`, `NpcHeadRepo`, `ObolRarityRepo`, `ObolShapeRepo`, `ObolSlotRepo`, `OccurrenceRepo`, `OrbletMarketUpgradeRepo`, `OrionBonusRepo`, `OrionFeatherRepo`, `PenPalsBonusRepo`, `PoppyBonusRepo`, `PostOfficeBoxUpgradeRepo`, `PostOfficeOrderRepo`, `RandoListo2Repo`, `RandomEventRewardRepo`, `ResearchPostyNoteRepo`, `ResearchShapeRepo`, `RiftBonusRepo`, `RiftConstructMasteryRepo`, `RiftMonsterRepo`, `RiftSkillMasteryRepo`, `RiftTaskRepo`, `RoyalResourceRepo`, `RunningEventRepo`, `SailingArtifactRepo`, `SailingCaptainBonusRepo`, `SailingIslandRepo`, `SkillRepo`, `SkullShopItemRepo`, `SlabItemOrderRepo`, `SneakingFloorRepo`, `SneakingItemRepo`, `SneakingMasteryRepo`, `SneakingTwinRepo`, `SneakingUpgradeRepo`, `SpelunkingAmberRepo`, `SpelunkingHaulRepo`, `StampBonusIndexRepo`, `StarChartConstellationRepo`, `StarSignRepo`, `StatBonusRepo`, `SteamAchievementRepo`, `SteamAchievementRewardRepo`, `SummoningBattleRepo`, `SummoningUnitRepo`, `SummoningUpgradeRepo`, `TalentDetailRepo`, `TalentEnhancementRepo`, `TalentLibraryVipRepo`, `TalentRepo`, `TaskRepo`, `TaskShopUpgradeRepo`, `TaskUnlockRepo`, `TextMarkReadoutRepo`, `TomeBonusRepo`, `TomeLineRepo`, `TrappingCritterRepo`, `TrappingTrapBoxRepo`, `VaultUpgradeRepo`, `WeeklyBossActionRepo`, `WeeklyBossShopRepo`, `WellSedimentRepo`, `WorshipPrayerRepo`, `WorshipTotemRepo`, `WorshipTowerTraitRepo`, `WorshipWaveRepo`, `ZenithMarketUpgradeRepo`

**Only theirs (94)**

`AmplifierStoneRepo`, `AnvilRepo`, `ArenaBonusRepo`, `ArtifactRepo`, `BellImprovementRepo`, `BubbaCharismaBonusRepo`, `BubbaMegafleshRepo`, `BubbleRepo`, `BuildingRepo`, `ButtonBonusRepo`, `CaptainBonusRepo`, `ChipRepo`, `ClamworksBonusRepo`, `ConstellationsRepo`, `CourtCaseRepo`, `CritterRepo`, `CustomSourceRepo`, `DancingCoralBonusRepo`, `DreamChallengeRepo`, `DreamUpgradeRepo`, `DungEnemyRepo`, `DungEnhanceRepo`, `DungItemRepo`, `DungPassivesRepo`, `DungTraitRepo`, `EctBonusRepo`, `EnemyDetailsRepo`, `EnemyTableRepo`, `EquipmentSetsRepo`, `EventShopBonusRepo`, `FeatherRepo`, `FishPoolRepo`, `FlurboShopRepo`, `FountainCurrencyRepo`, `GamingSuperbitsRepo`, `GemShopRepo`, `GodInfoRepo`, `HarpNotesRepo`, `HarpStringsRepo`, `HoleJarBonusRepo`, `HoleJarRepo`, `InfiniteTerritoryRepo`, `IslandInfoRepo`, `ItemSetRepo`, `JadeUpgradeRepo`, `JewelRepo`, `KeychainBonusRepo`, `LegendTalentsRepo`, `MapDataRepo`, `MapPortalsRepo`, `MarketInfoRepo`, `MealRepo`, `MeasurementRepo`, `MeritocratyBonusRepo`, `MonumentRepo`, `NinjaItemRepo`, `NinjaUpgradeRepo`, `OrionMegafeatherRepo`, `PetGeneRepo`, `PetRepo`, `PetStatRepo`, `PetUpgradeRepo`, `PoppyMegafishRepo`, `PostOfficeRepo`, `PostOfficeUpgradesRepo`, `PrayerRepo`, `RecipeRepo`, `SedimentRepo`, `SeedInfoRepo`, `ShrineRepo`, `SigilRepo`, `SkullShopRepo`, `SlabItemSortRepo`, `SourceRepo`, `StarSignsRepo`, `StudyRepo`, `SubTableRepo`, `SummonEnemyBonusRepo`, `SummonEnemyRepo`, `SummonUnitRepo`, `SummonUpgradeRepo`, `TalentNameRepo`, `TaskDescriptionRepo`, `TaskShopDescRepo`, `TaskUnlocksRepo`, `TerritoryFightRepo`, `TomeRepo`, `TrapBoxRepo`, `UpgradeVaultRepo`, `UsesRepo`, `VoteBonusRepo`, `WeeklyActionRepo`, `WeeklyShopRepo`, `ZenithMarketRepo`

## Interfaces

108 in both.

**Only ours (210)**

`AccountWideQuestModel`, `AlchemyBubbleModel`, `AlchemySigilModel`, `AlchemyVialLevelModel`, `AlchemyVialModel`, `AnvilPointCostModel`, `ArcadeRewardModel`, `ArmoryUpgradeModel`, `AssetModel`, `BallotBonusModel`, `BehaviourBlockModel`, `BehaviourEventModel`, `BehaviourModel`, `BehaviourSettingModel`, `BellMethodModel`, `BogLogGuessModel`, `BolaiaStudyModel`, `BraveryEnemyModel`, `BraveryLineModel`, `BreedingArenaBonusModel`, `BreedingGeneModel`, `BreedingInfiniteTerritoryModel`, `BreedingPetModel`, `BreedingPetStatModel`, `BreedingShinyBonusModel`, `BreedingTerritoryEnemyModel`, `BreedingTerritoryFightModel`, `BreedingUpgradeModel`, `BubbaBonusModel`, `CardModel`, `CardPackOutcomeModel`, `CarryCapacityBagModel`, `CharacterSlotModel`, `ClamworksPromotionModel`, `ClamworksUpgradeModel`, `ColosseumEnemyModel`, `CompanionBundleModel`, `CompanionLegacyOddsModel`, `CompanionOddsModel`, `CompanionPoolModel`, `CompassTitanModel`, `ConstructionBuildingModel`, `ConstructionCogBoostAreaModel`, `ConstructionFlagRequirementModel`, `ConstructionShrineModel`, `CookingMealModel`, `CoralKidUpgradeModel`, `CoralReefFishModel`, `CoveUpgradeModel`, `CrossoverDropModel`, `CrossoverRewardModel`, `DailyDigDropModel`, `DailyDigKindModel`, `DancingCoralUpgradeModel`, `DeathNoteMobModel`, `DenAmplifierModel`, `DetailedComponentModel`, `DisplayNameModel`, `DivinityGodModel`, `DropTableSourceEntryModel`, `DropTableSourceModel`, `DungeonEnemyModel`, `DungeonEnhancementModel`, `DungeonFlurboShopModel`, `DungeonItemModel`, `DungeonJobModel`, `DungeonKeychainBonusModel`, `DungeonKeychainBonusesModel`, `DungeonPassiveModel`, `DungeonPassiveSetModel`, `DungeonRoomModel`, `DungeonTraitSetModel`, `EquinoxChallengeModel`, `EquinoxUpgradeModel`, `EquipmentSetModel`, `EventBoxCapRewardModel`, `EventBoxDropModel`, `EventBoxLevelStepModel`, `EventBoxOutcomeModel`, `EventBoxSlotCapModel`, `EventEpochModel`, `EventJackpotPityStartModel`, `EventMinigamePrizeItemModel`, `EventMinigamePrizeModel`, `EventShopLineupSlotModel`, `EventShopUpgradeModel`, `EventTokenModel`, `ExoticMarketUpgradeModel`, `FarmingLandRankUpgradeModel`, `FarmingMarketUpgradeModel`, `FarmingSeedModel`, `FarmingStickerModel`, `FishingPoolEntryModel`, `FishingToolkitItemModel`, `FoodItemModel`, `ForgeUpgradeModel`, `GameAttributeEntryModel`, `GameAttributeModel`, `GameClassModel`, `GamingImportModel`, `GamingMutationModel`, `GamingPaletteTipModel`, `GuildIconModel`, `GuildTaskModel`, `HoleMeasurementModel`, `ItemCodeGrantModel`, `ItemCodeGrantsModel`, `ItemDetailModel`, `ItemEquipNoteModel`, `ItemSourceModel`, `ItemSourcesModel`, `ItemUsageModel`, `ItemUseOutcomeModel`, `ItemUsesModel`, `JadeEmporiumUpgradeModel`, `JarCollectibleModel`, `JarTypeModel`, `JusticeCaseModel`, `LabChipModel`, `LabJewelModel`, `MainQuestLineModel`, `MapCreatedActorModel`, `MapLayerModel`, `MapLayoutModel`, `MapModel`, `MapPlacedActorModel`, `MapRegionModel`, `MapSceneModel`, `MapTransitionModel`, `MeritocracyBonusModel`, `MineheadOpponentModel`, `MonsterModel`, `MonumentRewardModel`, `NamedIndexModel`, `NpcCustomRequirementModel`, `NpcPlaceModel`, `ObolSlotModel`, `OccurrenceModel`, `OrbletMarketUpgradeModel`, `OrionBonusModel`, `OrionFeatherModel`, `OwlUpgradeModel`, `PenPalsBonusModel`, `PoppyBonusModel`, `PostOfficeBoxModel`, `PostOfficeExtraModel`, `PostOfficeOrderModel`, `PostOfficePartModel`, `RandomEventRewardModel`, `ResearchPostyNoteModel`, `ResearchShapeModel`, `RiftBonusModel`, `RiftConstructMasteryModel`, `RiftMonsterModel`, `RiftSkillMasteryModel`, `RiftTaskModel`, `RollRangeModel`, `RoyalResourceModel`, `RunningEventModel`, `SailingArtifactModel`, `SailingCaptainBonusModel`, `SailingIslandModel`, `ScalingModel`, `SkillModel`, `SkullShopItemModel`, `SlabItemModel`, `SneakingCharmModel`, `SneakingFloorModel`, `SneakingGemstoneModel`, `SneakingHandItemModel`, `SneakingHatModel`, `SneakingItemModel`, `SneakingLootModel`, `SneakingMasteryModel`, `SneakingPristineCharmModel`, `SneakingSymbolModel`, `SneakingTwinModel`, `SneakingUpgradeModel`, `SpelunkingAmberModel`, `SpelunkingChapterBonusModel`, `SpelunkingHaulModel`, `StampBonusIndexModel`, `StarChartConstellationModel`, `StatBonusGrantModel`, `StatBonusModel`, `SteamAchievementModel`, `SteamAchievementRewardModel`, `SummoningBattleModel`, `SummoningUnitModel`, `SummoningUpgradeModel`, `TalentDetailModel`, `TalentEnhancementModel`, `TalentLibraryVipModel`, `TaskModel`, `TaskShopEntryModel`, `TextMarkReadingModel`, `TextMarkReadoutModel`, `TomeBonusModel`, `TomeLineModel`, `TrappingCritterModel`, `VaultUpgradeModel`, `VendorStockModel`, `WeeklyBossActionModel`, `WeeklyBossShopModel`, `WellSedimentModel`, `WorshipPrayerModel`, `WorshipTotemModel`, `WorshipTowerTraitModel`, `WorshipWaveModel`, `ZenithMarketUpgradeModel`

**Only theirs (149)**

`ACItemModel`, `AmplifierStoneModel`, `ArenaBonusModel`, `ArtifactModel`, `BaseNinjaItemModel`, `BellImprovementModel`, `BonusItemModel`, `BubbaCharismaBonusModel`, `BubbaMegafleshModel`, `BubbleModel`, `BuildModel`, `BuildTabModel`, `BuildTalentModel`, `BuildingModel`, `ButtonBonusModel`, `CaptainBonusModel`, `CardDataModel`, `CardDropModel`, `CaseOutcomeModel`, `CauldronModel`, `ChapterBonusModel`, `ChipModel`, `ClamworksBonusModel`, `ClickerMegarewardModel`, `ClickerUpgradeModel`, `CoinDropModel`, `CoinRewardModel`, `ColEnemyModel`, `ColWaveModel`, `CollectionModelModel`, `CommonItemModel`, `ComponentBaseModel`, `ConstellationModel`, `ConsumableItemModel`, `CourtCaseModel`, `CritterModel`, `CropComponentModel`, `CustomQuestModel`, `CustomReqModel`, `DancingCoralBonusModel`, `DetRecipeComponentModel`, `DreamChallengeModel`, `DreamUpgradeModel`, `DungEnemyModel`, `DungEnhanceModel`, `DungItemModel`, `DungPassiveModel`, `DungPassivesModel`, `DungSetModel`, `DungTraitModel`, `EctBonusModel`, `EnemyDetailsModel`, `EquipItemModel`, `EquipmentSetsModel`, `EventShopBonusModel`, `ExpRewardModel`, `FeatherModel`, `FishPoolModel`, `FishingTKItemModel`, `FlurboShopModel`, `FountainCurrencyModel`, `GodInfoModel`, `HoleJarBonusModel`, `HoleJarModel`, `InfiniteTerritoryModel`, `IslandInfoModel`, `ItemDropModel`, `ItemQuestModel`, `ItemRequirementModel`, `ItemVendorsModel`, `JadeComponentModel`, `JadeUpgradeModel`, `JewelModel`, `KeychainBonusModel`, `KeychainBonusesModel`, `LiquidComponentModel`, `MarketInfoModel`, `MealComponentModel`, `MealModel`, `MeasurementModel`, `MeasurementTypeModel`, `MeritocratyBonusModel`, `MiscUpgradeModel`, `MonumentBonusModel`, `MonumentModel`, `NinjaItemModel`, `NinjaPristineCharmModel`, `NinjaSymbolModel`, `NinjaTrinketModel`, `NinjaUpgradeModel`, `NinjaWeaponModel`, `NoteModel`, `NpcNoteModel`, `OrionMegafeatherModel`, `OrionUpgradeModel`, `PartModel`, `PetGeneModel`, `PetModel`, `PetStatModel`, `PetUpgradeModel`, `PoppyMegafishModel`, `PoppyUpgradeModel`, `PostOfficeModel`, `PostOfficeUpgradesModel`, `PrayerModel`, `QtylessComponentModel`, `QuestItemModel`, `RecipeDropModel`, `RecipeRewardModel`, `SailTreasureComponentModel`, `SedimentModel`, `SeedInfoModel`, `ShinyBonusModel`, `ShrineModel`, `SigilModel`, `SkullShopModel`, `SlabItemSortModel`, `SoulComponentModel`, `SourceModel`, `SourcesModel`, `SpiceComponentModel`, `StatItemModel`, `StorageOrdersModel`, `StudyModel`, `SubTableDropModel`, `SubTableModel`, `SubTablesModel`, `SummonComponentModel`, `SummonEnemyBonusModel`, `SummonEnemyModel`, `SummonUnitModel`, `SummonUpgradeModel`, `TalentDropModel`, `TalentNameModel`, `TalentRewardModel`, `TaskDescriptionModel`, `TaskShopDescModel`, `TerritoryEnemyModel`, `TerritoryFightModel`, `TomeModel`, `UpgradeVaultItemModel`, `UpgradeVaultModel`, `UseModel`, `UsesModel`, `VendorsModel`, `VoteBonusModel`, `WeeklyActionModel`, `WeeklyShopModel`, `ZenithMarketModel`

## Enums

6 in both.

**Only ours (13)**

`AssetKindEnum`, `BonusRouteEnum`, `ComponentKindEnum`, `DecidedByEnum`, `DropKindEnum`, `DropRouteEnum`, `MarkVerdictEnum`, `NamedByEnum`, `NinjaItemKindEnum`, `PlacementEvidenceEnum`, `SourceKindEnum`, `SourceNamedByEnum`, `UseKindEnum`

**Only theirs (12)**

`AFKTypeEnum`, `CaseOutcomeTypeEnum`, `CosmoTypeEnum`, `CourtCheckTypeEnum`, `EnemyTypeEnum`, `ExpTypeEnum`, `NinjaItemTypeEnum`, `PoolTypeEnum`, `QuestTypeEnum`, `RandoListDescriptionsEnum`, `SedimentTypeEnum`, `TomeScalingEnum`

## Interfaces whose fields moved

105 of them.

### `AchievementModel`

- only ours: `quantity`, `description`
- only theirs: `qty`, `desc`
- `name`: `string` -> `GameText`
- `rewards`: `string` -> `GameText`

### `ActiveTalentModel`

- only ours: `k`, `d`, `afkRange`, `afkType`, `afkActivity`
- only theirs: `K`, `D`, `AFKrange`, `AFKtype`, `AFKactivity`
- `name`: `string` -> `GameText`

### `AnvilProduceModel`

- only ours: `levelRequirement`, `slot`, `displayName`
- only theirs: `no`, `levelReq`

### `ArcadeBonusModel`

- only ours: `scaling`
- only theirs: `x1`, `x2`, `func`, `barType`
- `effect`: `string` -> `GameText`
- `type`: `string` -> `GameText`
- `lvlUpText`: `string` -> `GameText`

### `ArmourItemModel`

- only ours: `kind`, `craftCategory`, `levelReqToCraft`, `levelReqToEquip`, `itemClass`, `weaponPower`, `strength`, `agility`, `wisdom`, `luck`, `defence`, `misc1`, `misc2`, `upgradeSlotsLeft`, `skill`, `skillPower`
- only theirs: `Skill`, `Skill_Power`, `lvReqToCraft`, `lvReqToEquip`, `Class`, `Weapon_Power`, `STR`, `AGI`, `WIS`, `LUK`, `Defence`, `miscUp1`, `miscUp2`, `Upgrade_Slots_Left`
- `displayName`: `string` -> `GameText`

### `AtomColliderModel`

- `name`: `string` -> `GameText`
- `desc`: `string` -> `GameText`

### `BaseItemModel`

- only ours: `kind`, `craftCategory`
- `displayName`: `string` -> `GameText`

### `BellActionModel`

- only ours: `name`
- only theirs: `actionType`

### `BellBonusModel`

- `description`: `string` -> `GameText`
- `value`: `string` -> `number`

### `BigFishBonusModel`

- only ours: `description`, `maxBonus`, `costExponent`
- only theirs: `desc`, `x0`, `x1`, `filler`
- `name`: `string` -> `GameText`

### `BonusMapModel`

- `bonus`: `string` -> `GameText`

### `BossAttackModel`

- only ours: `index`

### `BossDetailsModel`

- only ours: `internalName`, `displayName`

### `BribeModel`

- `name`: `string` -> `GameText`
- `desc`: `string` -> `GameText`
- `type`: `string` -> `GameText`
- `intName`: `string` -> `GameText`
- `amount`: `number` -> `GameText`

### `BubbaGiftModel`

- only ours: `index`, `description`, `bonus`
- only theirs: `desc`, `value`
- `name`: `string` -> `GameText`

### `BubbaUpgradeModel`

- only ours: `costMultiplier`, `unreadColumn5`, `unreadColumn6`
- only theirs: `x0`, `x2`, `x3`
- `name`: `string` -> `GameText`
- `description`: `string` -> `GameText`

### `ButtonTaskModel`

- only ours: `scaling`, `filler`, `cycles`
- only theirs: `baseRequirement`, `scalingType`, `scalingValue`, `x4`, `cycleIndexes`
- `description`: `string` -> `GameText`

### `CardDropChanceModel`

- only ours: `displayName`

### `CardItemModel`

- only ours: `kind`, `craftCategory`
- `displayName`: `string` -> `GameText`
- `cardData`: `CardDataModel` -> `CardModel`

### `CardSetModel`

- only ours: `name`
- `bonus`: `string` -> `GameText`

### `CarryBagItemModel`

- only ours: `kind`, `craftCategory`
- `displayName`: `string` -> `GameText`

### `ChestItemModel`

- only ours: `kind`, `craftCategory`
- `displayName`: `string` -> `GameText`

### `ColosseumModel`

- only ours: `entryMap`, `entryNode`, `arenaMap`, `c1Node`, `c2Node`, `c3Node`, `c1X`, `c2X`, `c3X`
- only theirs: `map`, `node`, `colMap`, `bronzeNode`, `silverNode`, `goldNode`, `bronzeX`, `silverX`, `goldX`
- `waves`: `ColWaveModel[]` -> `ColosseumEnemyModel[][]`

### `CompanionModel`

- only ours: `spriteOffsetY`, `largeSpriteOffsetY`, `spriteOffsetX`, `recycleCrystals`, `tournamentPower`, `upgradeCost`, `tournamentPowerPlus`, `order`, `pool`, `group`, `band`, `bundle`, `chances`, `displayName`
- only theirs: `x1`, `x2`, `x3`, `x4`, `x5`, `x6`, `x7`
- `desc`: `string` -> `GameText`

### `CompassUpgradeModel`

- only ours: `costScaling`, `unreadColumn6`, `mapX`, `mapY`, `circleShaped`, `path`, `group`
- only theirs: `costMult`, `x2`, `x3`, `x4`, `x5`, `x6`, `upgradeType`
- `name`: `string` -> `GameText`
- `description`: `string` -> `GameText`

### `ComponentModel`

- only ours: `kind`

### `CoralReefUpgradeModel`

- only ours: `maxLevel`, `costBase`, `costScaling`, `descriptionWidth`, `backgroundX`, `backgroundY`, `levelX`, `levelY`, `levelOffsetX`, `levelOffsetY`, `descriptionX`, `descriptionY`
- only theirs: `x0`, `x1`, `x2`, `x3`, `x4`, `x5`, `x6`, `x7`, `x8`, `x9`, `x10`, `x11`
- `desc`: `string` -> `GameText`

### `CosmoUpgradeModel`

- only ours: `group`, `index`, `bonusPerLevel`, `description`, `enhanceMaxLevel`
- only theirs: `perLvl`, `zero`, `desc`, `cosmoType`, `maxEnhance`
- `name`: `string` -> `GameText`

### `DescItemModel`

- only ours: `kind`, `craftCategory`
- `displayName`: `string` -> `GameText`

### `DetDropModel`

- only ours: `route`, `table`, `rolls`

### `DetDropsModel`

- only ours: `item`, `displayName`

### `DetailedRecipeModel`

- only ours: `steps`, `totals`
- only theirs: `detRecipe`, `detRecipeTotals`

### `DialogueLineModel`

- only ours: `speaker`, `group`, `index`, `text`
- only theirs: `Type`, `DialogueText`, `NextIndex`, `Name`

### `DivinityStyleModel`

- `name`: `string` -> `GameText`
- `desc`: `string` -> `GameText`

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

### `FishingToolkitModel`

- only ours: `displayName`
- `name`: `string` -> `GameText`

### `FountainUpgradeModel`

- only ours: `group`, `unlockedBy`, `position`, `currency`
- only theirs: `waterIndex`, `prerequisiteIndex`, `uiPosition`, `costCurrencyIndex`, `marbleizeEligible`
- `name`: `string` -> `GameText`
- `description`: `string` -> `GameText`

### `GambitBonusModel`

- only ours: `value`, `growsWithPoints`, `note`
- only theirs: `x0`, `x1`, `name`
- `description`: `string` -> `GameText`

### `GamingBoxModel`

- `name`: `string` -> `GameText`
- `desc`: `string` -> `GameText`

### `GamingPaletteModel`

- only ours: `filler`
- only theirs: `x9`
- `name`: `string` -> `GameText`
- `bonus`: `string` -> `GameText`

### `GamingSuperbitModel`

- only ours: `costMantissa`, `costExponent`
- only theirs: `x1`, `x2`
- `description`: `string` -> `GameText`
- `name`: `string` -> `GameText`

### `GamingUpgradeModel`

- only ours: `unreadColumn1`, `unreadColumn2`, `unreadColumn3`, `unreadColumn4`
- only theirs: `x1`, `x2`, `x3`, `x4`
- `name`: `string` -> `GameText`
- `desc`: `string` -> `GameText`

### `GemShopItemModel`

- only ours: `item`, `shopName`, `description`, `purchaseIndex`, `quantity`, `tab`, `slot`
- only theirs: `name`, `mtxName`, `itemDisplayName`, `desc`, `no`, `qty`

### `GoldenFoodItemModel`

- only ours: `kind`, `craftCategory`
- `displayName`: `string` -> `GameText`

### `GrimoireUpgradeModel`

- only ours: `baseCost`, `costScaling`, `maxLevel`, `unlockRequirement`, `hasTooltip`, `costType`, `unreadColumn7`, `unreadColumn8`
- only theirs: `base_cost`, `scaling_factor`, `x1`, `max_level`, `unlock_req`, `x2`, `has_tooltip`, `tooltip_text`
- `name`: `string` -> `GameText`
- `description`: `string` -> `GameText`

### `GuildBonusModel`

- only ours: `scaling`
- only theirs: `x1`, `x2`, `func`
- `name`: `string` -> `GameText`
- `bonus`: `string` -> `GameText`

### `HarpNoteModel`

- only ours: `index`, `name`
- only theirs: `noteId`, `noteName`

### `HarpStringModel`

- only ours: `index`, `strumEffect`, `levelBonus`, `levelBonusPerLevel`
- only theirs: `stringId`, `stringLetter`, `description`, `multiplier`

### `HoleBuildingModel`

- only ours: `frame`, `costResource`, `flatCost`, `flatCostApplies`, `description`, `position`
- only theirs: `squareImageType`, `costType`, `baseCost`, `costCalcType`, `desc`, `order`
- `name`: `string` -> `GameText`

### `InvBagItemModel`

- only ours: `kind`, `craftCategory`
- `displayName`: `string` -> `GameText`

### `ItemModel`

- only ours: `internalName`, `displayName`, `specific`, `slabOrder`
- only theirs: `item`, `notes`, `vendors`, `anvilProduction`, `detDrops`, `slabSort`
- `sources`: `SourcesModel` -> `ItemSourceModel[]`

### `ItemSetModel`

- only ours: `key`, `item`, `setName`, `slot`, `members`, `toolsNeeded`, `weaponsNeeded`, `bonus`, `effect`, `displayName`
- only theirs: `set`

### `KeychainItemModel`

- only ours: `kind`, `craftCategory`, `levelReqToCraft`, `levelReqToEquip`, `itemClass`, `weaponPower`, `strength`, `agility`, `wisdom`, `luck`, `defence`, `misc1`, `misc2`, `upgradeSlotsLeft`
- only theirs: `lvReqToCraft`, `lvReqToEquip`, `Class`, `Weapon_Power`, `STR`, `AGI`, `WIS`, `LUK`, `Defence`, `miscUp1`, `miscUp2`, `Upgrade_Slots_Left`
- `displayName`: `string` -> `GameText`

### `LabBonusModel`

- only ours: `number`, `reach`
- only theirs: `no`, `range`
- `name`: `string` -> `GameText`
- `description`: `string` -> `GameText`

### `LampWishModel`

- only ours: `baseCost`, `costIncrement`, `unreadColumn3`
- only theirs: `x1`, `x2`, `x3`
- `name`: `string` -> `GameText`
- `desc`: `string` -> `GameText`

### `LegendTalentModel`

- only ours: `unreadColumn3`
- only theirs: `x3`
- `name`: `string` -> `GameText`
- `bonus`: `string` -> `GameText`
- `description`: `string` -> `GameText`

### `MapDataModel`

- only ours: `displayName`

### `MapInfoModel`

- only ours: `worldMapLabelX`, `worldMapLabelY`

### `MapNameModel`

- only ours: `internalName`
- only theirs: `intName`
- `name`: `string` -> `GameText`

### `MonumentUnlockModel`

- only ours: `monument`, `monumentName`, `position`, `hoursRequired`
- only theirs: `index`, `hours_required`
- `description`: `string` -> `GameText`

### `NpcHeadModel`

- only ours: `kind`, `birthWeight`, `starSign`, `mothersMaidenName`
- only theirs: `noQuest`, `type`, `notes`

### `NpcModel`

- only ours: `internalName`, `name`, `derivedMaps`
- `quests`: `Record<string` -> `QuestModel[]`

### `ObolItemModel`

- only ours: `kind`, `craftCategory`, `levelReqToCraft`, `levelReqToEquip`, `itemClass`, `weaponPower`, `strength`, `agility`, `wisdom`, `luck`, `defence`, `misc1`, `misc2`, `upgradeSlotsLeft`, `skill`, `skillPower`
- only theirs: `Skill`, `Skill_Power`, `lvReqToCraft`, `lvReqToEquip`, `Class`, `Weapon_Power`, `STR`, `AGI`, `WIS`, `LUK`, `Defence`, `miscUp1`, `miscUp2`, `Upgrade_Slots_Left`
- `displayName`: `string` -> `GameText`

### `OreItemModel`

- only ours: `kind`, `craftCategory`
- `displayName`: `string` -> `GameText`

### `PostOfficeUpgradeModel`

- only ours: `scaling`
- only theirs: `x1`, `x2`, `func`
- `bonus`: `string` -> `GameText`

### `QuestModel`

- only ours: `index`, `internalName`, `name`, `difficulty`, `text`, `consumeItems`, `inventorySpacesNeeded`, `noSpaceIndex`, `itemRequirements`, `customRequirements`, `rewards`, `accountWide`, `mainStory`
- only theirs: `ConsumeItems`, `InventorySpacesNeeded`, `NoSpaceIndex`, `Rewards`, `QuestName`, `Difficulty`, `note`, `Type`, `DialogueText`, `NextIndex`, `Name`

### `QuestNameModel`

- only ours: `npc`, `dialogueIndex`, `internalName`, `reclaimable`
- `name`: `string` -> `GameText`

### `RandoListModel`

- only ours: `index`, `name`

### `RecipeModel`

- only ours: `internalName`, `components`, `displayName`, `craftNumber`
- only theirs: `intID`, `recipe`, `no`, `recipeFrom`

### `RefineryCostModel`

- only ours: `name`, `displayName`
- `cost`: `ComponentBaseModel[]` -> `ComponentModel[]`

### `ResearchGridBonusModel`

- only ours: `square`, `unreadColumn3`, `unreadColumn4`, `bonus`
- only theirs: `index`, `x3`, `x4`, `description`
- `name`: `string` -> `GameText`

### `SaltLickModel`

- only ours: `displayName`
- `item`: `string` -> `GameText`
- `desc`: `string` -> `GameText`

### `SkullItemModel`

- only ours: `kind`, `craftCategory`, `levelReqToCraft`, `levelReqToEquip`, `itemClass`, `weaponPower`, `strength`, `agility`, `wisdom`, `luck`, `defence`, `misc1`, `misc2`, `upgradeSlotsLeft`, `skill`, `skillPower`, `speed`
- only theirs: `Skill`, `Skill_Power`, `Speed`, `lvReqToCraft`, `lvReqToEquip`, `Class`, `Weapon_Power`, `STR`, `AGI`, `WIS`, `LUK`, `Defence`, `miscUp1`, `miscUp2`, `Upgrade_Slots_Left`
- `displayName`: `string` -> `GameText`

### `SpelunkingChapterModel`

- only ours: `index`
- `bonuses`: `ChapterBonusModel[]` -> `SpelunkingChapterBonusModel[]`

### `SpelunkingDiscoveryModel`

- only ours: `tunnel`, `powBase`, `health`, `amberMultiplier`, `infinitePowScaling`, `powMulti`, `minimumDepth`, `tunnelPowFactor`
- only theirs: `tunnelIndex`, `x1`, `x2`, `x3`, `x4`, `x5`, `x6`, `x7`
- `name`: `string` -> `GameText`

### `SpelunkingElixirModel`

- only ours: `position`, `quantity`
- only theirs: `index`
- `description`: `string` -> `GameText`

### `SpelunkingTunnelModel`

- `name`: `string` -> `GameText`
- `loreBonus`: `string` -> `GameText`
- `discoveries`: `SpelunkingDiscoveryModel[]` -> `string[]`

### `SpelunkingUpgradeModel`

- only ours: `unreadColumn5`, `unlockedBy`, `tier`, `maxLevelUnrounded`
- only theirs: `x1`, `requiredUpgrades`, `x2`, `x3`
- `name`: `string` -> `GameText`
- `dash1`: `string` -> `GameText`
- `dash2`: `string` -> `GameText`
- `description`: `string` -> `GameText`
- `dash3`: `string` -> `GameText`

### `StampDataModel`

- only ours: `scaling`, `materialCostBase`, `materialCostGrowth`, `coinCostBase`, `coinCostGrowth`, `overlevelSkill`, `materialTextOffset`
- only theirs: `function`, `x1`, `x2`, `startV`, `mCostExp`, `startingCost`, `cCostExp`, `i10`, `i12`
- `material`: `QtylessComponentModel` -> `ComponentModel`

### `StampDescriptionModel`

- `descriptions`: `string[]` -> `GameText[]`

### `StampItemModel`

- only ours: `kind`, `craftCategory`, `itemId`
- only theirs: `ID`
- `displayName`: `string` -> `GameText`

### `StarSignModel`

- only ours: `index`, `bonuses`, `previousRequired`
- only theirs: `text`, `prevReq`
- `name`: `string` -> `GameText`

### `StatueItemModel`

- only ours: `kind`, `craftCategory`
- `displayName`: `string` -> `GameText`

### `StoneItemModel`

- only ours: `kind`, `craftCategory`
- `displayName`: `string` -> `GameText`

### `StorageOrderModel`

- only ours: `displayName`

### `SushiModel`

- only ours: `knowledgeCategory`, `knowledgeLabel`, `knowledgeBase`
- only theirs: `knowledgeBonusCategory`, `knowledgeBonusBase`
- `name`: `string` -> `GameText`
- `unlockDescription`: `string` -> `GameText`

### `SushiStationUpgradeModel`

- only theirs: `index`
- `name`: `string` -> `GameText`
- `description`: `string` -> `GameText`

### `TalentModel`

- only ours: `id`, `detail`, `active`, `enhancement`
- only theirs: `description`, `x1`, `x2`, `funcX`, `y1`, `y2`, `funcY`, `lvlUpText`, `skillIndex`, `activeData`

### `TalentTreeModel`

- only ours: `name`, `special`
- `talents`: `Record<string` -> `TalentModel[]`

### `TaskUnlockModel`

- only ours: `tab`, `recipe`
- only theirs: `tabNo`, `recipNo`

### `TaskUnlocksModel`

- only ours: `world`, `tiers`
- only theirs: `unlocks`

### `TesseractUpgradeModel`

- only ours: `baseCost`, `costScaling`, `maxLevel`, `unlockRequirement`, `hasTooltip`, `costType`, `filler1`, `filler2`
- only theirs: `base_cost`, `scaling_factor`, `x1`, `max_level`, `unlock_req`, `x2`, `has_tooltip`, `tooltip_text`
- `name`: `string` -> `GameText`
- `description`: `string` -> `GameText`

### `TomeEpilogueBonusModel`

- only ours: `index`, `bonusMax`, `tomeScoreThreshold`
- only theirs: `x0`, `x1`
- `bonus`: `string` -> `GameText`

### `ToolItemModel`

- only ours: `kind`, `craftCategory`, `levelReqToCraft`, `levelReqToEquip`, `itemClass`, `weaponPower`, `strength`, `agility`, `wisdom`, `luck`, `defence`, `misc1`, `misc2`, `upgradeSlotsLeft`, `skill`, `skillPower`, `speed`
- only theirs: `Skill`, `Skill_Power`, `Speed`, `lvReqToCraft`, `lvReqToEquip`, `Class`, `Weapon_Power`, `STR`, `AGI`, `WIS`, `LUK`, `Defence`, `miscUp1`, `miscUp2`, `Upgrade_Slots_Left`
- `displayName`: `string` -> `GameText`

### `TrapBoxItemModel`

- only ours: `kind`, `craftCategory`, `levelReqToCraft`, `levelReqToEquip`, `itemClass`, `weaponPower`, `strength`, `agility`, `wisdom`, `luck`, `defence`, `misc1`, `misc2`, `upgradeSlotsLeft`, `skill`, `skillPower`, `speed`, `trapBox`
- only theirs: `trapBoxData`, `Skill`, `Skill_Power`, `Speed`, `lvReqToCraft`, `lvReqToEquip`, `Class`, `Weapon_Power`, `STR`, `AGI`, `WIS`, `LUK`, `Defence`, `miscUp1`, `miscUp2`, `Upgrade_Slots_Left`
- `displayName`: `string` -> `GameText`

### `TrapBoxModel`

- only ours: `displayName`

### `VendorModel`

- only ours: `mapIndex`, `stock`
- only theirs: `vendor`, `item`, `quantity`, `no`, `purchasePrice`

### `WeaponItemModel`

- only ours: `kind`, `craftCategory`, `levelReqToCraft`, `levelReqToEquip`, `itemClass`, `weaponPower`, `strength`, `agility`, `wisdom`, `luck`, `defence`, `misc1`, `misc2`, `upgradeSlotsLeft`, `speed`, `reach`
- only theirs: `Speed`, `Reach`, `lvReqToCraft`, `lvReqToEquip`, `Class`, `Weapon_Power`, `STR`, `AGI`, `WIS`, `LUK`, `Defence`, `miscUp1`, `miscUp2`, `Upgrade_Slots_Left`
- `displayName`: `string` -> `GameText`

### `WeeklyBossModel`

- only ours: `taskIndices`, `healthMultiplier`, `xOffset`
- only theirs: `possibleTasks`, `healthMult`, `xOff`
- `name`: `string` -> `GameText`

### `WeeklyTaskModel`

- `desc`: `string` -> `GameText`
- `requirement`: `string` -> `GameText`
- `icon`: `string` -> `GameText`

## Enums whose members moved

2 of them.

### `AbilityTypeEnum`

- `Red`: `"Red"` -> `"0"`
- `Green`: `"Green"` -> `"1"`
- `Special`: `"Special"` -> `"2"`
- `Unsure`: `"Unsure"` -> `"3"`

### `ActionTypeEnum`

- `Attack`: `"Attack"` -> `"ATTACK"`
- `Buff`: `"Buff"` -> `"BUFF"`
- `Misc`: `"Misc"` -> `"MISC"`

