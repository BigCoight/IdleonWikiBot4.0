# 1.22 -> 1.23

Written 2026-10-17 06:14:08.

Compared using **at-the-time artefacts, as each capture recorded them**.

| Version | Bundle | Steam build | Captured | Format | Provenance |
| --- | --- | --- | --- | --- | --- |
| 1.22 | `49a106e5ea60` | 25394689 | 2026-09-22 09:53:48 | 20 | at capture |
| 1.23 | `a2657944c1f9` | 25991044 | 2026-10-17 06:13:30 | 20 | at capture |

## 1. SECTIONS -- what the bundle gained or lost

```
Sections: 1.22 -> 1.23

NEW sections (10)
    _customBlock_OpenInvSpace
    _customblocks.clamworks_class_exp
    _customblocks.clamworks_names
    _customblocks.coral_rules
    _customblocks.pet_arena_rules
    _customblocks.research_grid_fills
    _customblocks.tiny_cog_roll
    _fonts
    _server_leaderboard_history
    _server_tournament_history

REMOVED sections (0)
    none

NEWLY FAILING (0)
    none

NOW WORKING (0)
    none

SIZE CHANGED (31)
    AlchemyVialItems: 86 -> 87 entries (+1)
    AlchemyVialItemsPCT: 86 -> 87 entries (+1)
    ArcadeShopInfo: 73 -> 80 entries (+7)
    AtomInfo: 16 -> 17 entries (+1)
    CoinStrings: 25 -> 30 entries (+5)
    GemPopupBundleMessages: 58 -> 61 entries (+3)
    ImgInstCards: 67 -> 68 entries (+1)
    JadeUpg: 50 -> 52 entries (+2)
    LabMainBonusDESC: 16 -> 32 entries (+16)
    MonsterDrops: 365 -> 367 entries (+2)
    NinjaUpg: 29 -> 32 entries (+3)
    NjEQ: 87 -> 88 entries (+1)
    RANDOlist: 115 -> 116 entries (+1)
    Research: 52 -> 63 entries (+11)
    SlabItemSort: 1927 -> 1932 entries (+5)
    SpecLetters: 41 -> 42 entries (+1)
    SpelunkingOverworldZones: 6 -> 7 entries (+1)
    Tome: 122 -> 124 entries (+2)
    ZenithMarket: 11 -> 12 entries (+1)
    _assets: 18664 -> 18850 entries (+186)
    _behaviours: 248 -> 250 entries (+2)
    _customblocks: 2 -> 231 entries (+229)
    _gameattributes: 254 -> 255 entries (+1)
    _grants: 427 -> 432 entries (+5)
    _maps: 161 -> 162 entries (+1)
    _resources: 692 -> 697 entries (+5)
    _savekeys: 175 -> 176 entries (+1)
    _scenes: 161 -> 162 entries (+1)
    scripts.ItemDefinitions4: 425 -> 428 entries (+3)
    scripts.ItemDefinitions6: 499 -> 500 entries (+1)
    scripts.MonsterDefinitions: 413 -> 415 entries (+2)

```

## Data

**379** of 454 repositories changed.

