# Hand-written tables: the repositories and fields that would draw them

What the bot needs so that every hand-written wiki table holding game data can be
drawn from data. Measured 2026-09-30 on build 1.22 against the live wiki. The
tables are in [`wiki-table-catalogue.md`](wiki-table-catalogue.md). Each row's
evidence (the game code or list, its offset, and a wiki row checked against the
game) is in [`wiki-table-sources.md`](wiki-table-sources.md), under the heading
named in the last column.

Two tasks use this file:

- **Task 10** (the bot board) builds parts 1 to 3, except crops and Cooking's
  ribbons, which W13 builds. It re-takes every row against `main` and reports
  each as built, already built or blocked.
- **W16** (the wiki board) draws the tables from what it builds.

## Totals

Of 5,115 hand-written rows on 161 articles:

| Where the rows stand | Rows |
| --- | ---: |
| Game data the bot already reads | 3,359 |
| Game data the bot does not read yet | 1,250 |
| The wiki's own | 501 |
| Unsorted | 5 |

The 1,250 split as below. About 65 stay hand-written (part 4).

## Where each row of parts 1 to 3 stands (Task 10, 2026-09-30)

Measured on 1.22. **Built** means a repository exports the rows and a test
checks them against the wiki row named in `wiki-table-sources.md`. A formula
table runs the game's own expression, stored in `_customblocks`
(`repos/code_rules.py`); where the wiki differs from the game, the repository
holds the game's value.

