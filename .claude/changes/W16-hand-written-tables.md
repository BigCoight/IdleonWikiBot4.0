---
task: W16
bump: minor
format: true
renderer: false
---
Hand-written wiki tables drawn from game data: 23 new wiki subjects, 25
extended, each with its module and notes page; the repositories and code facts
they need built in this task.

- **Code facts** (`core/extract/`, registered in `facts_pass.py`), 27 new:
  `anvil_recipe_unlocks` (drops, Merit Shops, Equinox dreams, each tab's start
  set from the loader and the tab-opening blocks, the crafting chain, the
  achievement rewards, a scene's `init`), `arcade_ball`, `arcade_grants`,
  `atom_rules`, `beanstalk_bonus`, `boost_cog_roll`, `button_bonuses`,
  `clamworks_names`, `colosseum_chests`, `coral_fills`, `flag_board`,
  `gaming_pictures`, `guild_giftbox`, `jewel_cog_roll`, `jewel_rules`,
  `lab_board`, `obol_reroll`, `post_office_rewards`, `refinery_unlocks`,
  `rift_screen`, `scene_portals`, `tiny_cog_bonus`, `tiny_cog_roll`,
  `tome_rules`, `weekly_shop_picks`, `weekly_trophies`, `worship_enemies`.
  `dialogue` reads King Doot's lines, lines built round the player's name and
  every code speaker; `event_boxes` reads a box dispatched as
  `item && (trigger, open)`; `table_rules` gains the rules the new repositories
  run.
- **Repositories**, 35 new exports: `AnvilRecipeSourceRepo`,
  `ArcadeGrantRepo`, `ArcadeOddsRepo`, `AtomRulesRepo`, `BeanstalkFoodRepo`,
  `BoostCogTierRepo`, `ButtonBonusRepo`, `ButtonPressRepo`,
  `ColosseumChestRepo`, `ConstructionFlagSlotRepo`, `CoralReefFillRepo`,
  `ForgeOilRepo`, `ForgeOreRepo`, `GuildGiftboxRepo`, `JewelCogTierRepo`,
  `JewelRulesRepo`, `LabBoardRepo`, `LabBoardSpotRepo`, `MapExitRepo`,
  `MineheadOpponentFightRepo`, `ObolRerollStepRepo`, `PostOfficeBoxCapRepo`,
  `PostOfficeRewardRepo`, `RefineryUnlockRepo`, `RiftBonusDetailRepo`,
  `RiftLevelRepo`, `SkillingNodeRepo`, `SpelunkingPageReadRepo`,
  `TinyCogBonusRepo`, `TinyCogRollRepo`, `TomeRulesRepo`,
  `WeeklyShopPickRepo`, `WeeklyTrophiesRepo`, `WorshipEnemyRepo`,
  `WorshipScreenRepo`.
- **Repositories changed**: `AnvilPointCostRepo` (`lastPoint`, `total`),
  `BreedingEggRarityRepo` (`nextPetMultiplier`), `BreedingInfiniteTerritoryRepo`
  (`enemies` is the ids the wave spawns: the arena replaces the shipped health,
  colour and size), `DivinityStyleRepo` (`levelRequired`),
  `GamingSeashellRankRepo` (`picture`), `ClamworksUpgradeRepo` (`name`, a code
  fact), `DialogueLineRepo` (code speakers), `DropCountRepo` (a column at every
  rate the drop count changes below 5, then widening to 2 million),
  `ItemUsageRepo`.
- **Placeholders left out** of the drawn tables: Filler constellations,
  Tesseract's four unwritten upgrades (rows keep their index), the weekly
  battles' filler, the portal requirements' placeholders.
- **Wiki subjects and modules**: Anvil (7 tabs, Recipe From from the game),
  Arcade, Atom Collider, Beanstalk, Big Fish, Breeding, Bubba, Button, Card
  Pack, Classes, Clamworks, Colosseum, Construction, Cooking, Coral Reef,
  Divinity, Dungeon(s), Equinox, Farming, Gallery, Gaming, Gem Shop, Guilds,
  Islands, Laboratory (Mainframe board), Mechanics, Minehead, NPC dialogue,
  Obols (slots, combining, reroll, fragmenting), Portal Requirements, Post
  Office, Random Events, Research, Sailing, Salt Lick, Set Bonuses, Skilling,
  Spelunking, Star Signs, Tesseract, The Rift, Tome, Trapping, Upgrade Vault,
  Weekly Battles, Worship. New presentation modules `Module:ItemRows` (the
  item tables from ItemData; `include=` for a starting tool no source gives)
  and `Module:QuestItems`; templates `NodeInfobox` (found by the page's title,
  or the id), `FeatureInfobox`, `DungeonBanner`. `EnemyDropTable` finds a
  monster with no article by the game's name where one entry has it.
- **`wiki-files`**: a generated file is matched against the embargoes by its
  wiki and file names. The Companions embargo names the 12 Shimmerfin Deep
  monsters with no picture on the wiki.
- **Handed over**: Events/Shop to W20 (subject, test, module and notes moved);
  Killroy's Slaughterhouse to W22.
- **Developer questions** (`written_questions.toml`): account slot 71 (the
  Dungeon Card Pack's 10,000 test).

`format` was measured: 1.22 exported with main (32f8523a) and with this branch
over the same sections; 70 new files (35 repositories, list and keyed), none
removed, 14 with changed keys (the repositories above).

**Wiki writes**, each with the maintainer's go: the subjects' data pages,
modules and notes pages; 79 articles redrawn in step 2 and the 48 node pages
keyed by title; the anvil's tabs, Smithing, Quest Items and Data:RecipeDetails
from `Module:Anvil`; 21 pictures uploaded and 11 File redirects (Eclectic
Ordeal VII-X, Bottle, the six Tempest stones); 173 of this task's sandboxes
deleted. After each publish the pages were purged and scanned: 0 errors.