| Repository | Where | What changed |
| --- | --- | --- |
| [Arcade Bonus Cost](changelog/data/ArcadeBonusCostRepo.md) | Arcade | added whole, 80 rows |
| [Arcade Bonus](changelog/data/ArcadeBonusRepo.md) | Arcade | 7 added, 73 changed (59 of them only in fields these two captures did not both have) |
| [Arcade Grant Facts](changelog/data/ArcadeGrantFacts.md) | Arcade | added whole, 28 rows |
| [Arcade Odds](changelog/data/ArcadeOddsRepo.md) | Arcade | added whole, 28 rows |
| [Card Pack Card](changelog/data/CardPackCardRepo.md) | Cards | added whole, 244 rows |
| [Card Pack Facts](changelog/data/CardPackFacts.md) | Cards | added whole, 920 rows |
| [Card](changelog/data/CardRepo.md) | Cards | 1 added, 273 changed (272 of them only in fields these two captures did not both have) |
| [Dungeon Flurbo Shop](changelog/data/DungeonFlurboShopRepo.md) | Dungeon | 15 changed (15 of them only in fields these two captures did not both have) |
| [Dungeon Item](changelog/data/DungeonItemRepo.md) | Dungeon | 48 changed (48 of them only in fields these two captures did not both have) |
| [Dungeon Job](changelog/data/DungeonJobRepo.md) | Dungeon | added whole, 18 rows |
| [Dungeon Keychain Bonus](changelog/data/DungeonKeychainBonusRepo.md) | Dungeon | 25 changed (25 of them only in fields these two captures did not both have) |
| [Dungeon Kill Facts](changelog/data/DungeonKillFacts.md) | Dungeon | added whole, 3 rows |
| [Dungeon Party Drop Facts](changelog/data/DungeonPartyDropFacts.md) | Dungeon | added whole, 10 rows |
| [Dungeon Passive](changelog/data/DungeonPassiveRepo.md) | Dungeon | 2 changed |
| [Dungeon Room](changelog/data/DungeonRoomRepo.md) | Dungeon | added whole, 42 rows |
| [Dungeon Rules](changelog/data/DungeonRulesRepo.md) | Dungeon | added whole, 1 rows |
| [Frog Cauldron Stage Facts](changelog/data/FrogCauldronStageFacts.md) | Dungeon | added whole, 4 rows |
| [Frog Chop Summon Facts](changelog/data/FrogChopSummonFacts.md) | Dungeon | added whole, 4 rows |
| [Frog Part Facts](changelog/data/FrogPartFacts.md) | Dungeon | added whole, 8 rows |
| [Dungeon Rank Facts](changelog/data/DungeonRankFacts.md) | Dungeons | added whole, 90 rows |
| [Boss Rules Facts](changelog/data/BossRulesFacts.md) | Enemies | added whole, 1 rows |
| [Class Drops Facts](changelog/data/ClassDropsFacts.md) | Enemies | added whole, 1 rows |
| [Drop Table Source](changelog/data/DropTableSourceRepo.md) | Enemies | 44 changed |
| [Enemy](changelog/data/EnemyRepo.md) | Enemies | 2 added, 412 changed |
| [Enemy Rules Facts](changelog/data/EnemyRulesFacts.md) | Enemies | added whole, 1 rows |
| [Monster Drop](changelog/data/MonsterDropRepo.md) | Enemies | 2 added, 3 removed, 31 changed |
| [Monster Map](changelog/data/MonsterMapRepo.md) | Enemies | 1 changed |
| [Monster](changelog/data/MonsterRepo.md) | Enemies | 2 added, 412 changed (411 of them only in fields these two captures did not both have) |
| [Scene Spawn Facts](changelog/data/SceneSpawnFacts.md) | Enemies | added whole, 195 rows |
| [Crossover Reward Facts](changelog/data/CrossoverRewardFacts.md) | Events | added whole, 10 rows |
| [Daily Dig Facts](changelog/data/DailyDigFacts.md) | Events | added whole, 5 rows |
| [Event Box Drop](changelog/data/EventBoxDropRepo.md) | Events | added whole, 1 rows |
| [Event Box Facts](changelog/data/EventBoxFacts.md) | Events | added whole, 799 rows |
| [Event Box Table](changelog/data/EventBoxTableRepo.md) | Events | added whole, 20 rows |
| [Event Minigame Prize Facts](changelog/data/EventMinigamePrizeFacts.md) | Events | added whole, 30 rows |
| [Event Pet History](changelog/data/EventPetHistoryRepo.md) | Events | added whole, 5 rows |
| [Event Shop History](changelog/data/EventShopHistoryRepo.md) | Events | added whole, 56 rows |
| [Event Shop Lineup](changelog/data/EventShopLineupRepo.md) | Events | added whole, 12 rows |
| [Item Use Outcome](changelog/data/ItemUseOutcomeRepo.md) | Events | added whole, 31 rows |
| [Running Event Facts](changelog/data/RunningEventFacts.md) | Events | added whole, 1 rows |
| [Birthday Card](changelog/data/BirthdayCardRepo.md) | Item | added whole, 2 rows |
| [Card Drop Chance](changelog/data/CardDropChanceRepo.md) | Item | 1 added, 1 removed, 227 changed (217 of them only in fields these two captures did not both have) |
| [Det Drops](changelog/data/DetDropsRepo.md) | Item | 21 added, 826 changed |
| [Equipment Set Member](changelog/data/EquipmentSetMemberRepo.md) | Item | 192 changed (192 of them only in fields these two captures did not both have) |
| [Item Code Grant](changelog/data/ItemCodeGrantRepo.md) | Item | 4 added |
| [Item Coupon](changelog/data/ItemCouponRepo.md) | Item | added whole, 18 rows |
| [Item Detail](changelog/data/ItemDetailRepo.md) | Item | 4 added, 2 changed |
| [Item](changelog/data/ItemRepo.md) | Item | 4 added, 827 changed |
| [Item Usage](changelog/data/ItemUsageRepo.md) | Item | 11 added, 38 changed |
| [Obol Stack](changelog/data/ObolStackRepo.md) | Item | added whole, 93 rows |
| [Shop Task Purchase Facts](changelog/data/ShopTaskPurchaseFacts.md) | Item | added whole, 1 rows |
| [Item Source](changelog/data/ItemSourceRepo.md) | Item/Sources | 161 added, 42 removed, 1941 changed |
| [Timely Source](changelog/data/TimelySourceRepo.md) | Item/Sources | added whole, 492 rows |
| [Specific Item](changelog/data/SpecificItemRepo.md) | Item | 4 added, 639 changed (341 of them only in fields these two captures did not both have) |
| [Statue](changelog/data/StatueRepo.md) | Item | 32 changed (32 of them only in fields these two captures did not both have) |
| [Vendor Price Facts](changelog/data/VendorPriceFacts.md) | Item | added whole, 1 rows |
| [Anvil Recipe Source](changelog/data/AnvilRecipeSourceRepo.md) | Items | added whole, 412 rows |
| [Achievement](changelog/data/AchievementRepo.md) | Misc | 268 changed (268 of them only in fields these two captures did not both have) |
| [Achievement Task Facts](changelog/data/AchievementTaskFacts.md) | Misc | added whole, 1 rows |
| [Arcane Crystal Step Facts](changelog/data/ArcaneCrystalStepFacts.md) | Misc | added whole, 50 rows |
| [Asset](changelog/data/AssetRepo.md) | Misc | 186 added, 98 changed |
| [Ballot Bonus](changelog/data/BallotBonusRepo.md) | Misc | added whole, 35 rows |
| [Behaviour](changelog/data/BehaviourRepo.md) | Misc | 2 added, 9 changed |
| [Character Slot](changelog/data/CharacterSlotRepo.md) | Misc | added whole, 38 rows |
| [Colosseum Chest](changelog/data/ColosseumChestRepo.md) | Misc | added whole, 48 rows |
| [Companion Food Facts](changelog/data/CompanionFoodFacts.md) | Misc | added whole, 9 rows |
| [Companion Pool](changelog/data/CompanionPoolRepo.md) | Misc | 1 changed |
| [Companion](changelog/data/CompanionRepo.md) | Misc | 5 changed |
| [Compass Rules](changelog/data/CompassRulesRepo.md) | Misc | added whole, 1 rows |
| [Compass Upgrade Fill](changelog/data/CompassUpgradeFillRepo.md) | Misc | added whole, 173 rows |
| [Compass Upgrade](changelog/data/CompassUpgradeRepo.md) | Misc | 173 changed (173 of them only in fields these two captures did not both have) |
| [Darts Ring Facts](changelog/data/DartsRingFacts.md) | Misc | added whole, 4 rows |
| [Darts Streak Facts](changelog/data/DartsStreakFacts.md) | Misc | added whole, 2 rows |
| [Darts Wind Facts](changelog/data/DartsWindFacts.md) | Misc | added whole, 50 rows |
| [Dialogue Line](changelog/data/DialogueLineRepo.md) | Misc | added whole, 360 rows |
| [Display Name](changelog/data/DisplayNameRepo.md) | Misc | 8 added, 2 changed |
| [Drop Count Facts](changelog/data/DropCountFacts.md) | Misc | added whole, 60 rows |
| [Equinox Bar Facts](changelog/data/EquinoxBarFacts.md) | Misc/Equinox | added whole, 10 rows |
| [Equinox Upgrade](changelog/data/EquinoxUpgradeRepo.md) | Misc/Equinox | 14 changed (13 of them only in fields these two captures did not both have) |
| [Event Shop Upgrade](changelog/data/EventShopUpgradeRepo.md) | Misc | added whole, 56 rows |
| [Family Bonus Breakpoint](changelog/data/FamilyBonusBreakpointRepo.md) | Misc | added whole, 431 rows |
| [Font Glyph](changelog/data/FontGlyphRepo.md) | Misc | added whole, 8782 rows |
| [Friend Bonus History](changelog/data/FriendBonusHistoryRepo.md) | Misc | added whole, 3 rows |
| [Game Attribute](changelog/data/GameAttributeRepo.md) | Misc | 1 added |
| [Game Class](changelog/data/GameClassRepo.md) | Misc | 1 removed, 28 changed |
| [Gem Shop Evolving Bundle](changelog/data/GemShopEvolvingBundleRepo.md) | Misc | added whole, 18 rows |
| [Gem Shop Item](changelog/data/GemShopItemRepo.md) | Misc | 111 added, 110 removed |
| [Giant Monster Chance](changelog/data/GiantMonsterChanceRepo.md) | Misc | added whole, 31 rows |
| [Grimoire Upgrade](changelog/data/GrimoireUpgradeRepo.md) | Misc | 53 changed (53 of them only in fields these two captures did not both have) |
| [Guild Bonus](changelog/data/GuildBonusRepo.md) | Misc | 18 changed (18 of them only in fields these two captures did not both have) |
| [Guild Bonus Screen](changelog/data/GuildBonusScreenRepo.md) | Misc | added whole, 18 rows |
| [Hint](changelog/data/HintRepo.md) | Misc | added whole, 62 rows |
| [Killroy Prime Facts](changelog/data/KillroyPrimeFacts.md) | Misc | added whole, 252 rows |
| [Killroy Room Upgrade Facts](changelog/data/KillroyRoomUpgradeFacts.md) | Misc | added whole, 6 rows |
| [Killroy Shop Limit Record Facts](changelog/data/KillroyShopLimitRecordFacts.md) | Misc | added whole, 1 rows |
| [Killroy Skull Shop](changelog/data/KillroySkullShopRepo.md) | Misc | 20 changed (6 of them only in fields these two captures did not both have) |
| [Limited Specials History](changelog/data/LimitedSpecialsHistoryRepo.md) | Misc | added whole, 45 rows |
| [Map Exit](changelog/data/MapExitRepo.md) | Misc | added whole, 290 rows |
| [Map Layout](changelog/data/MapLayoutRepo.md) | Misc | 1 added, 2 changed |
| [Map Name](changelog/data/MapNameRepo.md) | Misc | 1 changed |
| [Map Portal](changelog/data/MapPortalRepo.md) | Misc | 327 changed (327 of them only in fields these two captures did not both have) |
| [Map](changelog/data/MapRepo.md) | Misc | 1 changed |
| [Map Scene](changelog/data/MapSceneRepo.md) | Misc | 1 changed |
| [Master Class Task Facts](changelog/data/MasterClassTaskFacts.md) | Misc | added whole, 5 rows |
| [Meritocracy Bonus](changelog/data/MeritocracyBonusRepo.md) | Misc | added whole, 28 rows |
| [Minigame Upgrade Facts](changelog/data/MinigameUpgradeFacts.md) | Misc | added whole, 8 rows |
| [Obol Reroll Step Facts](changelog/data/ObolRerollStepFacts.md) | Misc | added whole, 7 rows |
| [Obol Rule](changelog/data/ObolRuleRepo.md) | Misc | added whole, 110 rows |
| [Obol Slot](changelog/data/ObolSlotRepo.md) | Misc | added whole, 45 rows |
| [Pack Mule Resets Record Facts](changelog/data/PackMuleResetsRecordFacts.md) | Misc | added whole, 1 rows |
| [Pet Mart Rules Record Facts](changelog/data/PetMartRulesRecordFacts.md) | Misc | added whole, 1 rows |
| [Rando List](changelog/data/RandoListRepo.md) | Misc | 10 added, 1 changed |
| [Rando Listo2](changelog/data/RandoListo2Repo.md) | Misc | 4 added, 2 removed |
| [Random Event Reward](changelog/data/RandomEventRewardRepo.md) | Misc | added whole, 7 rows |
| [Random Event Rules](changelog/data/RandomEventRulesRepo.md) | Misc | added whole, 1 rows |
| [Scene Monster](changelog/data/SceneMonsterRepo.md) | Misc | added whole, 221 rows |
| [Scene Picture](changelog/data/ScenePictureRepo.md) | Misc | added whole, 366 rows |
| [Skill](changelog/data/SkillRepo.md) | Misc | 1 changed |
| [Star Sign](changelog/data/StarSignRepo.md) | Misc | 94 changed (94 of them only in fields these two captures did not both have) |
| [Stat Bonus](changelog/data/StatBonusRepo.md) | Misc | 713 added, 33 removed |
| [Talent Library Vip](changelog/data/TalentLibraryVipRepo.md) | Misc | added whole, 7 rows |
| [Task](changelog/data/TaskRepo.md) | Misc | 120 changed (119 of them only in fields these two captures did not both have) |
| [Task Shop Upgrade](changelog/data/TaskShopUpgradeRepo.md) | Misc | 49 changed (49 of them only in fields these two captures did not both have) |
| [Tempest Drops Facts](changelog/data/TempestDropsFacts.md) | Misc | added whole, 1 rows |
| [Tesseract Rules](changelog/data/TesseractRulesRepo.md) | Misc | added whole, 1 rows |
| [Tesseract Upgrade](changelog/data/TesseractUpgradeRepo.md) | Misc | 60 changed (60 of them only in fields these two captures did not both have) |
| [Text Mark Readout](changelog/data/TextMarkReadoutRepo.md) | Misc | 3 removed, 5 changed |
| [Tome Bonus](changelog/data/TomeBonusRepo.md) | Misc | added whole, 6 rows |
| [Tome Line](changelog/data/TomeLineRepo.md) | Misc | 2 added, 122 changed (122 of them only in fields these two captures did not both have) |
| [Tome Rules Facts](changelog/data/TomeRulesFacts.md) | Misc | added whole, 1 rows |
| [Tournament Division](changelog/data/TournamentDivisionRepo.md) | Misc | added whole, 5 rows |
| [Tournament Raid Names Record Facts](changelog/data/TournamentRaidNamesRecordFacts.md) | Misc | added whole, 1 rows |
| [Vault Upgrade](changelog/data/VaultUpgradeRepo.md) | Misc | 90 changed (90 of them only in fields these two captures did not both have) |
| [Weekly Boss Shop](changelog/data/WeeklyBossShopRepo.md) | Misc/WeeklyBoss | 1 changed |
| [Weekly Digit Tasks Facts](changelog/data/WeeklyDigitTasksFacts.md) | Misc/WeeklyBoss | added whole, 1 rows |
| [Weekly Shop Pick Facts](changelog/data/WeeklyShopPickFacts.md) | Misc/WeeklyBoss | added whole, 139 rows |
| [Weekly Trophies Facts](changelog/data/WeeklyTrophiesFacts.md) | Misc/WeeklyBoss | added whole, 1 rows |
| [Windwalker Rules Facts](changelog/data/WindwalkerRulesFacts.md) | Misc | added whole, 1 rows |
| [Npc Appearance Facts](changelog/data/NpcAppearanceFacts.md) | NPCs | added whole, 4 rows |
| [Npc Head](changelog/data/NpcHeadRepo.md) | Npc | 17 added, 99 changed |
| [Npc](changelog/data/NpcRepo.md) | Npc | 123 changed |
| [Leaderboard History](changelog/data/LeaderboardHistoryRepo.md) | Server | added whole, 33 rows |
| [Tournament Level Up History](changelog/data/TournamentLevelUpHistoryRepo.md) | Server | added whole, 15 rows |
| [Tournament Raid Lineup History](changelog/data/TournamentRaidLineupHistoryRepo.md) | Server | added whole, 26 rows |
| [Tournament Raid Loot History](changelog/data/TournamentRaidLootHistoryRepo.md) | Server | added whole, 12 rows |
| [Tournament Season](changelog/data/TournamentSeasonRepo.md) | Server | added whole, 1 rows |
| [Tournament Shop History](changelog/data/TournamentShopHistoryRepo.md) | Server | added whole, 15 rows |
| [Birthday Gift Drop Facts](changelog/data/BirthdayGiftDropFacts.md) | Talents | added whole, 9 rows |
| [Talent Bonus Rule Facts](changelog/data/TalentBonusRuleFacts.md) | Talents | added whole, 50 rows |
| [Talent Book Level Facts](changelog/data/TalentBookLevelFacts.md) | Talents | added whole, 1 rows |
| [Talent Book](changelog/data/TalentBookRepo.md) | Talents | added whole, 43 rows |
| [Talent Cap Booster Facts](changelog/data/TalentCapBoosterFacts.md) | Talents | added whole, 12 rows |
| [Talent Cap Bubble Facts](changelog/data/TalentCapBubbleFacts.md) | Talents | added whole, 1 rows |
| [Talent Detail](changelog/data/TalentDetailRepo.md) | Talents | 680 changed (680 of them only in fields these two captures did not both have) |
| [Talent Enhancement Threshold Facts](changelog/data/TalentEnhancementThresholdFacts.md) | Talents | added whole, 10 rows |
| [Talent Pick Facts](changelog/data/TalentPickFacts.md) | Talents | added whole, 1 rows |
| [Talent](changelog/data/TalentRepo.md) | Talents | 680 changed |
| [Talent Total Bonus Facts](changelog/data/TalentTotalBonusFacts.md) | Talents | added whole, 54 rows |
| [Talent Tree](changelog/data/TalentTreeRepo.md) | Talents | 33 changed |
| [Anvil Point Cost Facts](changelog/data/AnvilPointCostFacts.md) | Worlds/1 | added whole, 26 rows |
| [Forge Card Drop](changelog/data/ForgeCardDropRepo.md) | Worlds/1 | added whole, 1 rows |
| [Forge Oil](changelog/data/ForgeOilRepo.md) | Worlds/1 | added whole, 7 rows |
| [Forge Ore](changelog/data/ForgeOreRepo.md) | Worlds/1 | added whole, 12 rows |
| [Forge Upgrade](changelog/data/ForgeUpgradeRepo.md) | Worlds/1 | added whole, 6 rows |
| [Skilling Node](changelog/data/SkillingNodeRepo.md) | Worlds/1 | added whole, 53 rows |
| [Alchemy Bubble Fill Facts](changelog/data/AlchemyBubbleFillFacts.md) | Worlds/2 | added whole, 8 rows |
| [Alchemy Bubble](changelog/data/AlchemyBubbleRepo.md) | Worlds/2 | 2 added, 232 changed (232 of them only in fields these two captures did not both have) |
| [Alchemy Level Up Gift Facts](changelog/data/AlchemyLevelUpGiftFacts.md) | Worlds/2 | added whole, 1 rows |
| [Alchemy Liquid Shop Cost](changelog/data/AlchemyLiquidShopCostRepo.md) | Worlds/2 | added whole, 360 rows |
| [Alchemy Rules Facts](changelog/data/AlchemyRulesFacts.md) | Worlds/2 | added whole, 1 rows |
| [Alchemy Shop Reward Facts](changelog/data/AlchemyShopRewardFacts.md) | Worlds/2 | added whole, 12 rows |
| [Alchemy Vial Level](changelog/data/AlchemyVialLevelRepo.md) | Worlds/2 | added whole, 14 rows |
| [Alchemy Vial](changelog/data/AlchemyVialRepo.md) | Worlds/2 | 1 added |
| [Bubble Cap Facts](changelog/data/BubbleCapFacts.md) | Worlds/2 | added whole, 10 rows |
| [Fractal Island Bonus Facts](changelog/data/FractalIslandBonusFacts.md) | Worlds/2 | added whole, 8 rows |
| [Island Expedition Facts](changelog/data/IslandExpeditionFacts.md) | Worlds/2 | added whole, 6 rows |
| [Post Office Box Cap](changelog/data/PostOfficeBoxCapRepo.md) | Worlds/2 | added whole, 24 rows |
| [Post Office Box Upgrade](changelog/data/PostOfficeBoxUpgradeRepo.md) | Worlds/2 | 24 changed |
| [Post Office Reward](changelog/data/PostOfficeRewardRepo.md) | Worlds/2 | added whole, 88 rows |
| [Post Office Streak Facts](changelog/data/PostOfficeStreakFacts.md) | Worlds/2 | added whole, 40 rows |
| [Shimmer Challenge Facts](changelog/data/ShimmerChallengeFacts.md) | Worlds/2 | added whole, 22 rows |
| [Atom Collider](changelog/data/AtomColliderRepo.md) | Worlds/3 | 1 added, 16 changed (16 of them only in fields these two captures did not both have) |
| [Atom Rules Facts](changelog/data/AtomRulesFacts.md) | Worlds/3 | added whole, 1 rows |
| [Basic Cog Body Facts](changelog/data/BasicCogBodyFacts.md) | Worlds/3 | added whole, 11 rows |
| [Basic Cog Tier](changelog/data/BasicCogTierRepo.md) | Worlds/3 | added whole, 4 rows |
| [Boost Cog Tier](changelog/data/BoostCogTierRepo.md) | Worlds/3 | added whole, 4 rows |
| [Construction Building](changelog/data/ConstructionBuildingRepo.md) | Worlds/3 | 27 changed (27 of them only in fields these two captures did not both have) |
| [Construction Cog Boost Area](changelog/data/ConstructionCogBoostAreaRepo.md) | Worlds/3 | added whole, 11 rows |
| [Construction Flag Requirement](changelog/data/ConstructionFlagRequirementRepo.md) | Worlds/3 | added whole, 96 rows |
| [Construction Flag Slot](changelog/data/ConstructionFlagSlotRepo.md) | Worlds/3 | added whole, 120 rows |
| [Construction Rules](changelog/data/ConstructionRulesRepo.md) | Worlds/3 | added whole, 1 rows |
| [Construction Shrine](changelog/data/ConstructionShrineRepo.md) | Worlds/3 | 9 changed (9 of them only in fields these two captures did not both have) |
| [Guild Giftbox Facts](changelog/data/GuildGiftboxFacts.md) | Worlds/3 | added whole, 20 rows |
| [Jewel Cog Tier Facts](changelog/data/JewelCogTierFacts.md) | Worlds/3 | added whole, 6 rows |
| [Pen Pals Bonus](changelog/data/PenPalsBonusRepo.md) | Worlds/3 | added whole, 9 rows |
| [Refinery Rules](changelog/data/RefineryRulesRepo.md) | Worlds/3 | added whole, 1 rows |
| [Refinery Salt Rank](changelog/data/RefinerySaltRankRepo.md) | Worlds/3 | added whole, 24 rows |
| [Refinery Unlock Facts](changelog/data/RefineryUnlockFacts.md) | Worlds/3 | added whole, 9 rows |
| [Salt Lick](changelog/data/SaltLickRepo.md) | Worlds/3 | 11 added, 6 removed |
| [Worship Enemy](changelog/data/WorshipEnemyRepo.md) | Worlds/3 | added whole, 21 rows |
| [Worship Prayer](changelog/data/WorshipPrayerRepo.md) | Worlds/3 | 19 changed (19 of them only in fields these two captures did not both have) |
| [Worship Rules](changelog/data/WorshipRulesRepo.md) | Worlds/3 | added whole, 1 rows |
| [Worship Screen Facts](changelog/data/WorshipScreenFacts.md) | Worlds/3 | added whole, 1 rows |
| [Worship Totem](changelog/data/WorshipTotemRepo.md) | Worlds/3 | 8 changed (8 of them only in fields these two captures did not both have) |
| [Worship Trial](changelog/data/WorshipTrialRepo.md) | Worlds/3 | added whole, 8 rows |
| [Worship Wave](changelog/data/WorshipWaveRepo.md) | Worlds/3 | added whole, 240 rows |
| [Breeding Arena Bonus](changelog/data/BreedingArenaBonusRepo.md) | Worlds/4 | 16 added, 16 changed (16 of them only in fields these two captures did not both have) |
| [Breeding Egg Rarity Facts](changelog/data/BreedingEggRarityFacts.md) | Worlds/4 | added whole, 11 rows |
| [Breeding Heart Facts](changelog/data/BreedingHeartFacts.md) | Worlds/4 | added whole, 10 rows |
| [Breeding Infinite Territory](changelog/data/BreedingInfiniteTerritoryRepo.md) | Worlds/4 | 50 changed |
| [Breeding Pet](changelog/data/BreedingPetRepo.md) | Worlds/4 | 68 changed |
| [Breeding Pet Stat](changelog/data/BreedingPetStatRepo.md) | Worlds/4 | 68 changed (68 of them only in fields these two captures did not both have) |
| [Breeding Shiny Level Facts](changelog/data/BreedingShinyLevelFacts.md) | Worlds/4 | added whole, 19 rows |
| [Breeding Territory Fight](changelog/data/BreedingTerritoryFightRepo.md) | Worlds/4 | 27 changed (27 of them only in fields these two captures did not both have) |
| [Breeding Upgrade Effect Facts](changelog/data/BreedingUpgradeEffectFacts.md) | Worlds/4 | added whole, 13 rows |
| [Cooking Kitchen Facts](changelog/data/CookingKitchenFacts.md) | Worlds/4 | added whole, 10 rows |
| [Cooking Mastery](changelog/data/CookingMasteryRepo.md) | Worlds/4 | added whole, 6 rows |
| [Cooking Meal](changelog/data/CookingMealRepo.md) | Worlds/4 | 74 changed (74 of them only in fields these two captures did not both have) |
| [Cooking Recipe](changelog/data/CookingRecipeRepo.md) | Worlds/4 | added whole, 74 rows |
| [Cooking Ribbon](changelog/data/CookingRibbonRepo.md) | Worlds/4 | added whole, 25 rows |
| [Cooking Rules](changelog/data/CookingRulesRepo.md) | Worlds/4 | added whole, 1 rows |
| [Cooking Spice](changelog/data/CookingSpiceRepo.md) | Worlds/4 | added whole, 26 rows |
| [Jewel Rules Facts](changelog/data/JewelRulesFacts.md) | Worlds/4 | added whole, 1 rows |
| [Lab Board Facts](changelog/data/LabBoardFacts.md) | Worlds/4 | added whole, 1 rows |
| [Lab Board Spot](changelog/data/LabBoardSpotRepo.md) | Worlds/4 | added whole, 42 rows |
| [Lab Bubble Levels Record Facts](changelog/data/LabBubbleLevelsRecordFacts.md) | Worlds/4 | added whole, 1 rows |
| [Rift Bonus Detail](changelog/data/RiftBonusDetailRepo.md) | Worlds/4 | added whole, 13 rows |
| [Rift Construct Mastery Facts](changelog/data/RiftConstructMasteryFacts.md) | Worlds/4 | added whole, 7 rows |
| [Rift Level](changelog/data/RiftLevelRepo.md) | Worlds/4 | added whole, 66 rows |
| [Rift Skill Mastery Facts](changelog/data/RiftSkillMasteryFacts.md) | Worlds/4 | added whole, 133 rows |
| [Bog Log Guess](changelog/data/BogLogGuessRepo.md) | Worlds/5 | added whole, 13 rows |
| [Divinity God](changelog/data/DivinityGodRepo.md) | Worlds/5 | 10 changed (10 of them only in fields these two captures did not both have) |
| [Divinity Style](changelog/data/DivinityStyleRepo.md) | Worlds/5 | 8 changed (8 of them only in fields these two captures did not both have) |
| [Gaming Box](changelog/data/GamingBoxRepo.md) | Worlds/5 | 1 changed |
| [Gaming Crown Facts](changelog/data/GamingCrownFacts.md) | Worlds/5 | added whole, 1 rows |
| [Gaming Import](changelog/data/GamingImportRepo.md) | Worlds/5 | added whole, 9 rows |
| [Gaming Mutation](changelog/data/GamingMutationRepo.md) | Worlds/5 | added whole, 9 rows |
| [Gaming Palette Place](changelog/data/GamingPalettePlaceRepo.md) | Worlds/5 | added whole, 37 rows |
| [Gaming Palette](changelog/data/GamingPaletteRepo.md) | Worlds/5 | 37 changed (37 of them only in fields these two captures did not both have) |
| [Gaming Palette Rule Facts](changelog/data/GamingPaletteRuleFacts.md) | Worlds/5 | added whole, 1 rows |
| [Gaming Palette Tip](changelog/data/GamingPaletteTipRepo.md) | Worlds/5 | added whole, 8 rows |
| [Gaming Seashell Rank Facts](changelog/data/GamingSeashellRankFacts.md) | Worlds/5 | added whole, 45 rows |
| [Gaming Shop Upgrade](changelog/data/GamingShopUpgradeRepo.md) | Worlds/5 | added whole, 21 rows |
| [Gaming Snail Rank Facts](changelog/data/GamingSnailRankFacts.md) | Worlds/5 | added whole, 56 rows |
| [Gaming Superbit Place](changelog/data/GamingSuperbitPlaceRepo.md) | Worlds/5 | added whole, 72 rows |
| [Gaming Superbit](changelog/data/GamingSuperbitRepo.md) | Worlds/5 | 1 added, 1 removed |
| [Amp Debuff Facts](changelog/data/AmpDebuffFacts.md) | Worlds/5/Hole | added whole, 8 rows |
| [Bell Bonus](changelog/data/BellBonusRepo.md) | Worlds/5/Hole | 7 changed (7 of them only in fields these two captures did not both have) |
| [Bell Method Odds Record Facts](changelog/data/BellMethodOddsRecordFacts.md) | Worlds/5/Hole | added whole, 1 rows |
| [Bell Method](changelog/data/BellMethodRepo.md) | Worlds/5/Hole | added whole, 6 rows |
| [Bolaia Study](changelog/data/BolaiaStudyRepo.md) | Worlds/5/Hole | added whole, 18 rows |
| [Bravery Enemy](changelog/data/BraveryEnemyRepo.md) | Worlds/5/Hole | added whole, 25 rows |
| [Bravery Line](changelog/data/BraveryLineRepo.md) | Worlds/5/Hole | added whole, 30 rows |
| [Bravery Overflow Name Facts](changelog/data/BraveryOverflowNameFacts.md) | Worlds/5/Hole | added whole, 1 rows |
| [Cosmo Upgrade](changelog/data/CosmoUpgradeRepo.md) | Worlds/5/Hole | 33 changed (33 of them only in fields these two captures did not both have) |
| [Cove Upgrade](changelog/data/CoveUpgradeRepo.md) | Worlds/5/Hole | added whole, 24 rows |
| [Den Amplifier](changelog/data/DenAmplifierRepo.md) | Worlds/5/Hole | added whole, 8 rows |
| [Fountain Upgrade Fill](changelog/data/FountainUpgradeFillRepo.md) | Worlds/5/Hole | added whole, 17 rows |
| [Fountain Upgrade](changelog/data/FountainUpgradeRepo.md) | Worlds/5/Hole | 60 changed (60 of them only in fields these two captures did not both have) |
| [Gambit Bonus](changelog/data/GambitBonusRepo.md) | Worlds/5/Hole | added whole, 19 rows |
| [Harp Rules Record Facts](changelog/data/HarpRulesRecordFacts.md) | Worlds/5/Hole | added whole, 1 rows |
| [Harp String](changelog/data/HarpStringRepo.md) | Worlds/5/Hole | added whole, 7 rows |
| [Hole Building](changelog/data/HoleBuildingRepo.md) | Worlds/5/Hole | 107 changed (107 of them only in fields these two captures did not both have) |
| [Hole Measurement](changelog/data/HoleMeasurementRepo.md) | Worlds/5/Hole | added whole, 17 rows |
| [Hole Rules](changelog/data/HoleRulesRepo.md) | Worlds/5/Hole | added whole, 1 rows |
| [Jar Collectible Page](changelog/data/JarCollectiblePageRepo.md) | Worlds/5/Hole | added whole, 40 rows |
| [Jar Collectible](changelog/data/JarCollectibleRepo.md) | Worlds/5/Hole | added whole, 40 rows |
| [Jar Type](changelog/data/JarTypeRepo.md) | Worlds/5/Hole | added whole, 10 rows |
| [Justice Case](changelog/data/JusticeCaseRepo.md) | Worlds/5/Hole | added whole, 90 rows |
| [Justice Ending Facts](changelog/data/JusticeEndingFacts.md) | Worlds/5/Hole | added whole, 1 rows |
| [Justice Rule Facts](changelog/data/JusticeRuleFacts.md) | Worlds/5/Hole | added whole, 1 rows |
| [Lamp Wish Cost Facts](changelog/data/LampWishCostFacts.md) | Worlds/5/Hole | added whole, 2 rows |
| [Lamp Wish](changelog/data/LampWishRepo.md) | Worlds/5/Hole | 12 changed (12 of them only in fields these two captures did not both have) |
| [Monument](changelog/data/MonumentRepo.md) | Worlds/5/Hole | added whole, 6 rows |
| [Monument Reward](changelog/data/MonumentRewardRepo.md) | Worlds/5/Hole | added whole, 58 rows |
| [Monument Reward Wave Facts](changelog/data/MonumentRewardWaveFacts.md) | Worlds/5/Hole | added whole, 30 rows |
| [Monument Unlock](changelog/data/MonumentUnlockRepo.md) | Worlds/5/Hole | added whole, 46 rows |
| [Well Sediment](changelog/data/WellSedimentRepo.md) | Worlds/5/Hole | added whole, 10 rows |
| [Measurement Rules Facts](changelog/data/MeasurementRulesFacts.md) | Worlds/5 | added whole, 1 rows |
| [Msa Bonus Facts](changelog/data/MsaBonusFacts.md) | Worlds/5 | added whole, 11 rows |
| [Sailing Artifact](changelog/data/SailingArtifactRepo.md) | Worlds/5 | 1 added, 1 removed |
| [Sailing Chest Tier Facts](changelog/data/SailingChestTierFacts.md) | Worlds/5 | added whole, 6 rows |
| [Sailing Island](changelog/data/SailingIslandRepo.md) | Worlds/5 | 1 added, 1 removed, 16 changed (16 of them only in fields these two captures did not both have) |
| [Sailing Slot Cost Facts](changelog/data/SailingSlotCostFacts.md) | Worlds/5 | added whole, 19 rows |
| [Slab Item Order](changelog/data/SlabItemOrderRepo.md) | Worlds/5 | 5 added, 1813 changed |
| [Slab Rules](changelog/data/SlabRulesRepo.md) | Worlds/5 | added whole, 1 rows |
| [Beanstalk Food](changelog/data/BeanstalkFoodRepo.md) | Worlds/6 | added whole, 17 rows |
| [Emperor Bonus](changelog/data/EmperorBonusRepo.md) | Worlds/6 | 12 changed (12 of them only in fields these two captures did not both have) |
| [Emporium Unlock Facts](changelog/data/EmporiumUnlockFacts.md) | Worlds/6 | added whole, 6 rows |
| [Exotic Market Upgrade](changelog/data/ExoticMarketUpgradeRepo.md) | Worlds/6 | 60 changed (60 of them only in fields these two captures did not both have) |
| [Farming Crop](changelog/data/FarmingCropRepo.md) | Worlds/6 | added whole, 330 rows |
| [Farming Crop Scientist](changelog/data/FarmingCropScientistRepo.md) | Worlds/6 | added whole, 10 rows |
| [Farming Event Sticker](changelog/data/FarmingEventStickerRepo.md) | Worlds/6 | added whole, 2 rows |
| [Farming Land Rank Upgrade](changelog/data/FarmingLandRankUpgradeRepo.md) | Worlds/6 | added whole, 20 rows |
| [Farming Market Upgrade](changelog/data/FarmingMarketUpgradeRepo.md) | Worlds/6 | 16 changed (16 of them only in fields these two captures did not both have) |
| [Farming Sticker](changelog/data/FarmingStickerRepo.md) | Worlds/6 | added whole, 7 rows |
| [Jade Emporium Order](changelog/data/JadeEmporiumOrderRepo.md) | Worlds/6 | added whole, 56 rows |
| [Jade Emporium Rules](changelog/data/JadeEmporiumRulesRepo.md) | Worlds/6 | added whole, 1 rows |
| [Jade Emporium Upgrade](changelog/data/JadeEmporiumUpgradeRepo.md) | Worlds/6 | 1 added |
| [Medal Seeds Facts](changelog/data/MedalSeedsFacts.md) | Worlds/6 | added whole, 1 rows |
| [Sneaking Floor](changelog/data/SneakingFloorRepo.md) | Worlds/6 | added whole, 12 rows |
| [Sneaking Item](changelog/data/SneakingItemRepo.md) | Worlds/6 | 1 added, 33 changed (33 of them only in fields these two captures did not both have) |
| [Sneaking Mastery Loot](changelog/data/SneakingMasteryLootRepo.md) | Worlds/6 | added whole, 13 rows |
| [Sneaking Mastery](changelog/data/SneakingMasteryRepo.md) | Worlds/6 | added whole, 8 rows |
| [Sneaking Mastery Scaling Facts](changelog/data/SneakingMasteryScalingFacts.md) | Worlds/6 | added whole, 4 rows |
| [Sneaking Rules Facts](changelog/data/SneakingRulesFacts.md) | Worlds/6 | added whole, 1 rows |
| [Sneaking Twin](changelog/data/SneakingTwinRepo.md) | Worlds/6 | added whole, 12 rows |
| [Sneaking Upgrade](changelog/data/SneakingUpgradeRepo.md) | Worlds/6 | 4 added, 1 removed, 27 changed (26 of them only in fields these two captures did not both have) |
| [Summoning Battle](changelog/data/SummoningBattleRepo.md) | Worlds/6 | added whole, 128 rows |
| [Summoning Endless Round](changelog/data/SummoningEndlessRoundRepo.md) | Worlds/6 | added whole, 40 rows |
| [Summoning Stone](changelog/data/SummoningStoneRepo.md) | Worlds/6 | added whole, 9 rows |
| [Summoning Upgrade](changelog/data/SummoningUpgradeRepo.md) | Worlds/6 | 81 changed (81 of them only in fields these two captures did not both have) |
| [Summoning Win Bonus](changelog/data/SummoningWinBonusRepo.md) | Worlds/6 | added whole, 32 rows |
| [Armory Fills Facts](changelog/data/ArmoryFillsFacts.md) | Worlds/7 | added whole, 1 rows |
| [Armory Upgrade](changelog/data/ArmoryUpgradeRepo.md) | Worlds/7 | 83 changed (78 of them only in fields these two captures did not both have) |
| [Big Fish Bonus](changelog/data/BigFishBonusRepo.md) | Worlds/7 | 7 changed (7 of them only in fields these two captures did not both have) |
| [Bubba Bonus](changelog/data/BubbaBonusRepo.md) | Worlds/7 | added whole, 7 rows |
| [Bubba Charisma](changelog/data/BubbaCharismaRepo.md) | Worlds/7 | added whole, 6 rows |
| [Bubba Fills](changelog/data/BubbaFillsRepo.md) | Worlds/7 | added whole, 1 rows |
| [Bubba Gift](changelog/data/BubbaGiftRepo.md) | Worlds/7 | added whole, 6 rows |
| [Bubba Megaflesh](changelog/data/BubbaMegafleshRepo.md) | Worlds/7 | added whole, 12 rows |
| [Bubba Upgrade](changelog/data/BubbaUpgradeRepo.md) | Worlds/7 | 28 changed (28 of them only in fields these two captures did not both have) |
| [Button Bonus Facts](changelog/data/ButtonBonusFacts.md) | Worlds/7 | added whole, 9 rows |
| [Button Press](changelog/data/ButtonPressRepo.md) | Worlds/7 | added whole, 500 rows |
| [Clamworks Promotion](changelog/data/ClamworksPromotionRepo.md) | Worlds/7 | added whole, 12 rows |
| [Clamworks Upgrade](changelog/data/ClamworksUpgradeRepo.md) | Worlds/7 | added whole, 9 rows |
| [Coral Kid Swap Facts](changelog/data/CoralKidSwapFacts.md) | Worlds/7 | added whole, 1 rows |
| [Coral Kid Upgrade](changelog/data/CoralKidUpgradeRepo.md) | Worlds/7 | added whole, 12 rows |
| [Coral Reef Fill Facts](changelog/data/CoralReefFillFacts.md) | Worlds/7 | added whole, 4 rows |
| [Coral Reef Fish](changelog/data/CoralReefFishRepo.md) | Worlds/7 | added whole, 5 rows |
| [Coral Reef Upgrade](changelog/data/CoralReefUpgradeRepo.md) | Worlds/7 | 1 changed |
| [Dancing Coral Upgrade](changelog/data/DancingCoralUpgradeRepo.md) | Worlds/7 | added whole, 9 rows |
| [Gallery Slot Grade Facts](changelog/data/GallerySlotGradeFacts.md) | Worlds/7 | added whole, 5 rows |
| [Jelly Cell](changelog/data/JellyCellRepo.md) | Worlds/7 | added whole, 9 rows |
| [Jelly Fever Facts](changelog/data/JellyFeverFacts.md) | Worlds/7 | added whole, 6 rows |
| [Jelly Obstruction](changelog/data/JellyObstructionRepo.md) | Worlds/7 | added whole, 72 rows |
| [Jelly Rules Facts](changelog/data/JellyRulesFacts.md) | Worlds/7 | added whole, 1 rows |
| [Jelly Upgrade Fill](changelog/data/JellyUpgradeFillRepo.md) | Worlds/7 | added whole, 10 rows |
| [Jelly Upgrade](changelog/data/JellyUpgradeRepo.md) | Worlds/7 | added whole, 40 rows |
| [Legend Talent Fill](changelog/data/LegendTalentFillRepo.md) | Worlds/7 | added whole, 4 rows |
| [Legend Talent](changelog/data/LegendTalentRepo.md) | Worlds/7 | 40 changed (39 of them only in fields these two captures did not both have) |
| [Marble Drops Facts](changelog/data/MarbleDropsFacts.md) | Worlds/7 | added whole, 1 rows |
| [Mega Reward Facts](changelog/data/MegaRewardFacts.md) | Worlds/7 | added whole, 22 rows |
| [Minehead Glimbo Trade](changelog/data/MineheadGlimboTradeRepo.md) | Worlds/7 | added whole, 22 rows |
| [Minehead Opponent](changelog/data/MineheadOpponentRepo.md) | Worlds/7 | added whole, 32 rows |
| [Minehead Rules](changelog/data/MineheadRulesRepo.md) | Worlds/7 | added whole, 1 rows |
| [Minehead Upgrade Fill](changelog/data/MineheadUpgradeFillRepo.md) | Worlds/7 | added whole, 9 rows |
| [Minehead Upgrade](changelog/data/MineheadUpgradeRepo.md) | Worlds/7 | 30 changed (30 of them only in fields these two captures did not both have) |
| [Nametag Deposit Facts](changelog/data/NametagDepositFacts.md) | Worlds/7 | added whole, 5 rows |
| [Orblet Glorification](changelog/data/OrbletGlorificationRepo.md) | Worlds/7 | added whole, 1 rows |
| [Orblet Market Price](changelog/data/OrbletMarketPriceRepo.md) | Worlds/7 | added whole, 10 rows |
| [Orblet Market Upgrade](changelog/data/OrbletMarketUpgradeRepo.md) | Worlds/7 | 10 changed (10 of them only in fields these two captures did not both have) |
| [Orion Bonus](changelog/data/OrionBonusRepo.md) | Worlds/7 | added whole, 6 rows |
| [Orion Fills Facts](changelog/data/OrionFillsFacts.md) | Worlds/7 | added whole, 1 rows |
| [Orion Upgrade](changelog/data/OrionUpgradeRepo.md) | Worlds/7 | 9 changed (9 of them only in fields these two captures did not both have) |
| [Outpost Command Rank Facts](changelog/data/OutpostCommandRankFacts.md) | Worlds/7 | added whole, 8 rows |
| [Poppy Bonus](changelog/data/PoppyBonusRepo.md) | Worlds/7 | added whole, 7 rows |
| [Poppy Upgrade](changelog/data/PoppyUpgradeRepo.md) | Worlds/7 | 20 changed (20 of them only in fields these two captures did not both have) |
| [Research Grid Bonus](changelog/data/ResearchGridBonusRepo.md) | Worlds/7 | 240 changed (237 of them only in fields these two captures did not both have) |
| [Research Lens Fill](changelog/data/ResearchLensFillRepo.md) | Worlds/7 | added whole, 1 rows |
| [Research Magnifier](changelog/data/ResearchMagnifierRepo.md) | Worlds/7 | added whole, 3 rows |
| [Research Posty Note](changelog/data/ResearchPostyNoteRepo.md) | Worlds/7 | added whole, 14 rows |
| [Research Shape](changelog/data/ResearchShapeRepo.md) | Worlds/7 | added whole, 10 rows |
| [Royal Outpost](changelog/data/RoyalOutpostRepo.md) | Worlds/7 | added whole, 117 rows |
| [Royal Parchment Drops Facts](changelog/data/RoyalParchmentDropsFacts.md) | Worlds/7 | added whole, 1 rows |
| [Royal Statue](changelog/data/RoyalStatueRepo.md) | Worlds/7 | added whole, 8 rows |
| [Spelunking Auto Mode](changelog/data/SpelunkingAutoModeRepo.md) | Worlds/7 | added whole, 1 rows |
| [Spelunking Chapter](changelog/data/SpelunkingChapterRepo.md) | Worlds/7 | 6 changed |
| [Spelunking Page Read Facts](changelog/data/SpelunkingPageReadFacts.md) | Worlds/7 | added whole, 48 rows |
| [Spelunking Rules](changelog/data/SpelunkingRulesRepo.md) | Worlds/7 | added whole, 1 rows |
| [Spelunking Tool](changelog/data/SpelunkingToolRepo.md) | Worlds/7 | added whole, 7 rows |
| [Spelunking Upgrade](changelog/data/SpelunkingUpgradeRepo.md) | Worlds/7 | 68 changed (68 of them only in fields these two captures did not both have) |
| [Sushi Knowledge Bonus](changelog/data/SushiKnowledgeBonusRepo.md) | Worlds/7 | added whole, 64 rows |
| [Sushi](changelog/data/SushiRepo.md) | Worlds/7 | 5 changed |
| [Sushi Station Upgrade](changelog/data/SushiStationUpgradeRepo.md) | Worlds/7 | 46 changed (45 of them only in fields these two captures did not both have) |
| [Sushi Upgrade Fills](changelog/data/SushiUpgradeFillsRepo.md) | Worlds/7 | added whole, 22 rows |
| [Tome Epilogue Bonus](changelog/data/TomeEpilogueBonusRepo.md) | Worlds/7 | added whole, 10 rows |
| [Zenith Market Cost Facts](changelog/data/ZenithMarketCostFacts.md) | Worlds/7 | added whole, 1 rows |
| [Zenith Market Upgrade](changelog/data/ZenithMarketUpgradeRepo.md) | Worlds/7 | 1 added, 11 changed (11 of them only in fields these two captures did not both have) |