| Plan row | Status | Repository | What W16 needs to know |
| --- | --- | --- | --- |
| Map labels | already built | `MapPortalRepo` | `world_map_label_x`, `_y` |
| Skilling nodes | already built | `MonsterRepo` | filter on `afk_type` |
| Pet Arena | **built** | `BreedingInfiniteTerritoryRepo` | `hp_by_cycle` (cycles 0-3); `Mob` slots already dropped; column 20 is read by nothing and stays `unread_column_20`. Wave 1's HP is 273, not the wiki's 225 (the shipped columns' sum) |
| Obol level reqs | already built | `ObolSlotRepo` | |
| Obol combining, fragmenting | **built** | `ObolRuleRepo` | per obol item; loss is 0 from tier 2 (the draw cannot hit) |
| Obol rerolling | **blocked** | -- | the per-stat roll weights are not located |
| Snail ranks | **built** | `GamingSnailRankRepo` | 56 levels; `_GenINFO[132]` of `ActorEvents_577`, proved by push count |
| Island expeditions | **built** | `IslandExpeditionRepo` | names, descriptions, `costs[n]` by islands unlocked |
| Shimmer challenges | **built** | `ShimmerChallengeRepo` | `score_for_most` is 15.21x the threshold (the game's `ceil`), not the wiki's 16x |
| Guild giftboxes | already built | `ItemUseOutcomeRepo` | item `Quest38`, 20 outcomes |
| Cogs (names, roll odds) | **blocked** | -- | the roll (`_customEvent_WorkbenchStuff2`, 9,809 characters) sets stats, tier, jewel and area from interleaved draws; the roll reader reads one item per draw. Boost areas are `ConstructionCogBoostAreaRepo` |
| Hoops, Darts | **built** | `MinigameUpgradeRepo` | texts and level slots |
| Pen Pals | already built | `PenPalsBonusRepo` | |
| Frog cauldron | **built** | `FrogPartRepo`, `FrogCauldronStageRepo`, `FrogChopSummonRepo` | drop percents are the game's, not the wiki's shifted ones; `threshold` of a chop is unlabelled |
| Pet food | **built** | `CompanionFoodRepo` | Legacy: cost, multiplier, boxes to reach; other banner: cost, treats to guarantee. The other banner's x1/x3/x7/x15 are **not found**; `band_odds` holds the game's list |
| Gallery tables 1 and 4 | **built** | `GallerySlotGradeRepo`, `NametagDepositRepo` | grades by multiplier; the grade names are the wiki's |
| MSA | **built** | `MsaBonusRepo` | 11 bonuses; text through `GamingSuperbitRepo` / `JadeUpgradeRepo` by `gate_index` |
| Masterius | **built** | `MasterClassTaskRepo` | the Inner Voice's line per class; the "400 in 200 seconds" is `DialogueLineRepo`'s `SceneEvents_108.init` |
| Alchemy #8-#12 | **built** | `AlchemyLiquidShopCostRepo` | every Liquid Shop row, purchases 0-19 |
| Arcade #8 | **built** | `ArcadeBonusCostRepo` | reduced costs are the game's per-level rounding (19,472, wiki 19,475) |
| Arcane Cultist #0 | **built** | `ArcaneCrystalStepRepo` | the game's `getLOG`: 2.000x at 172,380,090 |
| Breeding #7 | **built** | `BreedingShinyLevelRepo` | days to **exceed** |
| Coins #1 | **built** | `DropCountRepo` | average drops per kill, chance 0.5 and 1 |
| Construction #1 | **built** | `RefinerySaltRankRepo` | ranks 1-24 (the cap list's bound) |
| Cooking #2 | **built** | `CookingMealLevelCostRepo` | levels 0-109, no reductions |
| Divinity #1 | **built** | `DivinityOfferingCostRepo` | row 0 is 49 and 97, not 50 and 100; a build extracted without a server pass has no rows (the cost reads `DivCostAfter3`) |
| Dungeons #0 | **built** | `DungeonPartyDropRepo` | the per-member multiplier; effective = size x it |
| Elemental Sorcerer #0 | **built** | `FamilyBonusBreakpointRepo` | every `decay` family bonus; 20 is never reached |
| Gaming #2 | **built** | `GamingSeashellRankRepo` | |
| Gaming #3 | already built | `BogLogGuessRepo` | |
| Giant Monsters #1, #2 | **built** | `GiantMonsterChanceRepo` | 0-30 spawned |
| Killroy #3 | **built** | `KillroyPrimeRepo` | `damage_percent` caps at 200 |
| Killroy #4 | not a formula | -- | item-source rows (`SkullShopRepo`) |
| Sailing #0 | **built** | `SailingSlotCostRepo` | |
| Upgrade Vault #2 | already built | `VaultUpgradeRepo` | `extra_levels`, `every_levels` |
| Egg rarities | **built** | `BreedingEggRarityRepo` | EXP and power factors, rank-up base; **Next Mob Chance is not found** |
| Breedability | **built** | `BreedingHeartRepo` | the game's heart index 0-9 (the wiki counts 1-10) |
| Kitchens | **built** | `CookingKitchenRepo` | spice indexes; the names are the wiki's |
| Equinox bar | **built** | `EquinoxBarRepo` | |
| Post office streaks | **built** | `PostOfficeStreakRepo` | |
| Sailing chests | **built** | `SailingChestTierRepo` | the game's thresholds, not the wiki's |
| Ship tiers | **built** | `SailingShipFrameRepo` | 7 frames; the 7th waits on grid square 105 |
| Event shop history | **built** | `EventShopHistoryRepo` | one row per upgrade index, every edition from 1.00 |

## 1. Fields on existing repositories (about 235 rows)

| Repository | Change | Wiki tables | Rows | Evidence |
| --- | --- | --- | ---: | --- |
| `MapPortalRepo` | **already built** (Task 5): `world_map_label_x`, `world_map_label_y` from `MapDetails[i][2]` | Worlds, area features (133 tables, one per area) | 129 | area features |
| `MonsterRepo` | none: the nodes are its rows with `afk_type` in `CATCHING`, `CHOPPIN`, `MINING`, `SPELUNKING`. A `SkillingNode` view is optional | Mining, Choppin, Catching, Fishing | 55 | skilling resource nodes |
| `InfiniteTerritoryRepo` | column 20 is modelled as `unreadColumn20` (Task 8 found no code reading it); drop the `Mob` ids the game does not spawn; `hp_by_cycle` only with the code that proves it | Breeding "Pet Arena" | 50 | pet arena waves |
| `ObolSlotRepo`, plus a code fact `obol_rules` | combining and rerolling rules | Obols | 21 | obol rules |

## 2. Repositories from values written in the game's code (about 245 rows)

Each needs the extractor to capture the values as a `_customblocks` fact first,
as `CardPackRepo` and `AnvilPointCostRepo` were built.

| Repository | Where in the code | Wiki tables | Rows | Evidence |
| --- | --- | --- | ---: | --- |
| `SnailRankRepo` | the comma-separated string pushed to `_GenINFO[132]` (56 names) | Gaming "Imports" snail log | 51 | gaming snail |
| `IslandExpeditionRepo`, `ShimmerChallengeRepo` | the World 2 island behaviour's initialiser (`_customEvent_IslandStuff`) | Island Expeditions | 44 | island expeditions |
| guild giftbox rolls | `_event_InvItem5custom`, branch `Quest38`: the method the card packs come from, so the card pack fact may grow to cover it | Guilds "Guild Giftboxes" | 38 | guild giftboxes |
| cog names and roll odds (fact `cog_rolls`) | `_customEvent_WorkbenchStuff2`; names in `_customBlock_RunCodeOfType` | Construction Basic, Jewel, Boost and Zen Cogs | 34 | cogs |
| `MinigameUpgradeRepo` | the Hoops and Darts arrays (Pen Pals is `PenPalsBonusRepo`) | Minigames | 24 | minigames |
| `FrogCauldronRepo` | `_DungINFO` stage assignments and the kill handler's `DropSomething` literals | Grandfrog's Gazebo "Summoning Info", the four Grandfrogger pages | 18 | dungeon summoning |
| `CompanionFoodRepo` | `COMP_foodCost`, `COMP_foodtypeOdds` | Pets "Food Tiers" | 13 | pet food |
| `GallerySlotGradeRepo`, `NametagDepositRepo` | `InitializeTrophyBonuses` constants; nametag deposits | The Gallery tables 1 and 4 | about 11 | gallery |
| `MsaBonusRepo` | `_customBlock_GamingStatType("MSA_Bonus")`, joined to `GamingUpg` and `JadeUpg` for text | Automation Arm "MSA" | 9 | MSA bonuses |
| `MasterClassTaskRepo` | the per-class task code around offset 18781680 | Masterius | 4 | Masterius tasks |

## 3. Repositories from formulas (about 680 rows)

No list holds these; the formula goes in `core/logic` and the repository has
`sections = ()`.

| Repository | Formula | Wiki tables | Rows | Evidence |
| --- | --- | --- | ---: | --- |
| `CropRepo` (**W13 builds it**) | per-crop values from `SeedInfo` ranges, joined to `SeedInfoRepo`. **Crop names are not in the game**: they come from an override | Farming "List of Crops" | 330 | crops |
| one per derived table | the 22 tables of Appendix E | Alchemy Liquid Shop and obol costs, Arcane Cultist crystal, Breeding Shiny Mobs, Coins, Construction "Powering up", Cooking "Leveling Meals", Divinity sacrifice costs, Dungeons party size, Elemental Sorcerer breakpoints, Gaming shell ranks and Bog Log, Giant Monsters, Killroy Prime and others | 272 | Appendix E |
| `RibbonRankRepo` (**W13 builds it**) | `RibbonBonus`; the game has 25 ranks, the wiki 20 | Cooking "Using Ribbons" | 20 | ribbons |
| `EggRarityRepo` | the rarity integer, capped at 11 | Breeding "Egg Rarity" | 11 | egg rarities |
| `BreedabilityHeartRepo` | `2ndMulti` and the heart | Breeding "Breedability" | 10 | breedability |
| `KitchenRepo` | `_customBlock_CookingR` | Cooking "Table Upgrades" | 10 | kitchen upgrades |
| constants | `BarFillReq`; the streak literals; `_customBlock_AddChest` tiers; `BoatFrame` | Equinox bar, Post Office streaks, Sailing chests and ships | 25 | equinox bar, post office streaks, sailing chests, ship tiers |

Within Appendix E:

- **Computable from data the bot holds:** Arcade bonus costs, Elemental Sorcerer
  breakpoints, Bog Log guesses.
- **Divinity's costs** read the server variable `DivCostAfter3`, which the server
  pass writes (`_server_vars`).
- **The Liquid Shop's growth** (`AlchemyDescription[5]` column 4) is read now
  (`Module:Alchemy/data.json`, `shop[].growth`); those tables need only the
  formula.

## 4. Stays hand-written (about 65 rows)

| Table | Rows | Why |
| --- | ---: | --- |
| Game Mechanics and Game Mechanics AFK "Kill Caps" | 46 | the rate depends on the player's own state |
| Killroy's Slaughterhouse "Room Upgrades" | 6 | not in the game's data |
| Automation Arm | 5 | not in the game's data |
| The Gallery tables 2 and 3 | 6 | the wiki's index of other entities |
| Secrets "Misc Secrets" (`/dance`) | 1 | one literal |
| Events/Valenslimes Day/2021 quests | 2 | an earlier edition's values |

## Not in this plan

- Tables whose repository is held already (3,359 rows): W16 draws them.
- Kinds 2 to 4, and the Caverns tables W2 decided.
- The matches in the catalogue were checked by name, by row count or by
  content. A table whose matching was only by content is a candidate, not a
  proof, until W16 draws it: Colosseum, Post Office orders, card packs, flags,
  forge, Worship, and `DialogueLineRepo`'s boss lines, which cover some tables
  and not all. `TomeBonusRepo` holds the 6 bonus names; the page's table has 23
  rows.