## Logic

**85** functions changed, 1468 rules unchanged. 56 of 1064 changes read as prose, 720 in rules shown whole.

| Function | What changed |
| --- | --- |
| [MenagerieStuff](changelog/logic/MenagerieStuff.md) | added whole, 50 rules |
| [OpenInvSpace](changelog/logic/OpenInvSpace.md) | added whole, 1 rules |
| [AFKcode](changelog/logic/AFKcode.md) | 5 changed |
| [AFKfoodsTimeRedux](changelog/logic/AFKfoodsTimeRedux.md) | 1 changed |
| [AFKgainrates](changelog/logic/AFKgainrates.md) | 9 changed |
| [AFKgains](changelog/logic/AFKgains.md) | 10 changed |
| [ActionBlock](changelog/logic/ActionBlock.md) | 9 changed |
| [ArbCode2Input](changelog/logic/ArbCode2Input.md) | 1 changed |
| [ArbitraryCode](changelog/logic/ArbitraryCode.md) | 6 changed |
| [ArcadeBonus](changelog/logic/ArcadeBonus.md) | 1 changed |
| [ArcaneType](changelog/logic/ArcaneType.md) | 2 changed |
| [AtomCollider](changelog/logic/AtomCollider.md) | 3 changed |
| [Breeding](changelog/logic/Breeding.md) | 2 added, 4 changed |
| [Bubbastuff](changelog/logic/Bubbastuff.md) | 4 changed |
| [CalcAwayKills](changelog/logic/CalcAwayKills.md) | 1 changed |
| [CastAttackofID1](changelog/logic/CastAttackofID1.md) | 1 changed |
| [CauldronStats](changelog/logic/CauldronStats.md) | 1 changed |
| [ColosseumAction](changelog/logic/ColosseumAction.md) | 1 changed |
| [CommaNotation](changelog/logic/CommaNotation.md) | 1 changed |
| [CookingR](changelog/logic/CookingR.md) | 2 changed |
| [CreateDmgPixel](changelog/logic/CreateDmgPixel.md) | 1 changed |
| [DamageDealed](changelog/logic/DamageDealed.md) | 1 changed |
| [DealDmgToPlayer](changelog/logic/DealDmgToPlayer.md) | 1 changed |
| [DialogueETC](changelog/logic/DialogueETC.md) | 1 changed |
| [Divinity](changelog/logic/Divinity.md) | 3 changed |
| [DoActionOnActor](changelog/logic/DoActionOnActor.md) | 1 changed |
| [Dreamstuff](changelog/logic/Dreamstuff.md) | 1 changed |
| [DungAction](changelog/logic/DungAction.md) | 8 changed |
| [DungeonCalc](changelog/logic/DungeonCalc.md) | 4 changed |
| [DungeonStat](changelog/logic/DungeonStat.md) | 2 changed |
| [ExpMulti](changelog/logic/ExpMulti.md) | 1 changed |
| [FarmingStuffs](changelog/logic/FarmingStuffs.md) | 2 added, 5 changed |
| [FishingToolkit](changelog/logic/FishingToolkit.md) | 1 changed |
| [ForgeStats](changelog/logic/ForgeStats.md) | 1 changed |
| [Gallery](changelog/logic/Gallery.md) | 2 changed |
| [GamingStatType](changelog/logic/GamingStatType.md) | 2 added, 2 changed |
| [GenerateMonsterDrops](changelog/logic/GenerateMonsterDrops.md) | 1 changed |
| [GetSetBonus](changelog/logic/GetSetBonus.md) | 1 changed |
| [GiveItem](changelog/logic/GiveItem.md) | 1 changed |
| [Holes](changelog/logic/Holes.md) | 2 changed |
| [Holes2](changelog/logic/Holes2.md) | 2 changed |
| [HourlyKillRate](changelog/logic/HourlyKillRate.md) | 2 changed |
| [ItemUsed](changelog/logic/ItemUsed.md) | 2 changed |
| [JellyOperation](changelog/logic/JellyOperation.md) | 8 changed |
| [KilledMonsterType](changelog/logic/KilledMonsterType.md) | 1 changed |
| [Labb](changelog/logic/Labb.md) | 2 changed |
| [LoadPlayerInfo](changelog/logic/LoadPlayerInfo.md) | 1 changed |
| [MaxCapacity](changelog/logic/MaxCapacity.md) | 1 removed |
| [MealBonus](changelog/logic/MealBonus.md) | 1 changed |
| [Minehead](changelog/logic/Minehead.md) | 4 changed |
| [Ninja](changelog/logic/Ninja.md) | 5 changed |
| [Pathfinder](changelog/logic/Pathfinder.md) | 1 changed |
| [PetStuff](changelog/logic/PetStuff.md) | 3 changed |
| [RNGitemdrop](changelog/logic/RNGitemdrop.md) | 8 changed |
| [RandomEvent](changelog/logic/RandomEvent.md) | 1 changed |
| [Refinery](changelog/logic/Refinery.md) | 1 changed |
| [RemoveQuestFromHelper](changelog/logic/RemoveQuestFromHelper.md) | 1 changed |
| [ResearchStuff](changelog/logic/ResearchStuff.md) | 3 changed |
| [ReturnClasses](changelog/logic/ReturnClasses.md) | 1 changed |
| [RiftStuff](changelog/logic/RiftStuff.md) | 2 changed |
| [RoyalG](changelog/logic/RoyalG.md) | 2 changed |
| [Sailing](changelog/logic/Sailing.md) | 4 added, 6 changed |
| [SkillStats](changelog/logic/SkillStats.md) | 10 changed |
| [Spelunk](changelog/logic/Spelunk.md) | 6 changed |
| [Stuff2](changelog/logic/Stuff2.md) | 9 added, 1 changed |
| [Summoning](changelog/logic/Summoning.md) | 6 changed |
| [Summoning2](changelog/logic/Summoning2.md) | 6 changed |
| [SushiStuff](changelog/logic/SushiStuff.md) | 2 changed |
| [TalentCalc](changelog/logic/TalentCalc.md) | 1 changed |
| [Thingies](changelog/logic/Thingies.md) | 6 added, 10 changed |
| [TotalStats](changelog/logic/TotalStats.md) | 15 changed |
| [TrappingStuffs](changelog/logic/TrappingStuffs.md) | 3 changed |
| [Windwalker](changelog/logic/Windwalker.md) | 1 changed |
| [WorkbenchStuff](changelog/logic/WorkbenchStuff.md) | 1 added, 6 changed |
| [WorshipStuff](changelog/logic/WorshipStuff.md) | 1 changed |
| [add_new_player_to_database](changelog/logic/add_new_player_to_database.md) | 1 changed |
| [afkAttackBonses](changelog/logic/afkAttackBonses.md) | 1 changed |
| [cauldronp2wbonuses](changelog/logic/cauldronp2wbonuses.md) | 2 changed |
| [givReward](changelog/logic/givReward.md) | 1 changed |
| [killmonsterQuest](changelog/logic/killmonsterQuest.md) | 2 changed |
| [linesofText](changelog/logic/linesofText.md) | 1 changed |
| [organizeCoinTXT](changelog/logic/organizeCoinTXT.md) | 1 changed |
| [performETCaction](changelog/logic/performETCaction.md) | 2 changed |
| [skillstats2](changelog/logic/skillstats2.md) | 5 changed |
| [totalcointypes](changelog/logic/totalcointypes.md) | 1 changed |

## 4. ASSETS -- what art was added, removed or redrawn

```
Assets: 1.22 -> 1.23

NEW art (186)
    assets/data/ArcBallOmega.png  (Omega Arcade Ball)
    assets/data/ArcBallOmega_x1.png
    assets/data/ArtiStand0g.png
    assets/data/ArtiStand1g.png
    assets/data/Atom16.png
    assets/data/CKsing.png  (Singularity Spiral)
    assets/data/CKsing_x1.png
    assets/data/CaveEnterB.png
    assets/data/CogSm_10.png
    assets/data/CogSma10.png
    assets/data/CogSmb10.png
    assets/data/CogSq2.png
    assets/data/Coins26.png
    assets/data/Coins27.png
    assets/data/Coins28.png
    assets/data/Coins29.png
    assets/data/Coins30.png
    assets/data/ConTowerJelly.png
    assets/data/EquipmentGown9.png  (Celebration Gown)
    assets/data/EquipmentGown9_x1.png
    assets/data/EquipmentNametagReplica43.png  (Tome Immortal Nametag)
    assets/data/EquipmentNametagReplica43_x1.png
    assets/data/LumiJel.png
    assets/data/LumiJelS.png
    assets/data/M_z.png
    assets/data/MenaIconO0.png
    assets/data/MenaIconO1.png
    assets/data/MenaIconO10.png
    assets/data/MenaIconO11.png
    assets/data/MenaIconO12.png
    assets/data/MenaIconO13.png
    assets/data/MenaIconO14.png
    assets/data/MenaIconO15.png
    assets/data/MenaIconO16.png
    assets/data/MenaIconO17.png
    assets/data/MenaIconO18.png
    assets/data/MenaIconO19.png
    assets/data/MenaIconO2.png
    assets/data/MenaIconO20.png
    assets/data/MenaIconO21.png
    ... and 146 more

REMOVED art (0)
    none

REDRAWN (102)
    assets/data/2CardsF51.png  (Burned Tunnel Card)  [1,492 -> 1,504 bytes]
    assets/data/Arti40.png  [660 -> 576 bytes]
    assets/data/Atom15.png  [8,389 -> 8,391 bytes]
    assets/data/CardsF51.png  (Burned Tunnel Card)  [1,358 -> 1,312 bytes]
    assets/data/CaveDoor8.png
    assets/data/CaveEnter.png  [952 -> 969 bytes]
    assets/data/LegendTalentIcon40.png  [1,577 -> 2,610 bytes]
    assets/data/LegendTalentIcon41.png  [1,589 -> 2,653 bytes]
    assets/data/LegendTalentIcon42.png  [1,583 -> 2,676 bytes]
    assets/data/LegendTalentIcon43.png  [1,602 -> 2,696 bytes]
    assets/data/LegendTalentIcon44.png  [1,590 -> 2,715 bytes]
    assets/data/LegendTalentIcon45.png  [1,595 -> 2,666 bytes]
    assets/data/LegendTalentIcon46.png  [1,603 -> 2,687 bytes]
    assets/data/LegendTalentIcon47.png  [1,598 -> 2,735 bytes]
    assets/data/LegendTalentIcon48.png  [1,599 -> 2,696 bytes]
    assets/data/LegendTalentIcon49.png  [1,598 -> 2,708 bytes]
    assets/data/MTXshopPica5.png  [19,929 -> 20,181 bytes]
    assets/data/NjJupg47.png  (Menagerie Maxxing)  [1,148 -> 2,195 bytes]
    assets/data/NjUpgI28.png  [1,179 -> 1,452 bytes]
    assets/data/OffersBG0.png  [27,370 -> 24,799 bytes]
    assets/data/OffersBG1.png  [26,849 -> 28,522 bytes]
    assets/data/OffersBG2.png  [28,548 -> 29,526 bytes]
    assets/data/OffersBGc0.png  [12,691 -> 9,841 bytes]
    assets/data/OffersBGc1.png  [12,424 -> 12,509 bytes]
    assets/data/OffersBGc2.png  [12,126 -> 10,409 bytes]
    assets/data/PachiShopBG.png  [8,063 -> 8,580 bytes]
    assets/data/PachiShopICON73.png  [144 -> 1,462 bytes]
    assets/data/ReefA0.png  [307 -> 368 bytes]
    assets/data/ReefA1.png  [472 -> 912 bytes]
    assets/data/ReefBG1.png  [4,274 -> 9,591 bytes]
    assets/data/Spelunking6.png  (Chapter Seven 'Burning Crusade')  [1,298 -> 1,315 bytes]
    assets/data/Spelunking6_x1.png  [1,186 -> 1,156 bytes]
    assets/data/aShopItems16.png  [107 -> 1,662 bytes]
    assets/data/behaviors.mbs  [55,907 -> 56,328 bytes]
    assets/data/game.mbs  [7,231 -> 7,266 bytes]
    assets/data/resources.mbs  [61,405 -> 61,879 bytes]
    assets/data/scene-137.mbs  (uAquaaTown)  [1,485 -> 1,558 bytes]
    assets/data/scene-139.mbs  (uAquaA2)  [657 -> 673 bytes]
    assets/data/scene-142.mbs  (uAquaA5)  [716 -> 739 bytes]
    assets/data/scene-154.mbs  (uAquaB5)  [701 -> 697 bytes]
    ... and 62 more

REPACKED (same picture, different bytes) (0)
    none

RESIZED (no hash to confirm) (0)
    none

CHANGES BY FAMILY (22)
    font-                        56
    MenaIconY                    35
    MenaIconO                    25
    MenaIconP                    25
    PachiShopICON                13
    LegendTalentIcon             10
    scene-                       9
    NjJupg                       8
    MenaJelly                    7
    MenaJellyS                   7
    MenaJellyBG                  6
    Coins                        5
    sprite-45-                   5
    sprite-673-                  5
    NjUpgI                       4
    MenaOrb                      3
    OffersBG                     3
    OffersBGc                    3
    Atom                         2
    MenaShell                    2
    Plat                         2
    ReefA                        2

unchanged: 18562
```

## 5. MAPS -- which places changed, and what they look like now

2 of 162 maps changed.

### uAquaB9

- nothing that is drawn: regions differ

### uAquaaTown

- 1 actor(s) added: Scenery3 19
- regions 18 -> 19

