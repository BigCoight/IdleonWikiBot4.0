# Wiki table sources

Every kind-1 table in [`wiki-tables.md`](wiki-tables.md), mapped to the game's own
list (`CustomLists.<Name>`, the section file `generated/sections/1.22/<Name>.json`),
with a proposed repository, model and columns for each table that has no
repository yet. Build 1.22. Evidence per table, with column proposals and
unlabelled positions, is in the appendices.

Notation: `Research[39]` is entry 39 of a list whose entries are themselves lists.
"Computed in code" means the values are literals or arithmetic in the bundle's
code (named by the function or expression that computes them), not a custom list.

## What one sweep can add

The 407 tables with no repository fall into five groups:

| Group | Needs | What it takes |
| --- | ---: | --- |
| **New repository from a custom list** | 46 repositories | Run `new-repo` on a section (or on an entry of a composite list), then name the columns as proposed below. This is the one sweep. |
| **Extend a repository that already reads the list** | 9 | Add a field or a sub-list model to an existing repository. |
| **Computed in code** | see below | Values are code literals or formulas. They need either an extractor pass for code literals or a formula in `core/logic`. They cannot come from `new-repo`. |
| **Already modelled; only presentation is missing** | 4 | Colosseum waves, Post Office orders, event quests, and most of the Worlds area features. |
| **Not in the game's data** | 5 | Automation Arm, gallery slot sources, Killroy room upgrades (not found), cavern credits, older event editions. These are the wiki's own (kind 2). |

### The sweep: new repositories from a custom list

| Proposed repository | Model | Custom list | Category | Key | Wiki tables it fills |
| --- | --- | --- | --- | --- | --- |
| `FlagRequirementRepo` | `FlagRequirement` | `FlagReqs` | Worlds/3 | index | Construction "Flags" |
| `CogBoostAreaRepo` | `CogBoostArea` | `CogMatrices` | Worlds/3 | cog | Construction "Cogs" (boost areas; names and stats computed in code) |
| `WorshipWaveRepo` | `WorshipWave` | `WorshipInfo` | Worlds/3 | wave | Worship "Enemy Rank" (rank and colour text are the wiki's) |
| `CharacterSlotRepo` | `CharacterSlot` | `NewCharLvReq` | Misc | slot | Character Creation "Character Slot Unlocks" |
| `ObolSlotRepo` | `ObolSlot` | `ObolXYcoords[0]`, `[1]` | Misc | slot | Obols "Equipping Obols" (level requirements) |
| `RandomEventRewardRepo` | `RandomEventReward` | `scripts.CustomMaps` `RandoMap`, `RANDOlist[81..86]` | Misc | event | Random Events |
| `GamingMutationRepo` | `GamingMutation` | `RandoListo2[0]` | Worlds/5 | index | Gaming "Mutation" |
| `GamingImportRepo` | `GamingImport` | `RandoListo2[1]`, `[2]`, `[4]`, `[5]`, `GamingBoxes` | Worlds/5 | index | Gaming "Imports" |
| `PaletteTipRepo` | `PaletteTip` | `Spelunky[15]` | Worlds/5 | index | Gaming "Palette" messages |
| `LandRankUpgradeRepo` | `LandRankUpgrade` | `NinjaInfo[34..37]` | Worlds/6 | name | Farming "Land Rank Database" |
| `StickerRepo` | `Sticker` | `Research[23..25]` | Worlds/6 | seed | Farming "Sticker Depot" |
| `SneakingFloorRepo` | `SneakingFloor` | `NinjaInfo[3]`, `[9..23]` | Worlds/6 | floor | Sneaking "Floors" |
| `NinjaTwinRepo` | `NinjaTwin` | `NinjaInfo[7]`, `[8]` | Worlds/6 | slot | Sneaking "Untying" |
| `SummoningBattleRepo` | `SummoningBattle` | `SummonEnemies` (15 sub-lists) | Worlds/6 | enemy | Summoning "Stone Battles"; Underground Overgrowth "Gambit Challenges" (`SummonEnemies[4][100..105]`) |
| `MineheadOpponentRepo` | `MineheadOpponent` | `Research[10]`, `[11]`, `[15]`, `[16]`, `[19]`, `[20]` | Worlds/7 | position | Mr Minehead's Depth Charge "Opponents & Bonuses" (HP and charges computed in code) |
| `TomeEpilogueBonusRepo` | `TomeEpilogueBonus` | `Spelunky[20]`, `[21]` | Worlds/7 | index | Coral Reef "Corals" #3; tome bonuses |
| `CoralReefFishRepo` | `CoralReefFish` | `Spelunky[19]` | Worlds/7 | index | Coral Reef "Fish" |
| `CoralKidUpgradeRepo` | `CoralKidUpgrade` | `Spelunky[25]` | Worlds/7 | index | Coral Kid (cost, unlock and bonus computed in code) |
| `DancingCoralRepo` | `DancingCoral` | `Spelunky[22..24]`, `TowerInfo[18+s][0]` | Worlds/7 | index | Dancing Coral "Upgrades" |
| `ClamworksUpgradeRepo` | `ClamworksUpgrade` | `Spelunky[27..29]` | Worlds/7 | index | The Clamworks "Upgrades" (names are in no list) |
| `ClamworksPromotionRepo` | `ClamworksPromotion` | `Spelunky[30]` | Worlds/7 | level | The Clamworks "Bonuses" |
| `PostyNoteRepo` | `PostyNote` | `Research[6]`, `Research[2]` | Worlds/7 | index | Research "Posty Notes" |
| `ResearchShapeRepo` | `ResearchShape` | `Research[3..5]` (and `[0]`, `[1]`) | Worlds/7 | index | Research "Shapes" |
| `TomeBonusRepo` | `TomeBonus` | `NinjaInfo[33]` | Misc | index | The Tome "Tome Bonuses" |
| `BubbaGiftRepo` | `BubbaGift` | `Spelunky[39..41]` | Worlds/7 | index | Bubba "Gifts" |
| `BubbaBonusRepo` | `BubbaBonus` | `Spelunky[32]`, `[33]` | Worlds/7 | index | Bubba "Bonuses from Bubba" |
| `VipBookRepo` | `VipBook` | `RANDOlist[57]`, `TalentOrder[641+i]` | Misc | index | Talent Book Library "VIP Bookshelf" |
| `BallotBonusRepo` | `BallotBonus` | `NinjaInfo[38]` | Misc | index | Bonus Ballot |
| `MeritocracyBonusRepo` | `MeritocracyBonus` | `NinjaInfo[41]` | Misc | index | Multi Meritocracy |
| `DungeonRoomRepo` | `DungeonRoom` | `DungPlatforms` | Dungeon | index | Dungeons/Crypt of Snakenhotep "Set 1–3 Rooms" |
| `DungeonJobRepo` | `DungeonJob` | `Dungeon3Jobs` | Dungeon | index | Dungeons/Glacial Basement "Jobs" |
| `EventShopRepo` | `EventShopUpgrade` | `NinjaInfo[39]` | Misc | name | Events/Shop and 9 event pages' shop tables (W3) |
| `SedimentRepo` | `Sediment` | `HolesInfo[21]` | Worlds/5/Hole | index | Shallow Caverns "Sediments" (W2) |
| `DenAmplifierRepo` | `DenAmplifier` | `HolesInfo[28]` | Worlds/5/Hole | index | Shallow Caverns "Amplifiers" (W2) |
| `MonumentUnlockRepo` | `MonumentUnlock` | `HolesInfo[30]`, `[31]` | Worlds/5/Hole | monument, hour | Bravery, Justice and Wisdom hours (W2) |
| `MonumentRewardRepo` | `MonumentReward` | `HolesInfo[32]`, `[37]` | Worlds/5/Hole | monument, index | Rewards from Fighting, Judging and Thinking (W2) |
| `BraveryEnemyRepo` | `BraveryEnemy` | `HolesInfo[33]`, `[34]` | Worlds/5/Hole | index | Shallow Caverns "Enemy Dialogue" (W2) |
| `BraveryLineRepo` | `BraveryLine` | `HolesInfo[35]`, `[36]` | Worlds/5/Hole | kind, index | Shallow Caverns defeat and retreat dialogue (W2) |
| `HarpStringRepo` | `HarpString` | `HolesInfo[45]`, `[47]` | Worlds/5/Hole | index | Glowshroom Tunnels "Letter Strings" (W2) |
| `MeasurementRepo` | `Measurement` | `HolesInfo[49..55]` | Worlds/5/Hole | index | Minau "Measurements" (W2) |
| `BellMethodRepo` | `BellMethod` | `HolesInfo[60]` (and `[42]`, `[61]`) | Worlds/5/Hole | index | Shallow Caverns "Improvement Methods" (W2) |
| `JusticeCaseRepo` | `JusticeCase` | `HolesInfo[62]`, `[63]` | Worlds/5/Hole | index | Glowshroom Tunnels "NPC interactions" (W2) |
| `JarTypeRepo` | `JarType` | `HolesInfo[65]`, `[66]` | Worlds/5/Hole | index | Underground Overgrowth "Jar Types" (W2) |
| `JarCollectibleRepo` | `JarCollectible` | `HolesInfo[67]` | Worlds/5/Hole | index | Underground Overgrowth "Collectibles" (W2) |
| `BolaiaStudyRepo` | `BolaiaStudy` | `HolesInfo[68..70]` | Worlds/5/Hole | cavern | Bolaia (W2) |
| `GambitBonusRepo` | `GambitBonus` | `HolesInfo[71]` | Worlds/5/Hole | index | Underground Overgrowth "Gambit Bonuses" (W2) |

Several composite lists are already read by other repositories for other entries
(`NinjaInfo`, `Research`, `Spelunky`, `RANDOlist`, `RandoListo2`, `HolesInfo`). A new
repository reads its own entries of the same section and does not change the
existing ones. Fourteen of the 46 are W2's Caverns lists; `EventShopRepo` is W3's.

### Extend an existing repository

| Repository | Change | List | Tables |
| --- | --- | --- | --- |
| `VialRepo` | add the level thresholds (`VialLevel`) | `AlchemyVialQTYreq` | Alchemy/Vials "Vial Upgrades" |
| `InfiniteTerritoryRepo` | model column 20; wave HP is a formula | `TerritoryINF` | Breeding "Pet Arena" |
| `RandoListRepo` | forge max levels as rows (`RANDOlist[42]`); Pen Pals (`[59]`); boss taunts (`[73..75]`); Sneak Mastery (`[101]`) | `RANDOlist` | Forging, Trapping, Massive Troll, Sneaking |
| `RandoListo2Repo` | row models for entries 6 and 7 (Bog Log guesses) | `RandoListo2` | Gaming "Imports" #3 |
| `MapPortalsRepo` (`MapInfo`) | `world_map_label_x`, `world_map_label_y` | `MapDetails[i][2]` | Worlds (area positions) |
| `GameClassRepo` | fix the name offset (see Defects); read `ClassFamilyBonusDISPorder` | `ClassFamilyBonuses`, `ClassFamilyBonusDISPorder` | Classes, Codex "Family Bonuses" |
| `NinjaUpgradeRepo` | unlock level for rows 17–28 (computed: `Spelunk[13][3] > r − 17`) | `NinjaUpg` | Coral Reef "Corals" #2 |
| `OrionUpgradeRepo`, `PoppyUpgradeRepo` | split the bonus column off as `OrionBonus`/`PoppyBonus` (see Defects) | `Owlz` rows 1–6 and 10–16, column 4 | Orion and Poppy "Bonuses" |
| `BubbleRepo` | model column 4 (cost growth) of the Liquid Shop rows | `AlchemyDescription[5]` | Alchemy cost tables |

### Computed in code

These need an extraction of code literals, or a formula, before a repository can
hold them.

- **Code literals (an extractor pass):** dungeon summoning (`_DungINFO`, `MobSpawn<n>`), boss dialogue (`_customBlock_DialogueETC`, `_DeadDialogue`), megafish and megafeathers (behaviour initialisers), event box loot (`_customEvent_OpenEventBox`, `2`, `3`), event minigame prizes, the event shop lineup (`scripts.ActorEvents_670`), Masterius tasks, gaming snail names (`_GenINFO[132]`), skill mastery bonuses (`_GenINFO[95..98]`, `[112]`, `[113]`), anvil point costs (`Costs2TypeAnvilPA`), card pack odds and guild giftboxes (`_event_InvItem5custom`), level-up gifts (`_event_LevelUps`), birthday gift table, cog names, forge upgrade text, island expeditions, the Crossover rewards.
- **Formulas (in `core/logic`):** 17 of the 22 derived tables in Appendix E; crops (per-crop values from `SeedInfo` ranges), egg rarities, breedability hearts, kitchen upgrades, ribbons, kill caps, the Equinox bar, sailing chests, ship tiers, post office streaks, upgrade stones, cauldron charges, pet food, and 8 Caverns tables (opal costs, score requirements, wave HP, Monarch HP, bell costs, rupie types).
- **Computable now from held data:** Arcade bonus cost (already in `data_pages.py`), Elemental Sorcerer breakpoints (`decay` through `GameClassRepo`), Bog Log guesses (`RandoListo2[6]`, `[7]`), the Upgrade Vault per-level base.

### Defects found in existing repositories

- **`GameClassRepo` offsets class names by one** (verified). `NAME_OFFSET = 1` pairs `ClassFamilyBonuses[i]` with `ClassNames[i+1]`. The game indexes the tables together: `ClassNames[7]` = `WARRIOR` and `ClassFamilyBonuses[7]` = `+{_TOTAL_STR`, which is Warrior's bonus on the wiki. `ClassNames[2]` = `JOURNEYMAN` beside `+{_TOTAL_LUK`. The repository's docstring cites "entry 2 is `MAESTRO`", but `MAESTRO` is `ClassNames[3]`. Every family and account bonus the bot holds sits on the next class.
- **`OrionUpgradeRepo` and `PoppyUpgradeRepo`** model `Owlz` column 4 as the upgrade's `bonus`. According to the mapping, that column holds the shop's own bonuses (`OwlBonuses`, `RooBonuses`) and is not tied to the upgrade in the same row. Not verified here.
- **`InfiniteTerritoryRepo`** reads an enemy `Mob3` in wave 2 that the game does not spawn, according to the mapping. Not verified here.
- **Killroy's Slaughterhouse #4** is filed in the inventory as a formula table; its rows are `{{Sources/datarow}}` calls (kind 3). The judgement `where=r"Killroy Prime"` catches two tables and needs `index=3`.

### The wiki against 1.22

Found while mapping. These are to be corrected by the conversion, not by hand now.

| Page | The wiki | The game (1.22) |
| --- | --- | --- |
| Sailing, chests | out-of-date tier thresholds | `.2/.04/.006/2.3e-4/1e-8`; base chances 80/16/3.4% |
| Sailing, ships | 6 tiers | 7; the 7th frame at level 400, behind Research grid square 105 |
| The Tome | Red Tome Pages over 4000 points | over 8000 |
| Research, shapes | Cyan Hexagon and Maroon Triangle as multipliers | "+% Research EXP per highlighted bonus" |
| Dancing Coral | costs | the game's base divided by 1.01 on the wiki; 3 more placeholder entries in the game |
| Coral Kid | row 2 unlock empty | 600 |
| Cooking, ribbons | 20 ranks | 25 |
| Smithing, skill mastery | +10% | +25% |
| Gaming, snails | 51 | 56 |
| Summoning, stone battles | 107 | 108 |
| Sneaking, untie | 9 slots | 12 |
| Divinity, sacrifice costs row 0 | 50/100 | 49/97 |
| Arcane Cultist, crystal | thresholds from log10 | the game divides by 2.30259 (2.000x at 172,380,090 kills, wiki 172,375,471) |
| Upgrade Vault, 50–100 row | 3% | 2 |
| Killroy Prime | uncapped | damage bonus capped at 3.00x |
| Cauldron brewing | 15.58 at n = 4 | 20 |

### Tables whose repository already exists

The 335 kind-1 tables with a repository, and the lists behind it.

| Repository | Custom lists | Tables | Rows | Articles |
| --- | --- | ---: | ---: | --- |
| `TaskDescriptionRepo` | `TaskDescriptions` | 61 | 599 | Tasks/Blunder Hills, Tasks/Frostbite Tundra, Tasks/Hyperion Nebula, Tasks/Shimmerfin Deep and 3 more |
| `ButtonTaskRepo` | `ButtonTasks`, `Research` | 5 | 500 | The Button |
| `BubbleRepo` | `AlchemyDescription`, `AlchemyVialItemsPCT`, `AlchemyVialQTYreq` | 7 | 202 | Alchemy, Alchemy/High-IQ Cauldron, Alchemy/Kazam Cauldron, Alchemy/Power Cauldron and 1 more |
| `CompassUpgradeRepo` | `CompassUpg` | 6 | 160 | Wind Walker |
| `GemShopRepo` | `MTXinfo` | 3 | 144 | Gem Shop |
| `TaskUnlocksRepo` | `TaskUnlocks` | 6 | 128 | Tasks/Unlocks |
| `MapPortalsRepo` | `MapDetails` | 9 | 113 | Portal Requirements |
| `UpgradeVaultRepo` | `UpgradeVault` | 2 | 112 | Glimbo's Swap Meet, Upgrade Vault |
| `PetGeneRepo` | `PetGenes` | 5 | 102 | Breeding |
| `StarSignRepo` | `StarSigns`, `SSignInfoUI` | 4 | 101 | Character Creation, Star Signs |
| `SummonUpgradeRepo` | `SummonUPG` | 10 | 94 | Summoning |
| `HoleBuildingRepo` | `HolesBuildings`, `HolesInfo` | 1 | 94 | The Caverns/Kaipu |
| `QuestNameRepo` | `SceneNPCquestInfo`, `SceneNPCquestOrder`, `QuestsToRECLAIM` | 27 | 86 | Quests/dialogue |
| `DreamChallengeRepo` | `DreamChallenge` | 2 | 77 | Equinox |
| `TrapBoxRepo` | `TrapBoxInfo` | 10 | 76 | Cardboard Traps, Containment of the Zrgyios, Forbidden Traps, Meaty Traps and 6 more |
| `NinjaItemRepo` | `NjEQ` | 6 | 75 | Sneaking |
| `MealRepo` | `MealINFO` | 1 | 74 | Cooking |
| `ArtifactRepo` | `ArtifactInfo` | 1 | 74 | Sailing |
| `ArcadeRewardRepo` | `ArcadeRewardPossibilities` | 8 | 71 | Arcade |
| `RiftMonsterRepo` | `RiftStuff` | 1 | 66 | The Rift |
| `DetDropsRepo` | (built from other repositories) | 21 | 65 | Basic Bobber, Birthday Candle, Crash Box, Dog Bone and 17 more |
| `ExoticMarketRepo` | `MarketExoticInfo` | 1 | 60 | Farming |
| `FountainUpgradeRepo` | `HoleFountUPG` | 3 | 60 | The Caverns/Sentinel Passages |
| `TesseractUpgradeRepo` | `ArcaneUpg` | 1 | 59 | Arcane Cultist |
| `JadeUpgradeRepo` | `JadeUpg` | 2 | 54 | Farming, Sneaking |
| `TerritoryFightRepo` | `TerritoryInfo` | 2 | 52 | Breeding |
| `GrimoireUpgradeRepo` | `GrimoireUpg` | 1 | 52 | Death Bringer |
| `ConstellationRepo` | `StarQuests` | 1 | 50 | Star Signs |
| `ColosseumRepo` | `ColosseumInfo`, `ColosseumWaves` | 6 | 48 | Colosseum/Astro, Colosseum/Chillsnap, Colosseum/Dewdrop, Colosseum/Molten and 2 more |
| `PostOfficeUpgradesRepo` | `PostOffUpgradeInfo` | 4 | 48 | Post Office, Post Office/calculator |
| `TaskShopDescRepo` | `TaskShopDesc` | 7 | 48 | Tasks/Blunder Hills, Tasks/Frostbite Tundra, Tasks/Hyperion Nebula, Tasks/Shimmerfin Deep and 3 more |
| `DungeonItemRepo` | `DungItems` | 5 | 43 | RNG Items (Blue), RNG Items (Green), RNG Items (Grey), RNG Items (Orange) and 1 more |
| `OccurrenceRepo` | `Occurrences` | 1 | 43 | Research |
| `BubbaUpgradeRepo` | `BubbaUpg` | 2 | 40 | Bubba the Chonky Seal's Arctic Market of Meats |
| `LegendTalentRepo` | `LegendTalents` | 1 | 40 | Legend Talents |
| `DungeonEnemyRepo` | `DungMobs` | 6 | 39 | Dungeons/Crypt of Snakenhotep, Dungeons/Glacial Basement, Dungeons/Grandfrog's Gazebo |
| `NpcRepo` | `scripts.DialogueDefinitions`, `scripts.DialogueDefinitions2` | 4 | 36 | Architect Toucan, Kattlekruk, King Doot, Mobile Phone |
| `KeychainBonusRepo` | `DungKEYCHAINS` | 5 | 36 | Dungeons, Keychains |
| `TitanRepo` | `Titans` | 1 | 35 | Wind Walker |
| `MineheadUpgradeRepo` | `MineheadUPG` | 1 | 30 | Mr Minehead's Depth Charge |
| `DungeonTraitRepo` | `TraitDescriptions` | 1 | 28 | Dungeons |
| `NinjaUpgradeRepo` | `NinjaUpg` | 1 | 28 | Sneaking |
| `JewelRepo` | `JewelDesc` | 1 | 26 | Laboratory |
| `WeeklyShopRepo` | `WeeklySHOP` | 3 | 26 | Weekly Battles |
| `FlurboShopRepo` | `DungFlurboShop` | 3 | 25 | Dungeons |
| `WeeklyTaskRepo` | `WeeklyTASK` | 1 | 25 | Weekly Battles |
| `SigilRepo` | `SigilDesc` | 1 | 24 | Alchemy |
| `ItemRepo` | (built from other repositories) | 5 | 24 | Character Creation, Experience pearls, Forging, Storage and 1 more |
| `ChipRepo` | `ChipDesc` | 1 | 22 | Laboratory |
| `WeeklyActionRepo` | `WeeklyACTION` | 3 | 22 | Weekly Battles |
| `GuildTaskRepo` | `GuildGPtasks` | 2 | 20 | Guilds |
| `PoppyUpgradeRepo` | `Owlz` | 2 | 20 | Poppy the Kangaroo Mouse's Fish Pond |
| `LabBonusRepo` | `LabMainBonus`, `NinjaInfo` | 1 | 19 | Laboratory |
| `PrayerRepo` | `PrayerInfo` | 1 | 19 | Worship |
| `GuildBonusRepo` | `GuildBonuses` | 1 | 18 | Guild Bonuses |
| `EquipmentSetRepo` | `EquipmentSets` | 1 | 18 | Set Bonuses |
| `CosmoUpgradeRepo` | `CosmoUpgrades` | 3 | 18 | The Caverns/Cosmo |
| `AtomColliderRepo` | `AtomInfo` | 1 | 16 | Atom Collider |
| `ArenaBonusRepo` | `LabMainBonusDESC` | 1 | 16 | Breeding |
| `DungeonPassiveRepo` | `DungPassiveStats`, `DungPassiveStats2` | 2 | 16 | Dungeons |
| `IslandInfoRepo` | `IslandInfo`, `IslandInfobox` | 1 | 16 | Sailing |
| `DungeonEnhancementRepo` | `DungEnhanceINFO` | 1 | 14 | Dungeons |
| `DreamUpgradeRepo` | `DreamUpg` | 1 | 14 | Equinox |
| `PetUpgradeRepo` | `PetUpgradeINFO` | 1 | 13 | Breeding |
| `CardSetRepo` | `CardSets` | 13 | 13 | Cards |
| `FishPoolRepo` | `FishPools` | 1 | 13 | Fishing |
| `GodInfoRepo` | `GodsInfo` | 2 | 12 | Divinity |
| `GamingSuperbitsRepo` | `GamingUpg` | 3 | 12 | Gaming |
| `ResearchGridBonusRepo` | `ResGridSquares` | 2 | 12 | Research |
| `LampWishRepo` | `LampWishes` | 1 | 12 | The Caverns/Glowshroom Tunnels |
| `RiftBonusRepo` | `RiftStuff` | 1 | 12 | The Rift |
| `SaltLickRepo` | `SaltLicks` | 1 | 10 | Salt Lick |
| `HarpNotesRepo` | (built from other repositories) | 1 | 10 | The Caverns/Glowshroom Tunnels |
| `ZenithMarketRepo` | `ZenithMarket` | 1 | 10 | Zenith Market |
| `OrionUpgradeRepo` | `Owlz` | 1 | 9 | Orion the Great Horned Owl's Feather Enterprise |
| `BuildingRepo` | `TowerInfo` | 1 | 9 | Worship |
| `GameClassRepo` | `ClassFamilyBonuses`, `ClassAccountBonus`, `ClassPromotionChoices`, `ClassNames` | 2 | 8 | Classes |
| `DivinityStyleRepo` | `DivStyle` | 1 | 8 | Divinity |
| `MarketInfoRepo` | `MarketInfo` | 4 | 8 | Farming, Farming/Market |
| `CaptainBonusRepo` | `CaptainBonuses` | 2 | 8 | Sailing |
| `WorshipRepo` | `WorshipBASEinfos`, `WorshipMapType` | 1 | 8 | Worship |
| `SeedInfoRepo` | `SeedInfo` | 1 | 7 | Farming |
| `BigFishBonusRepo` | `Spelunky` | 1 | 7 | Secrets |
| `AchievementRepo` | `RegAchieves` | 1 | 6 | Vendors |
| `GamingPaletteRepo` | `GamingPalette` | 1 | 5 | Gaming |
| `CoralReefUpgradeRepo` | `CoralReef` | 1 | 4 | Coral Reef |
| `SkullShopRepo` | `SkullShopDesc` | 1 | 4 | Killroy's Slaughterhouse |
| `BellActionRepo` | (built from other repositories) | 1 | 4 | The Caverns/Shallow Caverns |
| `WeeklyBossRepo` | `WeeklyBOSS` | 1 | 1 | Weekly Battles |

Unlabelled positions are listed per table in the appendices, in the game's
terms (section and position). They are the entries for the developer question
list.


## Appendix A — Worlds 1–3 and account items

Conventions. "Bundle" is `N_1.22.js`; an `@n` is a byte offset in it. `x.`, `p.`, `q.`, `k.`, `m.`, `w.` are the bundle's block namespaces, quoted as written. A behaviour is named by its `ActorEvents_n` and, where useful, its method. "Computed in code" needs are candidates for a `_customblocks` fact read off the syntax tree (the pattern `CompanionOddsRepo` / `core.extract.companion_odds` already uses), then a repository over that fact.

Several needs share one list:
- `RANDOlist` (read by `RandoListRepo`): forge upgrades ([42]), cogs ([11], [12]), random events ([81]–[86]), minigames/Pen Pals ([59]).
- `scripts.MonsterDefinitions` (read by `MonsterRepo`): skilling resource nodes, kill caps.
- `x._customBlock_RunCodeOfType` (one dispatch function): anvil points (`"Costs2TypeAnvilPA"`), pet food (`"COMP_foodCost"`, `"COMP_foodtypeOdds"`), cog names.
- Behaviour `ActorEvents_38`, method `_event_InvItem5custom`: guild giftboxes, card pack odds.
- Behaviour `ActorEvents_481` (class `ma`): cogs (`_customEvent_WorkbenchStuff2`), automation arm (`_event_AutomationArm`), MSA wave count (`_GenINFO[114]`).

---

#### skilling resource nodes
- **Wiki tables:** `Catching #0 "Bugs"` — 14 rows, `Skilling/row` (node, drop, required efficiency, EXP, map). `Choppin #0 "Trees"` — 6 rows, (world, leaf). `Choppin #1 "Trees"` — 17 rows, `Skilling/row`. `Mining #0 "Ores"` — 12 rows, `Skilling/row`. `Spelunking #0 "Cave Nodes"` — 6 rows, `Skilling/row`.
- **Source:** `scripts.MonsterDefinitions` (`scripts.MonsterDefinitions.json`, 365 monsters), rows with `AFKtype` in `CATCHING` (15), `CHOPPIN` (18), `MINING` (13), `SPELUNKING` (6). Drop column: `MonsterDrops` (read by `EnemyTableRepo`); the leaves of `Choppin #0` are `DropTables` entries (e.g. `DropTable5` holds `["Leaf1",".5","5","N/A"]`, read by `DropTableRepo`). Map column: `MapAFKtarget` (read by `MapRepo`). Status: *already read by `MonsterRepo`* (every field modelled; the table is a filter on `afk_type`). The "required efficiency" column is *computed in code*: the skill readout pushes `Defence/.1` beside `Defence/4` (`@3782135` Mining, `@3785251` Choppin, `@3790220` Catching), and `x._customBlock_RunCodeOfTypeXforThingY("ChanceToHarvest", skill)` divides the skill efficiency by `Defence`.
- **Evidence:** wiki `{{Skilling/row|Copper Vein|Copper Ore|250|2|Tunnels Entrance}}` ↔ `Copper: {"Name":"Copper","AFKtype":"MINING","Defence":25,"ExpGiven":2,...}` (25 / .1 = 250).
- **Rows:** Catching 15 game / 14 wiki — `Bug14` (Fractalfly) on the game side only. Choppin 18 / 17 — `MotherlodeTREE` (Evertree) game only. Mining 13 / 12 — `Motherlode` game only; the wiki swaps the Marble and Prehistrium rows relative to the game's order. Spelunking 6 / 6. The EXP column matches `ExpGiven` on every row except Equinox Willow (wiki 6000, game 8500). Matched by name, the efficiency column equals `Defence/.1` on 33 of 49 wiki rows; it differs on Fly (400 vs 100), Mosquisnow, Flycicle, Worker Bee, Fairy, Scarab, Litterbug (2e9 vs 2e10), Oak, Birch, Jungle, Forest, Saharan Foal, Equinox Willow (15e6 vs 42e6), Ancient Seaweed (2e9 vs 2e10), Prehistrium (12e8 vs 1.2e10), One Way Opening (5e7 vs 2e7).
- **Proposed repository:** none new; a view `SkillingNodeRepo` over `MonsterRepo` filtered on `afk_type`, category `Enemies`, key `internal_name`. If a separate model is wanted: `SkillingNode`.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| `Name` | `name` | DisplayText | node name | `Oak_Tree` |
| `AFKtype` | `afk_type` | str | table selection | `CHOPPIN` |
| `Defence` | `defence` | Numeric | required efficiency (= `defence / .1`) | `10` |
| `ExpGiven` | `exp_given` | Numeric | EXP | `2` |
| `ExpType` | `exp_type` | Count | (skill index) | `3` |

- **Unlabelled:** none new (all MonsterDefinitions fields are already modelled).
- **Display order:** the wiki follows the game's definition order except Mining's last two rows.

#### anvil points
- **Wiki tables:** `Smithing #4 "Anvil Points"` — 26 rows, columns Points, Monster Drop, Quantity. `Smithing #5 "Anvil Points"` — 26 rows, `Usedin/datarow` (skill, item, amount, type, source).
- **Source:** *computed in code*. Item: `x._customBlock_RunCodeOfType("Costs2TypeAnvilPA")` (`@4035839`), a threshold chain on `AnvilPAstats[2]` (points bought): `5>P?"Grasslands1":15>P?"Grasslands2":25>P?"Grasslands3":40>P?"Jungle1":…:600>P?"GalaxyC1":"GalaxyC4"` — 25 thresholds and a final else, 26 items. Quantity per point: `q._customBlock_AnvilProduceStats("Costs2")` = `Math.round((Math.pow(P+1,1.5)+P)*Math.max(.1,1-AlchBubbles.AnvilProdCost/100))`. The wiki's Quantity is the sum of that expression over the range with the bubble at 0.
- **Evidence:** wiki `|1-5||{{ItemDisplay|Spore Cap}}||38` ↔ `5>P?"Grasslands1"` (`Grasslands1` = `Spore_Cap`); Σ P=0..4 of round((P+1)^1.5+P) = 1+4+7+11+15 = 38.
- **Rows:** 26 game items / 26 wiki rows. The last wiki range ends at 700; the game's chain has no upper bound (the 700 cap is not in this function).
- **Proposed repository:** `AnvilPointCostRepo`, model `AnvilPointCost`, category `Worlds/1`, key `from_points`. Source: a `_customblocks` fact `anvil_point_costs` read from the `"Costs2TypeAnvilPA"` branch.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| threshold (previous + 1) | `from_points` | Count | Points (start) | `1` |
| threshold | `to_points` | Count | Points (end) | `5` |
| item | `item` | str | Monster Drop | `Grasslands1` |
| (derived) | `quantity` | Count | Quantity | `38` |

- **Unlabelled:** none.
- **Display order:** the chain's order.

#### forge upgrades
- **Wiki tables:** `Forging #0 ""` — 6 rows, columns Upgrade, Bonus, Max Bonus.
- **Source:** max levels `CustomLists.RANDOlist[42]` (`RANDOlist.json`, 115 entries; [42] has 6) — *already read by `RandoListRepo`* as `max_lv_forge_upgrades`. Names and texts: *computed in code* — `this._FurnaceUpgradeText.push("NEW_FORGE_SLOT|OPENS_ANOTHER_SLOT|TO_SMELT_ORES_IN")` … six pushes (`@7001509`). Effects: `x._customBlock_ForgeStats(i)` (`@4090119`): 0 → `FurnaceLevels[0]`; 1 → `…*(20+ArbitraryCode5Inputs("add",10,10,FurnaceLevels[1]))*…` capped 2e9; 2 → `5*FurnaceLevels[2]+30*CardLv("Godshard")+100`; 3 → `FurnaceLevels[3]`; 4 → `FurnaceLevels[4]`; 5 → `2*FurnaceLevels[5]`. Cost: `x._customBlock_ForgeUpdateCosts(i)` (`@4093076`).
- **Evidence:** wiki `New Forge Slot || Opens +1 slot … || 16 Available Slots (Lv. 16)` ↔ `RANDOlist[42][0] = "16"` and `"NEW_FORGE_SLOT|OPENS_ANOTHER_SLOT|TO_SMELT_ORES_IN"`.
- **Rows:** 6 / 6. `RANDOlist[42]` = `["16","50","90","85","75","60"]`, equal to the wiki's six max levels. Wiki "Puff Puff Go" says +1% per level with max 60% at Lv. 60; the game's `ForgeStats(5)` is `2*level`.
- **Proposed repository:** `ForgeUpgradeRepo`, model `ForgeUpgrade`, category `Worlds/1`, key `name`. Sources: `RANDOlist[42]` through `RandoListRepo`, plus a `_customblocks` fact `forge_upgrade_text` for the six `_FurnaceUpgradeText` strings.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| text part 0 | `name` | DisplayText | Upgrade | `NEW_FORGE_SLOT` |
| text parts 1–2 | `description` | DisplayText | Bonus | `OPENS_ANOTHER_SLOT|TO_SMELT_ORES_IN` |
| `RANDOlist[42][i]` | `max_level` | Count | Max Bonus (level) | `16` |

- **Unlabelled:** none.
- **Display order:** index `i` 0–5 (the upgrade tab shows three per page, `i+3*_MenuType2TabPage`).

#### cogs
- **Wiki tables:** `Construction #2 "Basic Cogs"` — 11 rows (type × tier images). `Construction #3 "Jewel Cogs"` — 6 rows, Type, Chance To Upgrade, Chance To Get, Boost Bonus. `Construction #4 "Boost Cogs"` — 9 rows, Type, per-tier chance, Boost Area. `Construction #5 "Boost Cogs"` — 5 rows, Type, Chance, Strength. `Construction #6 "Zen Cogs"` — 3 rows.
- **Source:** *computed in code*. Roll: `_customEvent_WorkbenchStuff2` in `ActorEvents_481` (`@8902425`) — stat rolls, the boost roll (`.1>c.randomFloat()` then `.5` adjacent/diagonal for tier 0), and the id `"Cog"+tier+"A"/"B"+suffix`. Names: `x._customBlock_RunCodeOfType` (`@4038641`–`@4042118`): tier prefix `Nooby_/Decent_/Superb_/Ulti_`, jewel prefix `"Topaz_ Ruby_ Amethyst_ Garnet_ Emerald_ Bluegem_".split(" ")[CogCry n]`, `Yin_`, `Yang_`, `Tiny_`; body by id characters 4–5: `A0 Cog`, `A1 Average_Cog`, `A2 Spur_Cog`, `A3 Stacked_Cog`, `A4 Deckered_Cog`, `B0 Double_Cog` … `B4 Penta_Cog`, boost bodies `ad Adjay`, `di Diggle`, `le Leff`, `ri Rite`, `up Uppy`, `do Downer`, `cn Sniper`, `co Collumm`, `ro Rowow`, else `Omni`. Boost Area: `CustomLists.CogMatrices` (`CogMatrices.json`, 11 entries), *new repository* — each entry a list of `[dx, dy]` offsets added to the board cell (`@8653437`). Tier level gates: `RANDOlist[11]` `["0","14","39","69"]` (*already read by `RandoListRepo`*, `cog_lv_req`).
- **Evidence:** wiki Basic Cogs header `Nooby (Lvl 1+) / Decent (Lvl 15+) / Superb (Lvl 40+) / Ultimate (Lvl 70+)` ↔ `RANDOlist[11] = ["0","14","39","69"]`; wiki `Adjay (Adjacent)` ↔ `CogMatrices[0] = [[0,1],[0,-1],[1,0],[-1,0]]`.
- **Rows:** Basic 11 wiki types / 11 bodies (`A0`–`A4`, `B0`–`B4`, plus the broken `…A00` id). Jewel 6 / 6 prefixes. Boost 9 wiki / 10 bodies in code — `Sniper_Cog` (`cn`) is in code only. `CogMatrices` 11 entries; entries 6 and 7 are `[[0,0]]`.
- **Proposed repository:** `CogBoostAreaRepo`, model `CogBoostArea`, category `Worlds/3`, key `index` (for `CogMatrices`). Cog names and odds: a `_customblocks` fact `cog_rolls`.
- **Columns (`CogMatrices`):**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| entry | `offsets` | list of [Count, Count] | Boost Area | `[[0,1],[0,-1],[1,0],[-1,0]]` |

- **Unlabelled:** which `CogMatrices` index belongs to which boost body is not established (the drawing code takes the index from `_dummynumber3`). `CogMatrices[6]` and `[7]` `[[0,0]]`; `[9]` equals `[0]`.
- **Display order:** not established.

#### flags
- **Wiki tables:** `Construction #7 "Flags"` — 8 rows × 12, Main Board Flag Requirements. `Construction #8 "Flags"` — 12 rows × 2, Tiny Cogs.
- **Source:** `CustomLists.FlagReqs` (`FlagReqs.json`, 96 entries) — *new repository*; the displayed value is *computed in code*: `p._customBlock_WorkbenchStuff("FlagReq", t)` (`@7714726`) = `96>t ? 25*FlagReqs[t] : 5e6*(1+Math.min(9,9*Math.round(t-96))+Math.max(0,10*Math.round(t-97)))*Math.pow(4,Math.round(t-96))`. The Tiny Cogs table is the `t≥96` branch (no list).
- **Evidence:** wiki first cell `250M` ↔ `FlagReqs[0] = 10000000` (×25 = 250,000,000). Tiny Cogs `5000000` ↔ `t=96`: `5e6*1*4^0`.
- **Rows:** 96 game / 96 wiki cells (8×12); the 16 `X` cells are `FlagReqs` = 1. Tiny Cogs: 24 cells for `t` = 96–119, all from the formula.
- **Proposed repository:** `FlagRequirementRepo`, model `FlagRequirement`, category `Worlds/3`, key `slot`.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| index | `slot` | Count | cell (row = `slot // 12`, column = `slot % 12`) | `0` |
| value | `requirement` | Numeric | cell value ÷ 25 | `10000000` |

- **Unlabelled:** none.
- **Display order:** row-major, 12 per row (`12*Math.floor(t/12)` in the board code).

#### worship enemy traits
- **Wiki tables:** `Worship #3 "Enemy Rank"` — 17 rows, Ranks, Skulls, Health Scaling. `Worship #4 "Enemy Size"` — 4 rows, Size, Speed, Health, Notes. `Worship #5 "Enemy Color"` — 6 rows, Colors, Special Properties.
- **Source:** *computed in code*. Health: `p._customBlock_2inputs("WorshipMobHpMulti", size, rank)` (`@7677294`) = `Math.pow(3,size-2)*Math.pow(3+.3*rank,rank)`; the game applies `Math.ceil(WorshipBASEinfos[trial][0]*multi)`. Size names: `["Null","Zoomo","Normo","Largo","Gigao"]` pushed in `ActorEvents_340` (`@7654282`). Wave rows: `CustomLists.WorshipInfo` (`WorshipInfo.json`, 8 entries × 30 waves), *new repository* — each wave `[count, rank, size, colour]` (`@7516886`: `[0]` count, `[1]` rank, `[2]` indexes the size-name list, `[3]` picks the font colour 0–4). Rank names and colour properties: *not in the game's data* (the wiki's own).
- **Evidence:** wiki `Iron || x13` ↔ rank 2, size 2: `3^0 * 3.6^2 = 12.96` → ceil 13. Wiki `Gold || x60` ↔ `3.9^3 = 59.32` → 60.
- **Rows:** Rank: expression, unbounded; wiki 17 rows (0–16). Size: 4 names + `Null` / 4 wiki. Colour: `[3]` takes 0–4 in `WorshipInfo`; wiki 6 colours.
- **Proposed repository:** `WorshipWaveRepo`, model `WorshipWave`, category `Worlds/3`, key (`trial`, `wave`). The HP multiplier and size names: `_customblocks` fact `worship_mob_scaling`.
- **Columns (`WorshipInfo[trial][wave]`):**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| 0 | `count` | Count | — | `2` |
| 1 | `rank` | Count | Ranks (row) | `0` |
| 2 | `size` | Count | Size (row) | `2` |
| 3 | `colour` | Count | Colors (row) | `0` |

- **Unlabelled:** the mapping of `WorshipInfo` `[3]` values 0–4 to the wiki's colour names (the code maps them only to fonts 316, 315, 475, 137, 223).
- **Display order:** `WorshipInfo[TrialType(map)][waveAdjustment(wave)]`.

#### MSA bonuses
- **Wiki tables:** `Automation Arm #1 "Miniature Soul Apparatus (MSA)"` — 9 rows, Bonus.
- **Source:** *computed in code*: `m._customBlock_GamingStatType("MSA_Bonus", t, 0)` (`@10625043`), with `W = ActorEvents_481._GenINFO[114]` (total waves). Unlock gates and texts: `CustomLists.GamingUpg` (*already read by `GamingSuperbitsRepo`*) rows 7, 13, 3, 20, 11, 16, 27, 44, 46 and `CustomLists.JadeUpg` (*already read by `JadeUpgradeRepo`*) rows 12, 13, 14.
- **Evidence:** wiki `+10% bonus Meal Cooking speed per 10 total Waves` ↔ `GamingUpg[13] = ["MSA_now_gives_+10%_bonus_Meal_Cooking_speed_per_10_total_Waves","2","20","MSA|Mealing"]`; code `1==t&&…("SuperBitType",13,0)) return 13*Math.floor(W/10)`.
- **Rows:** game 12 branches (t 0–11; t 11 has no return value) / wiki 9. Game only: t 9 (Spelunking POW, `2.5*max(0,floor((W-300)/10))`, GamingUpg 27) and t 10 (Research EXP, `.3*…`, GamingUpg 44). Multipliers in code: t0 DMG 1, t1 Meal 13, t2 Sailing 1, t3 Bits 50, t4 Class EXP 1.12, t5 Skill EXP 1, t6 Farming 1.75, t7 Jade 2, t8 Essence 1.5. The descriptions state 10, 1, 1, 1 for t1, t4, t6–t8.
- **Proposed repository:** `MsaBonusRepo`, model `MsaBonus`, category `Worlds/3`, key `index`. Source: `_customblocks` fact `msa_bonus` (the branch's gate and multiplier per `t`), joined to `GamingUpg`/`JadeUpg` for text.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| `t` | `index` | Count | — | `1` |
| gate | `unlocked_by` | str | Bonus (note) | `SuperBitType 13` |
| multiplier | `per_ten_waves` | Numeric | Bonus | `13` |
| offset | `waves_over` | Count | Bonus | `0` (`300` for t 9, 10) |

- **Unlabelled:** none.
- **Display order:** `t`.

#### automation arm
- **Wiki tables:** `Automation Arm #0 ""` — 5 rows, Name, Description.
- **Source:** *not in the game's data* as text. `_event_AutomationArm` (`ActorEvents_481`, `@8799346`) draws the panel from images and reads `TowerInfo[7]` (saved building level) and `SuperBitType`; its string literals are only attribute names. Searched: `conveyor`, `reservation_system`, `neural_network`, `refills`, `remote_access`, `Library_Book_checkouts` (case-insensitive); no system names or descriptions.
- **Evidence:** none in data.
- **Rows:** wiki 5; the building's max level 5 is in `TowerInfo` (*already read by `BuildingRepo`*).
- **Proposed repository:** none (wiki's own).
- **Columns:** —
- **Unlabelled:** —
- **Display order:** —

#### character slot unlocks
- **Wiki tables:** `Character Creation #2` and `#3 "Character Slot Unlocks"` — 3 rows × 6 each (slot, total family level, average character level).
- **Source:** `CustomLists.NewCharLvReq` (`NewCharLvReq.json`, 38 entries) — *new repository*. Read as `NewCharLvReq[slot + 6*page + CurrenciesOwned.CharSlotsMTX]` against the summed `Lv0[0]` (`@18051048`). Average character level: the wiki's own division.
- **Evidence:** wiki `Total Family Level |0||8||30||70||150||300` ↔ `NewCharLvReq[0..5] = 0, 8, 30, 70, 150, 300`.
- **Rows:** wiki 12 slots; game entries 0–10 match slots 1–11 (`5000` at 10), entries 11–22 are `99999` (sentinel), entries 23–37 are `6000 … 1000000`. The wiki's slot 12 "N/A" corresponds to `99999`.
- **Proposed repository:** `CharacterSlotRepo`, model `CharacterSlot`, category `Misc`, key `index`.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| index | `index` | Count | Character (index + 1) | `1` |
| value | `family_level_required` | Count | Total Family Level | `8` |

- **Unlabelled:** `NewCharLvReq[23..37]` — `6000`, `7000`, `8000`; reached only when `CharSlotsMTX` shifts the index, meaning not established. `99999` is a sentinel, not a value.
- **Display order:** index; the creation screen pages by 6 (`6*_PlayerCreationInfo[15]`).

#### upgrade stones
- **Wiki tables:** `Alchemy #13 "Weak UPG Stone Chance Table"` — 5 rows, (image), item, chance.
- **Source:** *computed in code*: `_customEvent_AlchShopPurchase` in `ActorEvents_232` (`@5988116`), branch `"1"==this._TRIGGERtext`: `.04>r?"StoneA1b":.22>r?"StoneW1":.36>r?"StoneHelm1":.74>r?"StoneA1":"StoneT1"`.
- **Evidence:** wiki `Armor Upgrade Stone G | 4%` ↔ `.04>this._DummyNumber3?"StoneA1b"` (`StoneA1b` = `Armor_Upgrade|Stone_G`).
- **Rows:** 5 / 5 (4%, 18%, 14%, 38%, 26%).
- **Proposed repository:** `AlchemyShopRollRepo`, model `ShopRoll`, category `Worlds/2`, key (`shop_item`, `item`). Source: `_customblocks` fact `alchemy_shop_rolls` (this branch and the obol branches before it, which feed the wiki's "Purchased Obols Chance Tables").
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| threshold difference | `chance` | Numeric | chance | `.04` |
| item | `item` | str | item | `StoneA1b` |

- **Unlabelled:** none.
- **Display order:** the chain's order.

#### cauldron brewing
- **Wiki tables:** `Alchemy #0 "Brewing"` — 4 rows × 10, charge requirement per bubble.
- **Source:** *computed in code*: `q._customBlock_CauldronStats("MaxCauldronQTY", cauldron)` (`@5072112`): bubbles unlocked `n` → `0:.01, 1:.15, 2:.75, 3:5, 4:20, else 1+Math.pow(3*(n-3),2.2)*Math.pow(1.3,n-3)`.
- **Evidence:** wiki `0.01||0.15||0.75||5||15.58` ↔ `.01, .15, .75, 5, 20`.
- **Rows:** expression, unbounded; wiki 40 values (n 0–39). The wiki's fifth value 15.58 is the general formula at n=4; the game returns the literal `20` at n=4. All later values match the general formula.
- **Proposed repository:** `CauldronChargeRepo` over a `_customblocks` fact `cauldron_charge`, model `CauldronCharge`, category `Worlds/2`, key `bubbles_unlocked`; or a formula entry in the wiki's own module with the literals exported.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| n | `bubbles_unlocked` | Count | position | `4` |
| value | `charge_required` | Numeric | cell | `20` |

- **Unlabelled:** none.
- **Display order:** n.

#### Alchemy level-up gifts
- **Wiki tables:** `Alchemy #15 "Level up Gift Rewards"` — 16 rows, (category, item, chance, note).
- **Source:** *computed in code*: `_event_LevelUps` in `ActorEvents_29` (`@6916115`), gated by `AlchBubbles.LevelUpACTIVE`: `30<Lv0[0]&&3e-4>r?"EquipmentHats21": 20>Lv0[i]&&.35>r||.32>r?"PremiumGem": .36>r?"ExpBalloon1": .4037>r? (100>OptionsList[32]? Timecandy1–5 by .39/.4/.403/.4035 : "PremiumGem") : .411>r&&4==i?"Line6": .6>r?"EquipmentStatues"+randomInt(1,8): .605>r&&0==StampLevel[0][22]?"StampA23": .615>r&&100>OptionsList[32]?"StoneZ1": .75>r?"FoodPotYe"+min(ceil(Lv0[0]/33),3): .753>r&&0==StampLevel[2][8]?"StampC9":"Quest25"`.
- **Evidence:** wiki `Stamp || Sukka Foo || 0.5% || Only source for this stamp` ↔ `.605>this._DummyNumber4&&0==…StampLevel[0][22]?this._DummyText="StampA23"` (.605 − .6).
- **Rows:** 16 outcomes in code (Timecandy1–5 counted separately, statues as one) / 16 wiki rows, plus the wiki's Pre Crime Box row which sits after the chain (`0==QuestComplete.Goldric4`).
- **Proposed repository:** `AlchemyLevelUpGiftRepo`, model `AlchemyLevelUpGift`, category `Worlds/2`, key `item`. Source: `_customblocks` fact `level_up_gifts`.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| threshold difference | `chance` | Numeric | chance | `.005` |
| item | `item` | str | item | `StampA23` |
| guard | `condition` | str | note | `StampLevel[0][22]==0` |

- **Unlabelled:** `OptionsList[32]` (a per-day counter compared with 100), `Lv0[i]` where `i` is the levelled skill index (`4==i` for Line6).
- **Display order:** the chain's order.

#### vial levels
- **Wiki tables:** `Alchemy/Vials #1 "Vial Upgrades"` — 13 rows, Vial Level, Vial Color, Required Material, Required Liquid, Total Materials, Total Liquid.
- **Source:** `CustomLists.AlchemyVialQTYreq` (`AlchemyVialQTYreq.json`, 14 entries) — *already read by `VialRepo`* (`VialRepo.thresholds`; no model field). Liquid: *computed in code*, `q._customBlock_CauldronStats("VialCosts", vial, 1)` (`@5068520`) = `3*(level-1+1)`. Colour: *not in the game's data* (vial images).
- **Evidence:** wiki `Level 3 | Yellow | 1,000 | 6` ↔ `AlchemyVialQTYreq[2] = 1000`; liquid `3*2 = 6`.
- **Rows:** 14 game (index 0 = `0`) / 13 wiki (levels 1–13). Wiki 13 rows cover indices 0–12; `AlchemyVialQTYreq[13] = 50000000000` has no wiki row.
- **Proposed repository:** extend `VialRepo` with a `VialLevel` model (category `Worlds/2`, key `level`) built from `thresholds` and the `VialCosts` expression.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| index | `level` | Count | Vial Level (index + 1) | `2` |
| value | `material_required` | Count | Required Material | `1000` |
| (derived `3*index`) | `liquid_required` | Count | Required Liquid | `6` |

- **Unlabelled:** none.
- **Display order:** index.

#### obol rules
- **Wiki tables:** `Obols #0 "Equipping Obols"` — Personal Obol Level Reqs (5 nested rows, 21 cells). `Obols #6` — Family Obol Level Reqs (24 cells). `Obols #12 "Obol Rerolling"` — 7 rows, Type × Circle/Square/Hexagon/Sparkle. `Obols #13 "Obol Combining"` — 4 rows × 5 tiers. `Obols #14 "Obol Fragmenting"` — 5 rows, Tier, Base Fragments, Fragments w/ Achievement.
- **Source:**
  - Level reqs: `CustomLists.ObolXYcoords[0]` (personal, 21) and `[1]` (family, 24) (`ObolXYcoords.json`, 4 entries) — *new repository*. `[3]` is compared with `Lv0[0]` and `[2]` builds `"ObolLocked"+(shape+1)` (`@7036169`); `[0]`,`[1]` are draw offsets (`@6653856`).
  - Combining: *computed in code* in `_event_ObolUpgrades` / `_event_ShopObol` (`ActorEvents_29`, `@6685307`, `@6736449`): success `1==randomInt(1,Math.round(4+ID))` (display `Math.round(1/Math.round(4+ID)*100)`); loss `1==randomInt(1+Math.floor(ID/2),Math.round(10+10*ID))`; fragment cost Σ `x._customBlock_RunCodeOfTypeXforThingY("ObolRerollCostFrag", obol)` = `Math.ceil(.8*sellPrice)` over both obols; coin cost Σ `"ObolRerollCostMoney"` = `Math.round(2*Math.pow(50*Math.pow(sellPrice,1.5),1.5))`. `ID` and `sellPrice` are the obol's item definition fields (`scripts.ItemDefinitions*`).
  - Fragmenting: *computed in code* in `_event_OBOLInventoryItem` (`ActorEvents_38`, `@8251834`): `Math.floor(sellPrice*(1+p._customBlock_AchieveStatus(99)/100))`.
  - Rerolling: *not found* — searched `ObolRerollCost*` call sites (`@6685307`–`@6692573`), `_event_ObolUpgrades`; the per-stat roll weights were not located.
- **Evidence:** wiki `'''32'''<br>Square` ↔ `ObolXYcoords[0][0] = [264,134,1,32]` (`ObolShapes[1] = "Square"`). Wiki `Success||25%||20%||17%||14%||13%` ↔ `Math.round(100/Math.round(4+ID))` for ID 0–4. Wiki `Gold||8||9` ↔ `ObolGold0.sellPrice = 8`, `floor(8*1.2) = 9`.
- **Rows:** personal 21/21, family 24/24. The wiki shows `1` for personal slot index 1 where the game holds `0`. The wiki's cell order within a row is by screen x, not list index.
- **Proposed repository:** `ObolSlotRepo`, model `ObolSlot`, category `Misc`, key (`tab`, `index`). Combining/fragmenting: `_customblocks` fact `obol_rules`.
- **Columns (`ObolXYcoords[tab][i]`):**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| 0 | `x` | Count | — (layout) | `264` |
| 1 | `y` | Count | — (layout) | `134` |
| 2 | `shape` | Count | shape name via `ObolShapes` | `1` |
| 3 | `level_required` | Count | level req | `32` |

- **Unlabelled:** `ObolXYcoords[2]` (3 rows, shape `-1`, level 0) and `[3]` (`[960,540,4,0]`); not used by the level check.
- **Display order:** list index; the wiki regroups by screen row (`y`) and orders by `x`.

#### pet food
- **Wiki tables:** `Pets #0 "Food Tiers"` (Legacy) — 5 rows, Tier, Image, Name, Tier Odds, Buy Price, Total Companions Bought to Unlock. `Pets #1`, `#2 "Food Tiers"` (Fallen Spirits, Shallow Waters) — 4 rows, Tier, Image, Name, Tier Odds, Buy Price, Companion Rarity, Treats Bought to Guarantee.
- **Source:** *computed in code*. Price: `x._customBlock_RunCodeOfType("COMP_foodCost")` (`@4032353`): Legacy (`OptionsListAccount[351]==1`) by tier `_GenINFO[160]` 0–4 → `100,120,150,180,250`; other banner by `_GenINFO[194]` 0–3 → `70,130,200,250`. Legacy multipliers: `"COMP_foodtypeOdds"` → `1,1.25,1.6,2,3` — *already read by `CompanionLegacyOddsRepo`* (`multipliers`). Tier gates: `_customEvent_CompStuff` in `ActorEvents_577` (`@10489965`): Legacy tier from `u.getTotalBoxesOpened()` `>37:4, >22:3, >12:2, >4:1, else 0`; other banner guarantee counts `_GenINFO[159]` = `10, 20, 30` from `u.getCompanionGuarantee(202..204)`. Names: *not in the game's data* (images `CompFood0–4.png`). "Tier Odds" x1/x3/x7/x15 of the other banners: *not found* — `COMP_foodtypeOdds` returns per-band percentages (`"0.2,0.4,0.4,1.33,…"`) for those tiers, and the wiki's multipliers do not appear.
- **Evidence:** wiki `|4||…||Ice Cream Sandwich||x2.0||180 Pet Crystals||23` ↔ `3==G[160]?"180"`, `"COMP_foodtypeOdds"` `3==G[160]?"2"`, `22<this._DN1 … this._GenINFO[160]=3`.
- **Rows:** Legacy 5/5; other banner 4/4.
- **Proposed repository:** `CompanionFoodRepo`, model `CompanionFood`, category `Misc`, key (`banner`, `tier`). Source: extend the `_customblocks` fact `companion_legacy_odds` (or a new fact `companion_food`) with `COMP_foodCost` and the tier gates.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| tier | `tier` | Count | Tier (tier + 1) | `3` |
| cost | `cost` | Count | Buy Price | `180` |
| multiplier | `multiplier` | Numeric | Tier Odds (Legacy) | `2` |
| gate | `unlock_at` | Count | Total Companions Bought / Treats Bought | `23` |

- **Unlabelled:** `COMP_foodtypeOdds` for the non-Legacy banner: 12 values per tier (`"0.2,0.4,0.4,1.33,1.33,1.33,5,5,5,26.66,26.66,26.66"` at tier 0).
- **Display order:** tier.

#### kill caps
- **Wiki tables:** `Game Mechanics #0 "Kill Caps"` and `Game Mechanics AFK #0 "Kill Caps"` — 23 rows each, `Killcap/row` (monster, kills per hour).
- **Source:** *computed in code*: `k._customBlock_HourlyKillRate("Fighting")` (`@4394180`) → `k._customBlock_CalcAwayKills(map,"Killing")` with inputs `N = MonstersOnScreen[CurrentMap]` (game attribute), `d = CustomLists.MapDetails[CurrentMap][1][1]` (*already read by `MapPortalsRepo`*), `R = MonsterDefinitions[type].RespawnTime` (*already read by `MonsterRepo`*), plus player stats (`K`, `m`, `r`, `A`, `D`, `H`). The wiki values are a third-party calculation under stated player assumptions.
- **Evidence:** wiki `{{Killcap/row|Green Mushroom|1862}}`; no list holds 1862.
- **Rows:** wiki 23 (World 1–2 monsters).
- **Proposed repository:** none; a formula fact `hourly_kill_rate` would be required, and the result depends on player state.
- **Columns:** —
- **Unlabelled:** `MapDetails[map][1][1]` (read here as `d`), `MonstersOnScreen` (game attribute, not a CustomList).
- **Display order:** —

#### random events
- **Wiki tables:** `Random Events #0 "Possible Events"` — 5 rows, Event, Unique Rewards, Task. `Random Events #1 "Additional Rewards"` — 13 rows, Item, Chance, Notes.
- **Source:** events `CustomLists.RANDOlist[81]` (bosses) and `[82]`–`[86]` (unique items per event) — *already read by `RandoListRepo`* (`signature_item_bosses`, `signature_items_*`). Odds: `CustomMaps.RandoMap` (`RandoMap.json`, 7 entries, module `scripts.CustomMapsREAL`) — *new repository*; `m._customBlock_RandomEvent("BossKilledNice")` (`@10663270`) drops `RANDOlist[82+event][l]` when `1==randomInt(1,RandoMap[item])`. Additional rewards: *computed in code* in the same branch (`.12` Pearl4/Pearl5, `.3` ExpBalloon1–2, `.4` GemP16 ×1–3, `.4` Gfoodcoupon ×1–3, `.2` statues ×5–20, repeated `.4`/`.2`, map/50==1 `.5` DesertA1b, map/50==2 `.5` SnowA2a/SnowB2a/SnowC4a). Task text: *not in the game's data*.
- **Evidence:** wiki `{{ItemDisplay|Meteorhead}} (1.25%)` ↔ `RANDOlist[82] = ["EquipmentHats78","EquipmentRingsChat10"]`, `RandoMap.EquipmentHats78 = 80` (1/80).
- **Rows:** 5 events / 5; 7 items / 7. Additional rewards 11 code rolls / 13 wiki rows (the wiki splits pairs). Wiki "Ice Age 3 21.8% / Black Lense 45.2%": code `.33>r?"SnowA2a":.33>r?"SnowB2a":"SnowC4a"` with two independent draws, i.e. 33% / 22.11% / 44.89%.
- **Proposed repository:** `RandomEventRewardRepo`, model `RandomEventReward`, category `Misc`, key `item`; sources `RandoMap` + `RANDOlist[81..86]`. Additional rewards: `_customblocks` fact `random_event_loot`.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| key | `item` | str | Unique Rewards (item) | `EquipmentHats78` |
| value | `one_in` | Count | Unique Rewards (chance = 1/value) | `80` |
| `RANDOlist[81][e]` | `boss` | str | Event | `Meteor` |

- **Unlabelled:** none.
- **Display order:** `RANDOlist[81]` order (event index `_GenINFO[72]` 0–4).

#### minigames
- **Wiki tables:** `Minigames #0 "Bonuses"` (Swishy Hoops) — 4 rows, Bonus, Per Level, text. `Minigames #1 "Bonuses"` (Throwy Darts) — 4 rows. `Minigames #2 "Gameplay"` — 4 rows, Color, Point Value. `Minigames #3 "Gameplay"` — 3 rows, Effect, Throw Number. `Trapping #0 "Pen Pals Minigame"` — 9 rows, Score, Bonus Awarded.
- **Source:**
  - Hoops and Darts bonus texts: *computed in code*, literal arrays in `_event_9` of `ActorEvents_713` (`@12711372` Hoops: `"+{%_Damage_to_Monsters","+{%_Coins_dropped_by_monsters","+{%_Class_EXP_when_killing_monsters","+{%_Efficiency_for_all_Skills,_like_Mining_and_Choppin!"`; `@12714707` Darts: `"+{%_Extra_Damage_against_Monsters!","+{_Talent_PTS_for_the_first_page!","All_Vault_upgrades_are_}x_Cheaper!","+{%_Movement_Speed,_so_you_can_run_faster!"`). Per level: the `{` is replaced by `OptionsListAccount[419+i]` (Hoops) / `[435+i]` (Darts), i.e. 1 per level; Darts `}` is `1+level/100`. Costs: `m._customBlock_Thingies("HoopsUpgCost"/"DartsUpgCost", i)`.
  - Darts gameplay: *computed in code* in `_event_Darts` (`ActorEvents_510`, `@9529361`): score `+= zone+1`; at throw 10 the minimum zone becomes 1, at throw 26 it becomes 2; wind changes when `throws % 6 == 0`. Colour names: *not in the game's data*.
  - Pen Pals: `CustomLists.RANDOlist[59]` — *already read by `RandoListRepo`* (`qty_of_trapping_minigame_bonus`); `p._customBlock_TrappingStuffs("TrapMGbonus", t)` (`@7693800`) returns `RANDOlist[59][t]` when `OptionsListAccount[99] >= 25*(t+1)`. Bonus types: *not in the game's data* (the consumers of each `t` name the stat).
- **Evidence:** wiki `|25||5% Trapping EXP` ↔ `RANDOlist[59][0] = "5"`, threshold `25*(0+1)`. Wiki `TALENT | +1 | +X Talent PTS for the first page!` ↔ `"+{_Talent_PTS_for_the_first_page!"`.
- **Rows:** Pen Pals 9/9; values differ at t 4 and 7 (wiki 10% Critter Gain, game `"1"`). Hoops 4/4, Darts 4/4. Darts wiki "Tan now counts as a miss" at 25; the code switches at throw 26.
- **Proposed repository:** `MinigameUpgradeRepo`, model `MinigameUpgrade`, category `Misc`, key (`minigame`, `index`), from a `_customblocks` fact `minigame_upgrades` (the two arrays). Pen Pals: `PenPalsBonusRepo` over `RANDOlist[59]`, model `PenPalsBonus`, category `Worlds/3`, key `score`.
- **Columns (Pen Pals):**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| index | `score` (= `25*(index+1)`) | Count | Score | `25` |
| value | `amount` | Numeric | Bonus Awarded (number) | `5` |

- **Unlabelled:** `RANDOlist[59]` — which stat each index feeds (values `5, 5, 15, 5, 1, 15, 5, 1, 1`); consumers of `"TrapMGbonus"` not traced. `OptionsListAccount[99]` (best Pen Pals score, by the comparison).
- **Display order:** index.

#### chat commands
- **Wiki tables:** `Secrets #3 "Misc Secrets"` — 1 row, Command, Effect.
- **Source:** *computed in code*: `_customEvent_ChatSend` in `ActorEvents_93` (`@13585765`): `("/dance"==""+this._UserInputto||"dance"==""+this._UserInputto)&&…` sets animation `"Za"`.
- **Evidence:** wiki `/dance` ↔ `"/dance"==""+this._UserInputto`.
- **Rows:** 1 / 1. Searched `"/[a-z]{3,12}"==` across the bundle; `/dance` is the only literal.
- **Proposed repository:** none (one literal).
- **Columns:** —
- **Unlabelled:** —
- **Display order:** —

#### post office orders
- **Wiki tables:** `Post Office #6, #8, #10, #12, #14, #16 "Companies & Rewards"` — 23, 31, 26, 8, 14, 16 rows, `Orders/rowO` (item, quantity).
- **Source:** `CustomLists.PostOfficePossibleOrders[box][0]` (`PostOfficePossibleOrders.json`, 6 boxes) — *already read by `PostOfficeRepo`* (all columns modelled: `PostOfficePart.item`, `base`, `increment`).
- **Evidence:** wiki `Copper Ore | 150` ↔ `["Copper", "150", "1.27"]`.
- **Rows:** 23/23, 31/31, 26/26, 8/8, 14/14, 16/16.
- **Proposed repository:** none; `PostOfficeRepo` (category `Worlds/2`, key box name).
- **Columns:** as modelled (`item` → item, `base` → quantity).
- **Unlabelled:** `PostOfficeExtra.x1` is established by `q._customBlock_OfficeboxOrders` (`@5045490`): `PostOfficeInfo[2][t][1] = Math.round(PostOfficePossibleOrders[t][1][0][0])` and "Complete" adds `PostOfficeInfo[2][t][1]` to `CurrenciesOwned.DeliveryBoxComplete` — boxes per completed order (value `1` in all six). `x2`–`x5` remain unlabelled.
- **Display order:** list order.

#### post office streaks
- **Wiki tables:** `Post Office #0–#3 "Orders"` — 2 rows × 10 each (streak 5–200, bonus boxes).
- **Source:** *computed in code*: `q._customBlock_OfficeboxOrders` (`@5045490`): streak `s = PostOfficeInfo[1][t][1]`; `0==s?0: 0==s%100?9: 0==s%50?5: 0==s%20?3: 0==s%5?1: 0`, stored in `PostOfficeInfo[2][t][0]` and added to `CurrenciesOwned.DeliveryBoxStreak` on completion.
- **Evidence:** wiki `20 → +3` ↔ `0==…%20?…PostOfficeDN2=3`.
- **Rows:** expression, periodic; wiki 40 cells (5–200), all consistent with the expression.
- **Proposed repository:** none (four literals); if exported: `_customblocks` fact `post_office_streak`.
- **Columns:** —
- **Unlabelled:** —
- **Display order:** —

#### guild giftboxes
- **Wiki tables:** `Guilds #3 "Guild Giftboxes"` — 20 rows, (category, item, quantity, chance, note). `Guilds #4 "Guild Giftboxes"` — 18 rows, `Sources/datarow`.
- **Source:** *computed in code*: `_event_InvItem5custom` in `ActorEvents_38` (`@8170710`), branch `"Quest38"` (`Guild_Giftbox`): `r = randomFloatBetween(0,250)`; `.5>r?("Trophy9",1): 45.5>r?(1.2>r?"FoodPotYe3":"FoodPotYe2",400): 77.5>r?("PremiumGem",25): 80.5>r?("PremiumGem",69): 150>r? (102.5 StoneA3b 1 / 120 StoneW2 3 / 137.5 StoneA2 4 / 138.25 StonePremLUK / 143.75 StoneHelm6 / else StoneW6, 1) : 187.5>r? (170 ExpBalloon1 1–4 / 182.5 ExpBalloon2 1–3 / else ExpBalloon3 1–2) : 200>r?("ResetFrag",3): 243.5>r? (203.75 Timecandy4 / 210 Timecandy3 / 222.5 Timecandy2 / else Timecandy1, 1) : ("PremiumGem",25)`.
- **Evidence:** wiki `Boost Food | Decent EXP Potion | 400x | 0.0028` ↔ `1.2>…?…="FoodPotYe3"` inside `45.5>` with quantity 400; (1.2 − .5)/250 = .0028.
- **Rows:** 20 outcomes / 20 wiki rows; 18 distinct items / 18 `Sources/datarow`.
- **Proposed repository:** `GiftBoxRollRepo`, model `GiftBoxRoll`, category `Misc`, key (`box`, `item`); source `_customblocks` fact `box_rolls` covering `_event_InvItem5custom` (shared with card packs and the other box items in that method).
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| box id | `box` | str | — | `Quest38` |
| item | `item` | str | item | `FoodPotYe3` |
| quantity (min–max) | `quantity_min`, `quantity_max` | Count | quantity | `400` |
| threshold difference / range | `chance` | Numeric | chance | `.0028` |

- **Unlabelled:** none.
- **Display order:** the chain's order.

#### card pack odds
- **Wiki tables:** `Gem Shop #4 "Card Packs"` — 9 rows, Img, Card Set, per-pack chance. `#5` — 19 rows, boss card × pack. `#6` — 3 rows, Roll, Dungeon Card, Dungeon Boss Card. `#7` — 12 rows, dungeon card odds. `#8` — 9 rows, dungeon boss card odds and overall.
- **Source:** *computed in code*: `_event_InvItem5custom` in `ActorEvents_38` (`@8143207`), one branch per `CardPack1`…`CardPack7`. Card ids resolve to monsters through the card item's `desc_line1` (`CardsZ0` → `babayaga`), then `CardStuff` (*already read by `CardRepo`*).
- **Evidence:** wiki `Baba Yaga || 30%` (Newbie) ↔ `CardPack1`: `5<randomInt(1,100)` else boss roll `…40>N?"CardsZ0"` with `10>N` taken first by `CardsZ14` (Radiant Amarok) — Baba Yaga 10–39 = 30%. Wiki `Poisonic Frog || 15%` ↔ `CardPack4` `16>N?"CardsX0"`.
- **Rows:** Newbie boss roll: Radiant Amarok 9% (`10>N`, N 1–100; wiki 10%), Baba Yaga 30%, Defecaus 35%, Amarok 26% (wiki 25%). Dungeon pack third roll: code takes the boss branch when `57<randomInt(1,100)` (43%), wiki states 73%; within it `71<randomInt(1,100)` (29%) selects `CardsX18–20` (Glaciaxus family) and otherwise `CardsX3/X4/X21/X5/X11/X12/X13`.
- **Proposed repository:** `CardPackRollRepo`, model `CardPackRoll`, category `Misc`, key (`pack`, `card`); source `_customblocks` fact `box_rolls` (shared with guild giftboxes).
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| pack | `pack` | str | pack column | `CardPack1` |
| roll index | `roll` | Count | Roll | `2` |
| card | `card` | str | Card | `CardsZ0` |
| chance | `chance` | Numeric | odds | `.30` |
| guard | `condition` | str | footnote `*` | `CardLv(wolfC)<4 …` |

- **Unlabelled:** `OptionsListAccount[71]` (compared with `1e4` before `CardsX21`/`CardsX22`).
- **Display order:** the chain's order.

#### gift drop tables
- **Wiki tables:** `Journeyman #0 "It's Your Birthday Droptable"` — 9 rows, chance, item.
- **Source:** *computed in code*: `_event_Updating` in `ActorEvents_209` (`@5562102`), branch `"Gift"==this._Ani`: `r = randomFloatBetween(0,100)`; `4>r?"ResetFrag": 10>r?"Timecandy1": 13>r?"Timecandy2": 14.5>r?"Timecandy3": 15>r?"Timecandy4": 30>r?"FoodPotYe2": 40>r?"ExpBalloon1": 46>r?"ExpBalloon2":"PremiumGem"`; a second draw `20>r` gives 2 drops, else 1.
- **Evidence:** wiki `|4% | Talent Point Reset Fragment` ↔ `4>…?…="ResetFrag"`.
- **Rows:** 9 / 9 (4, 6, 3, 1.5, .5, 15, 10, 6, 54). The 20% chance of two drops is in code only.
- **Proposed repository:** `BirthdayGiftRepo`, model `GiftRoll`, category `Misc`, key `item`; source `_customblocks` fact `birthday_gift` (same model as `AlchemyLevelUpGift`).
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| threshold difference | `chance` | Numeric | chance | `4` |
| item | `item` | str | item | `ResetFrag` |

- **Unlabelled:** none.
- **Display order:** the chain's order.


## Appendix B — Worlds 4–6 and classes

Conventions. `GA(x)` abbreviates `a.engine.getGameAttribute(x)`; `N(x)` abbreviates `c.asNumber(x)`. Offsets are character positions in `N_1.22.js`. "Row" counts exclude filler and placeholder rows unless stated.

Shared lists in this group:
- `CustomLists.NinjaInfo` serves **land ranks** (entries 34–37) and **sneaking floors / untie floors** (entries 3, 6–23).
- `CustomLists.RandoListo2` serves **gaming plants** (entry 0) and **gaming imports** (entries 1, 2, 4, 5).
- `CustomLists.Research` serves **stickers** (entries 23–25).
- `CustomLists.RANDOlist[101]` serves the Sneak Mastery part of **skill mastery bonuses**.
- The Rift interface actor (the actor whose init pushes `_GenINFO[95]`–`[98]` and `[112]`–`[113]`, offset 8986758) holds every skill-mastery and construct-mastery line.

---

#### egg rarities
- **Wiki tables:** `Breeding #5 "Egg Rarity"` — 11 rows; Egg, Base Exp, Mob Power Cap, Next Mob Chance, Chance To Rank Up.
- **Source:** *computed in code*. The egg rarity is the integer held in `GA("Breeding")[0][slot]`, 1…11 (capped by `Math.min(...+1,11)` at offset 9996192). No list holds the rarity names or values.
  - Base Exp: `_customBlock_ActionBlock("GiveBreedEXP")` (offset 7858095) multiplies by `Math.pow(1.85, Breeding[0][0])`.
  - Mob Power Cap: `_customBlock_Breeding("PetQTYonBreed", "0", rarity)` factor `(.2*i + .3*Math.floor((i+1)/4) + 1)`.
  - Chance To Rank Up: offset 9996192, `Math.pow(.3 + .005*Breeding[2][5], 1 + rarity) * _customBlock_Breeding("PetUpgBONUS","0",5,0)`.
  - Next Mob Chance: not established. The rarity multiplier that feeds breeding chance is `_customBlock_Breeding("3rdMulti")` = `1 + (.25*r^1.4 + (r/3)^6)`, which gives 1.25 / 1.75 / 3.16 for r = 1/2/3, not the wiki's 1x / 2x / 3x.
  - Egg names ("Normal Egg", "Copper Egg", …): *not in the game's data* (the strings `Normal_Egg` and `Copper_Egg` appear nowhere in the bundle or in the sections). They are the wiki's own labels.
- **Evidence:** wiki `Normal Egg | 1.85 | 1.2x | … | 0.11628125` ↔ r = 1: `1.85^1 = 1.85`; `.2*1 + .3*0 + 1 = 1.2`; `(.3+.005*1)^2 * 1.25 = 0.11628125`. This assumes `Breeding[2][5] = 1` and `PetUpgBONUS(5) = 1.25`. Those are player state and are not visible in the page.
- **Rows:** game rarities 1–11 (11) vs wiki 11.
- **Proposed repository:** `EggRarityRepo` (formula-driven, `sections = ()`), model `EggRarity`, category `Worlds/4`, key `rarity`.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| — | rarity | Count | (row order) | 1 |
| — | base_exp_multi | Numeric | Base Exp | 1.85 |
| — | mob_power_multi | Numeric | Mob Power Cap | 1.2 |
| — | rank_up_base | Numeric | Chance To Rank Up (before state terms) | 0.3 |

- **Unlabelled:** Next Mob Chance column — no expression in the bundle reproduces 1x/2x/3x. `Breeding("3rdMulti")` reads `GA("Breeding")[0][0]` and gives other values.
- **Display order:** rarity 1…11.

#### breedability
- **Wiki tables:** `Breeding #6 "Breedability"` — 10 rows; Image, Heart, Multi Required, Days to Obtain.
- **Source:** *computed in code*. `_customBlock_Breeding("2ndMulti","0",world,pet)` = `1 + Math.log(Math.max(1, Math.pow(Breeding[world+13][pet] + 1, .725)))`. The heart shown is `Math.min(9, Math.floor(Math.pow(2ndMulti - 1, .8))) + 1` (offsets 5690087 and 9740418).
- **Evidence:** wiki `3 | 3.38 | 25.59` ↔ heart 3 needs `2ndMulti ≥ 1 + 2^(1/.8) = 3.378`; the breedability total that reaches it is `exp(2.378/.725) − 1 = 25.58`. Wiki `2 | 2.00 | 2.97` ↔ `1 + 1^1.25 = 2.00`, `exp(1/.725) − 1 = 2.97`.
- **Rows:** hearts 1–10 (the `min(9,…)+1` cap) vs wiki 10.
- **Proposed repository:** `BreedabilityHeartRepo` (formula-driven, `sections = ()`), model `BreedabilityHeart`, category `Worlds/4`, key `heart`.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| — | heart | Count | Heart | 3 |
| — | multi_required | Numeric | Multi Required | 3.378 |
| — | breedability_required | Numeric | Days to Obtain (at speed multi 1) | 25.58 |

- **Unlabelled:** none.
- **Display order:** heart 1…10.

#### pet arena waves
- **Wiki tables:** `Breeding #10 "Pet Arena"` — 50 rows; Wave, Enemies, Wave Adjusted HP Totals (four HP columns).
- **Source:** `CustomLists.TerritoryINF`, 50 rows × 21 columns (section file `TerritoryINF.json`). Status: *already read by `InfiniteTerritoryRepo` (column 20 not modelled; HP totals computed in code)*. The wave setup at offset 9724100 selects row `wave mod 50` with cycle `floor(wave/50)`. For each enemy group k whose id does not begin with `Mob`, it sets HP = `(75 + (w + c*50 + 4)^2) * (1.13 + .003*floor(w/20))^(w + c*50) * (1 + round(100*(k + (w mod 13))^(k+1.3)) mod 5 * .2)`.
- **Evidence:** wiki `2 | Green Mushroom, Bored Bean | 271 | 3789427 | 6115852635 | 5985125346698` ↔ `TerritoryINF[1]` = `["mushG","500","0","200","beanG","10","0","200","Mob3","25","0","300",…,"0"]`. The formula for cycles 0–3 gives 271 / 3789427 / 6115852635 / 5985125346698.
- **Rows:** 50 game rows vs 50 wiki rows.
- **Differences:**
  - Wave 1: the wiki's HP (225) is the sum of the shipped health columns of `TerritoryINF[0]` (50+50+125). The formula gives 273. Waves 2 and 3 match the formula (271, 510), not the shipped sums (510, 735).
  - `TerritoryINF[1]` group 3 is `Mob3 / 25 / 0 / 300`, with a numeric health. The game skips it because its id begins with `Mob` (`0 != indexOf("Mob")`). `enemies_from_row` stops only at a non-numeric health, so `InfiniteTerritoryRepo` reads a third enemy `Mob3` into wave 2. The wiki lists two enemies.
- **Proposed repository:** extend `InfiniteTerritoryRepo`: skip ids beginning `Mob` and add a computed `hp_by_cycle` per wave. Model `InfiniteTerritory`, category `Worlds/4`, key `index`.
- **Columns:** (per enemy group, `TerritoryEnemy`, columns 4k…4k+3 — already modelled)

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| 4k | id | DisplayText | Enemies (via MonsterDefinitions name) | mushG → Green_Mushroom |
| 4k+1 | health | Numeric | HP total, wave 1 only (see above) | 500 |
| 4k+2 | colour | Numeric | — | 0 |
| 4k+3 | size | Numeric | — | 200 |
| — | hp_by_cycle | list[Numeric] | Wave Adjusted HP Totals | 271, 3789427, … |

- **Unlabelled:** `TerritoryINF` column 20 — values `"0"` in all 50 rows. The wave setup code does not read it. Columns 4k+2 and 4k+3 are named `colour`/`size` by the existing model. The wave setup copies them to `TerritoryInfo[14][10+4k]` / `[11+4k]` (for real mobs it overrides them with `80*cycle` and `200 + 100*cycle`).
- **Display order:** row index.

#### kitchen upgrades
- **Wiki tables:** `Cooking #0 "Table Upgrades"` — 10 rows; Unlock Order, Unlock Cost, Speed Upgrade, Fire Upgrade, Luck Upgrade.
- **Source:** *computed in code*, `_customBlock_CookingR`:
  - `"CookingNewKitchenCoinCost"` gives the coin cost by kitchen number t: `1==t?82e5:2==t?75e6:3==t?4e8:4==t?8e9:5==t?5e10:6==t?213e10:7==t?6e13:8==t?2e15:1e17`.
  - `"CookingUpgSpiceCostType"` gives the spice index as `Math.floor(2*t + i)` for kitchen t and upgrade i (0 speed, 1 fire, 2 luck).
  - Spice display names (Grasslands, Jungle, …): *not in the game's data* as text. They are the wiki's own labels for spice indices 0–20.
- **Evidence:** wiki `2 | 8200000 | Encroaching Forest | Tree Interior | Stinky Sewers` ↔ t=1: `82e5`; spices `2*1+0=2`, `3`, `4`. Wiki row 1 uses spices 0, 1, 2 — Grasslands, Jungle, Encroaching Forest.
- **Rows:** kitchens 0–9 (10) vs wiki 10. Kitchen 0 has no coin cost (initially unlocked).
- **Proposed repository:** `KitchenRepo` (formula-driven, `sections = ()`), model `Kitchen`, category `Worlds/4`, key `kitchen`.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| — | kitchen | Count | Unlock Order (−1) | 1 |
| — | coin_cost | Numeric | Unlock Cost | 8200000 |
| — | speed_spice | Count | Speed Upgrade | 2 |
| — | fire_spice | Count | Fire Upgrade | 3 |
| — | luck_spice | Count | Luck Upgrade | 4 |

- **Unlabelled:** none. The spice-name mapping (index → area name) must come from the wiki; the game draws spices as images.
- **Display order:** kitchen number.

#### ribbons
- **Wiki tables:** `Cooking #3 "Using Ribbons"` — 20 rows; Rank, Multiplier, Bonus Compared to rank before, Rank 1 Ribbons Required.
- **Source:** *computed in code*. `_customBlock_Summoning("RibbonBonus", rank)` = `1 + (Math.floor(5*t + Math.floor(t/2)*(4 + 6.5*Math.floor(t/5))) + floor(t/4)*EMPEROR_SET/4 + floor(t/10)*Dreamstuff("CloudBonus",73) + floor(t/20)*JellyOperation("RoG_BonusQTY",60))/100`. The last three terms are account state and are 0 without those unlocks. `_customBlock_CookingR("RibbonsMaxLV")` returns `25`.
- **Evidence:** wiki `Rank 2 | 1.14x` ↔ `1 + (10 + 1*(4+0))/100 = 1.14`; `Rank 3 | 1.19x` ↔ `1 + (15 + 4)/100`.
- **Rows:** game ranks 1–25 (`RibbonsMaxLV` = 25) vs wiki 20. Ranks 21–25 are absent from the wiki.
- **Proposed repository:** `RibbonRankRepo` (formula-driven, `sections = ()`), model `RibbonRank`, category `Worlds/4`, key `rank`.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| — | rank | Count | Rank | 2 |
| — | multiplier | Numeric | Multiplier | 1.14 |

- **Unlabelled:** "Bonus Compared to rank before" is the ratio of consecutive multipliers (wiki arithmetic). "Rank 1 Ribbons Required" matches `2^(rank−1)`. The merge rule that produces it was not located in the bundle.
- **Display order:** rank.

#### skill mastery bonuses (The Rift)
- **Wiki tables:**
  - `Alchemy #18`, `Breeding #14`, `Catching #3`, `Choppin #4`, `Construction #11`, `Cooking #5`, `Divinity #7`, `Farming #15`, `Fishing #4` (heading "Drops"), `Gaming #15`, `Laboratory #4`, `Mining #3`, `Research #5`, `Sailing #8`, `Smithing #8`, `Sneaking #12`, `Spelunking #1`, `Summoning #19`, `Trapping #4`, `Worship #9`, all "Skill Mastery". Each has 7 rows; Total Level Req, Bonus.
  - `Construction #12 "Construct Mastery"` — 7 rows.
  - `Sneaking #10 "Sneak Mastery"` and `The Rift #2 "Rift Bonuses"` — 8 rows; Rank, Sneaking Skill Bonus, Account Bonus.
  - `The Rift #3 "Skill Mastery"` — 8 rows, a three-skills-per-row compilation.
- **Source:**
  - Skill mastery: *computed in code* (hard-coded in the Rift interface actor's init, offset 8986758; drawn at offset 8841513). No CustomList holds it.
    - `_GenINFO[95]` has 7 templates: `+25%_{_EXP_GAIN`, `+10%_{_EFFICIENCY`, `+5%_TOTAL_DAMAGE`, `+10%_ALL_SKILL_EXP`, `+5%_ALL_SKILL_EFFICIENCY`, `+1%_PRINTER_OUTPUT`, `+25%_ALL_SKILL_EXP`.
    - `_GenINFO[96]` has 24 skill words: `MINING … SUMMONING`, then `FILLER` ×6.
    - `_GenINFO[97]` has the level thresholds `150,200,300,400,500,750,1000`.
    - `_GenINFO[98]` has 24 per-skill overrides for the 200 line (`""` where the template applies).
    - Line 2 (300) is `ALL_{_CARDS_ARE_NOW_PASSIVE` for skills 0, 2, 3, 5, 6, 8 (Mining, Chopping, Fishing, Catching, Trapping, Worship). Every other skill uses the template.
    - Skill 18 (Spelunking) uses its own string: `"+25%_SPELUNKING_EXP +30%_SPELUNKING_EFFICIENCY ALL_SPELUNKING_CARDS_ARE_NOW_PASSIVE +15_MAX_STAMINA_FOR_EVERYONE +3_DAILY_PAGE_READS +10%_STAMINA_REGEN_RATE 1.50X_ALL_AMBER_GAIN"`.
    - The selected skill `_GenINFO[92]` is clamped to `Math.min(18, …)`.
  - Construct mastery: same actor. `_GenINFO[112]` = `250,500,750,1000,1250,1500,2500`; `_GenINFO[113]` = 7 texts (`+1%_REFINERY_SPD_PER_10_TOT_LV`, …).
  - Sneak mastery: `CustomLists.RANDOlist[101]` (8 entries). Status: *already read by `RandoListRepo`* as `ninja_knowledge_desc` (elements only; no row model).
- **Evidence:**
  - Wiki Alchemy `200 | +5% All liquid cap` ↔ `_GenINFO[98][4]` = `+5%_ALL_LIQUID_CAP`.
  - Wiki Chopping `200 | +10% Chopping Efficiency` ↔ `_GenINFO[95][1]` `+10%_{_EFFICIENCY` with `{` = `_GenINFO[96][2]` `CHOPPING`.
  - Wiki Sneaking #10 `I | Gemstone Ninja Knowledge | +30% DROP RARITY` ↔ `RANDOlist[101][0]` = `Gemstone_Ninja_Knowledge_{_+30%_DROP_RATE`.
- **Rows:** 18 skills × 7 + Spelunking 7 = 133 game lines vs 7 on each skill page. Differences:
  - Research: the wiki page has a table; the game has none. Research would be skill 19, where `_GenINFO[96][19]` = `FILLER` and `_GenINFO[92]` cannot exceed 18.
  - Smithing: the wiki's Smithing page says `+10% Forge Ore Capacity`; the game has `+25%_FORGE_ORE_CAPACITY` (The Rift #3 has +25%).
  - Sneak Mastery: the game says `+30%_DROP_RATE`; the wiki says `+30% DROP RARITY`.
  - Sneak Mastery: the game rows 5–7 are `Haha_yea_there's_no_bonus_here_yet.` placeholders (3). The wiki shows 8 rows.
- **Proposed repository:** `SkillMasteryRepo` (source is bundle code, not a section — needs a bundle reader or an override table checked against it), model `SkillMastery`, category `Worlds/4`, key `skill` + `level`. `ConstructMasteryRepo` the same, key `level`. Sneak Mastery: a row model on `RANDOlist[101]` (`SneakMasteryRepo`, key `rank`, category `Worlds/6`).
- **Columns (SkillMastery):**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| — | skill | DisplayText | (page) | ALCHEMY |
| — | level | Count | Total Level Req | 200 |
| — | bonus | DisplayText | Bonus | +5%_ALL_LIQUID_CAP |

- **Unlabelled:** none.
- **Display order:** skill order of `_GenINFO[96]` (Mining, Smithing, Chopping, Fishing, Alchemy, Catching, Trapping, Construction, Worship, Cooking, Breeding, Laboratory, Sailing, Divinity, Gaming, Farming, Sneaking, Summoning, then Spelunking as 18). The interface grid is `3*floor(x/53) + floor(y/47)`, i.e. three per column.

#### gaming plants
- **Wiki tables:** `Gaming #0 "Mutation"` — 10 rows; Mutation/Plant Name, Effect.
- **Source:** `CustomLists.RandoListo2[0]`, 9 entries (section `RandoListo2.json`). Status: *already read by `RandoListo2Repo`* as `gaming_plant_desc` (elements only; no row model). The game draws it at offset 10209741: `RandoListo2[0][_GenINFO[41]]` split on `|`, where `_GenINFO[41]` is the selected mutation 0–8. Plant names are *not in the game's data* (no `Fungi`/`Bonsai` name list in bundle or sections; mutations are drawn as images).
- **Evidence:** wiki `Fungi | Gives 3x more Bits when picked, but gives no gaming exp. Usually, gaming exp is based on B…` ↔ `RandoListo2[0][0]` = `Gives_3x_more_₣_when_picked,_but_gives_no_gaming_exp.|Usually,_gaming_exp_is_based_on_₣_gained` (₣ = Bits).
- **Rows:** 9 game descriptions vs 10 wiki rows. The wiki's `Sprout` row has no game entry: the game shows `Click_on_any_unlocked_mutation_to_see_more_info` when `_GenINFO[41] == -1`.
- **Proposed repository:** `GamingMutationRepo` (reads `RandoListo2` via `RandoListo2Repo`), model `GamingMutation`, category `Worlds/5`, key `index`. The names come from an override.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| [i] | description | DisplayText | Effect | Gives_4x_₣_per_evolution… |

- **Unlabelled:** `RANDOlist[78]` (named `x_y_of_mutation_display`) and `RandoListo2[3]` (18 numbers, read as `[2*s]`, `[2*s+1]`) are draw coordinates for the 9 mutation icons.
- **Display order:** index 0–8.

#### gaming imports
- **Wiki tables:** `Gaming #1 "Imports"` — 9 rows; Image, Name, Flavor Text & Effect, Bonus Per Upgrade, Unlock Cost.
- **Source:** `CustomLists.RandoListo2[1]` (names, 10), `[2]` (flavour), `[4]` (effect), `[5]` (bonus text), plus `CustomLists.GamingBoxes` columns 1–2. Status: *already read by `RandoListo2Repo` (`gaming_import_names`, `gaming_import_flavour`, `gaming_import_effect`, `gaming_import_bonus_desc`; no joined model) and `GamingBoxRepo` (`cost_a`, `cost_b`)*. Unlock cost is *computed in code*: `_customBlock_GamingStatType("BoxCost", t)` = `GamingBoxes[t][1] * 10^GamingBoxes[t][2]`. The per-upgrade cost is `"ImportItemCOST"` = BoxCost / 4 × 1.4^level. The per-upgrade bonus is `"ImportItemBonus"`.
- **Evidence:** wiki `Little Sprinkler | … | Recharges +1% Faster | 2e5` ↔ `RandoListo2[1][0]` `Little_Sprinkler`, `[5][0]` `Recharges_+{%_faster`, `GamingBoxes[0]` = `["Half_Opened_Box","2","5",…]` → `2 * 10^5`.
- **Rows:** 9 game rows (excluding `RandoListo2[1][9]` = `idk` and `GamingBoxes[9]` `Empty_Box`) vs wiki 9.
- **Proposed repository:** `GamingImportRepo` (sections `RandoListo2`, `GamingBoxes`), model `GamingImport`, category `Worlds/5`, key `name`.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| RandoListo2[1][i] | name | DisplayText | Name | Little_Sprinkler |
| RandoListo2[2][i] | flavour | DisplayText | Flavor Text | A_small_metal_sprinkler,… |
| RandoListo2[4][i] | effect | DisplayText | Effect | Instantly_grows_sprouts… |
| RandoListo2[5][i] | bonus | DisplayText | Bonus Per Upgrade | Recharges_+{%_faster |
| GamingBoxes[i][1] | cost_mantissa | Numeric | Unlock Cost | 2 |
| GamingBoxes[i][2] | cost_exponent | Count | Unlock Cost | 5 |

- **Unlabelled:** none new (GamingBoxes columns 3–13 are modelled by `GamingBox`).
- **Display order:** index 0–8.

#### gaming snail
- **Wiki tables:** `Gaming #5 "Imports"` — 51 rows; one column (snail name).
- **Source:** *computed in code*. A comma-separated string is pushed to the gaming interface actor's `_GenINFO[132]` (offset 10529356): `"Buckie_Dumbo,Newbie,Beginner,…,The_Absolute_Unit,uhh,huh,wow,no_way,beter_griffin"`, 56 names. The display at offset 10197918 is `_GenINFO[132].split(",")[GamingSprout[32][1]] + "_Snail_-_Lv." + level`.
- **Evidence:** wiki `Newbie Snail` ↔ element 1 `Newbie` + `_Snail`.
- **Rows:** 56 game names (levels 0–55) vs wiki 51 (levels 0–50). The last five (`uhh`, `huh`, `wow`, `no_way`, `beter_griffin`) are absent from the wiki.
- **Proposed repository:** `SnailRankRepo` (bundle string; no section), model `SnailRank`, category `Worlds/5`, key `level`.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| [i] | name | DisplayText | (name, + " Snail") | Newbie |

- **Unlabelled:** none.
- **Display order:** snail level = element index.

#### palette messages
- **Wiki tables:** `Gaming #12 "Palette"` — 8 rows; one column.
- **Source:** `CustomLists.Spelunky[15]`, 8 entries (section `Spelunky.json`, 43 entries). Status: *already read by `ElixirRepo`, `HaulRepo`, `TunnelRepo`, `BigFishBonusRepo` (other entries; entry 15 not modelled)*. The game cycles through it on the palette screen (offset 10223356), splitting on `|`.
- **Evidence:** wiki `YOU HAVE NO COLOURS ON YOUR PALETTE!!! Double click a colour to start growing colourful pl…` ↔ `Spelunky[15][0]` = `YOU_HAVE_NO_COLOURS_ON_YOUR_PALETTE!!!|Double_click_a_colour_to_start_growing_colourful_pl…`.
- **Rows:** 8 vs 8.
- **Proposed repository:** `PaletteTipRepo` (section `Spelunky`), model `PaletteTip`, category `Worlds/5`, key `index`.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| [15][i] | text | DisplayText | (message) | Click_the_VIEW_button… |

- **Unlabelled:** none.
- **Display order:** index (the game shows `_GenINFO[206]` rising through 0…7).

#### crops
- **Wiki tables:** `Farming #1`–`#7 "List of Crops"` (template `FarmingCrops/row`) — 21, 25, 15, 23, 23, 123, 100 rows; Name, Evo-Chance, Time to collect, Base Exp.
- **Source:** `CustomLists.SeedInfo`, 7 rows (section `SeedInfo.json`). Status: *already read by `SeedInfoRepo`*: columns 0–6 are modelled. The crop id range per seed is columns 2–3. Crop names are *not in the game's data* (`Sake_Maki`, `Glassy_Bananas` and `Stargazer` appear in no section and not in the bundle; crops are drawn as images). Per-crop values are *computed in code*, `_customBlock_FarmingStuffs`:
  - crop id: `"CropType"` = `SeedInfo[seed][2] + FarmPlot[plot][2]` (k = position within the seed).
  - Evo-Chance: `"NextCropChance"` = (state multipliers) × `ActorEvents_623._GenINFO[68][seed]` × `SeedInfo[seed][6]^k`. The term `_GenINFO[68]` is initialised (offset 11555999, by push count) to `SeedInfo[0][5]` for every seed type. No per-seed assignment was found — uncertain.
  - Time to collect: `"GrowthReq"` = `14400 * 1.5^seed` seconds. Medal (seed 6) uses `25200 * FarmingStuffs("GrowthRate")`.
  - Base Exp: harvest (offset 11439885) `giveEXP(16, (5 + 25*seed*2^seed*1.25^k) * FarmingStuffs("FarmingEXP") * …)`.
- **Evidence:** wiki `Carrot | Earthy` (first row of #2) ↔ `SeedInfo[1]` = `["EARTHY","1","21","45","10","0.12","0.63"]`, crop 21 = first Earthy crop.
- **Rows:** game crop ids 0–329 (330) = 21+25+15+23+23+123+100 = 330 wiki rows. The counts per seed match exactly.
- **Proposed repository:** `CropRepo` (joins `SeedInfoRepo`; formula-driven), model `Crop`, category `Worlds/6`, key `crop_id`. The names come from an override.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| — | crop_id | Count | (row) | 21 |
| — | seed | DisplayText | (table / Evo type) | EARTHY |
| — | position | Count | — | 0 |
| — | evo_decay | Numeric | Evo-Chance (SeedInfo[s][6]^k) | 0.63 |
| — | growth_seconds | Numeric | Time to collect | 21600 |
| — | base_exp | Numeric | Base Exp | 55 |

- **Unlabelled:** `SeedInfo` column 5 (0.30, 0.12, 0.04) — modelled as `next_crop_chance`, but the only read seen is `SeedInfo[0][5]` (row 0) at offset 11555999.
- **Display order:** crop id.

#### land ranks
- **Wiki tables:** `Farming #8 "Land Rank Database"` — 20 rows; Image, Land Rank, Name, Value, Bonus.
- **Source:** `CustomLists.NinjaInfo[34]` (names), `[35]` (descriptions), `[36]` (values), `[37]` (total land rank required), 20 each (section `NinjaInfo.json`, 42 entries). Status: *already read by `TomeRepo` and `LabBonusRepo` (other entries; 34–37 not modelled)*.
  - `_customBlock_FarmingStuffs("LankRankUpgBonus", t)` = `NinjaInfo[36][t] * FarmRank[2][t]` for t ∈ {4, 9, 14, 19}. Otherwise it is `1.7 * NinjaInfo[36][t] * L / (L + 80)`, where `L = FarmRank[2][t]`. Both carry state multipliers.
  - An upgrade is unavailable while `_GenINFO[173] < NinjaInfo[37][t]` (offset 11192364).
- **Evidence:** wiki `1 | Evolution Boost | 250 | Increases next crop chance by +% per rank of the land plot` ↔ `NinjaInfo[37][0]=1`, `[34][0]=Evolution_Boost`, `[36][0]=250`, `[35][0]=Increases_next_crop_chance_by_+{%_per_rank_of_the_land_plot`.
- **Rows:** 20 vs 20.
- **Proposed repository:** `LandRankUpgradeRepo` (section `NinjaInfo`), model `LandRankUpgrade`, category `Worlds/6`, key `name`.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| [34][i] | name | DisplayText | Name | Evolution_Boost |
| [35][i] | description | DisplayText | Bonus | Increases_next_crop_chance… |
| [36][i] | value | Numeric | Value | 250 |
| [37][i] | rank_required | Count | Land Rank | 1 |

- **Unlabelled:** none.
- **Display order:** index (grid `floor((x−168)/51) + 5*floor((y−54)/56)`, five per row).

#### stickers
- **Wiki tables:** `Farming #13 "Sticker Depot"` — 7 rows; Sticker, Seed Type, Bonus.
- **Source:** `CustomLists.Research[23]` (names), `[24]` (descriptions), `[25]` (per-sticker value), 12 each (section `Research.json`, 52 entries). Status: *already read by `SushiRepo`, `ButtonTaskRepo`, `JellyUpgradeRepo`, `SushiStationUpgradeRepo` (other entries; 23–25 not modelled)*.
  - `_customBlock_FarmingStuffs("StickerBonus", t)` = (state multipliers) × `GA("Research")[9][t]` × `Research[25][t]`.
  - The seed link comes from `AttemptMegacropGrowth`, which is called with `FarmPlot[n][0]` (the plot's seed index), so sticker t belongs to seed t (`SeedInfo[t]`).
- **Evidence:** wiki `Mega Mongo Sticker | Basic | Multiplies Class EXP gain for all of your players by a staggering x` ↔ `Research[23][0]` `Mega_Mongo_Sticker`, `[24][0]` `Multiplies_Class_EXP_gain_for_all_of_your_players_by_a_staggering_}x`, `SeedInfo[0]` `BASIC`.
- **Rows:** 7 real game rows (entries 7–11 are `Nonexistent_Sticker` with joke descriptions and value 1) vs wiki 7.
- **Proposed repository:** `StickerRepo` (sections `Research`, `SeedInfo`), model `Sticker`, category `Worlds/6`, key `name`.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| [23][i] | name | DisplayText | Sticker | Mega_Mongo_Sticker |
| [24][i] | description | DisplayText | Bonus | Multiplies_Class_EXP… |
| [25][i] | value_per_sticker | Numeric | (Bonus amount) | 10 |
| — | seed | DisplayText | Seed Type (SeedInfo[i][0]) | BASIC |

- **Unlabelled:** none.
- **Display order:** index.

#### sneaking floors
- **Wiki tables:** `Sneaking #1 "Floors"` — 12 rows; #, Boss, Loot Table, Stealth for 0% Detection, Door HP, Coin Gain, Exp Gain.
- **Source:** `CustomLists.NinjaInfo`, entries 3, 9, 10, 11 (12 each) and 12–23 (loot, one per floor). Status: *already read by `TomeRepo`, `LabBonusRepo` (other entries; these not modelled)*. Mastery-rank values are *computed in code*. At load (offset 6455000) the game rescales:
  - `NinjaInfo[3][i] = .01*v*NinjaInfo[3][10]^MR` (then `[3][0]=1`).
  - `[9][i] = .1*v*[9][11]^MR` (then `[9][0]=.01`).
  - `[10][i] = .1*v*[10][11]^MR`.
  - `[11][i] = .1*v*[11][11]^MR`.
  - MR = `OptionsListAccount[231]`. The rescale applies when `OptionsListAccount[232] > .99`.
  - `Ninja("DetectionDEC")` = `1 − 1.1*S/(S + NinjaInfo[9][floor])`, so 0% detection needs `S = 10 × NinjaInfo[9][floor]`.
- **Evidence:** wiki floor 2 `Base: 150 … I: 300000000.00` (stealth), `Base: 150 … I: 60000000000.00` (door), `Base: 100 … I: 600000000.00` (coin), `Base: 40 … I: 100000000.00` (exp):
  - Stealth: `10*NinjaInfo[9][1]=10*15=150`; MR I: `10*.1*15*2e7 = 3e8`.
  - Door: `NinjaInfo[3][1]=150`; MR I: `.01*150*4e10 = 6e10`.
  - Coin: `[10][1]=100`; MR I: `.1*100*6e7`.
  - Exp: `[11][1]=40`; MR I: `.1*40*2.5e7`.
  - Loot: floor 1 `Funky Hat, Straw Hat` ↔ `NinjaInfo[12]` = `["NjItem2","0.001","NjItem0","0.10"]` (NjEQ names `Funky_Hat`, `Straw_Hat`).
- **Rows:** 12 floors vs 12.
- **Proposed repository:** `SneakingFloorRepo` (sections `NinjaInfo`, `NjEQ`), model `SneakingFloor`, category `Worlds/6`, key `floor`.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| [3][f] | door_hp | Numeric | Door HP | 150 |
| [9][f] | detection | Numeric | Stealth for 0% Detection (×10) | 15 |
| [10][f] | coins | Numeric | Coin Gain | 100 |
| [11][f] | exp | Numeric | Exp Gain | 40 |
| [12+f] | loot (pairs item, chance) | list | Loot Table | NjItem0, 0.05 |

- **Unlabelled:**
  - `NinjaInfo[0]` and `[2]`: 12 zeros each; no read seen.
  - `NinjaInfo[1]`: `0, 0, 13, 19` — added to the y position of the floor's `NinjaBoss` actor (offset 11477200).
  - `NinjaInfo[4]` and `[5]`: 106 each; values `0, 0, -1 …`; no read seen.
  - Boss column: no list was matched to it (wiki floor 1 `Safe Room`).
- **Display order:** floor index.

#### sneaking untie floors
- **Wiki tables:** `Sneaking #0 "Untying"` — 9 rows; Character, Floor.
- **Source:** `CustomLists.NinjaInfo[7]` (starting floor per character slot), `[8]` (untie amount needed), `[6]` (bar x position), 12 each. Status: *already read by `TomeRepo`, `LabBonusRepo` (other entries; these not modelled)*.
  - A new account creates `Ninja[n] = [NinjaInfo[7][n], 0, 0, 0]` for n < 12 (offset 6193261).
  - `Ninja("PlayerUntied", n)` = `Ninja[n][3] >= NinjaInfo[8][n]`.
- **Evidence:** wiki `2 | 3` ↔ `NinjaInfo[7][1]` = `2`. The wiki numbers both the character (index + 1) and the floor (value + 1) from 1. `NinjaInfo[7]` = `[0,2,3,4,4,5,6,6,6,7,10,11]`, so wiki `3 | 4` and `4 | 5` match indices 2 and 3.
- **Rows:** 12 game slots vs wiki 9 (characters 2–10). Slot 0 (character 1) starts untied: `NinjaInfo[8][0]=0`. Slots 10–11 (characters 11–12, floors 11 and 12, untie 30000000 and 200000000) are absent from the wiki.
- **Proposed repository:** `NinjaTwinRepo` (section `NinjaInfo`), model `NinjaTwin`, category `Worlds/6`, key `slot`.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| [7][n] | start_floor | Count | Floor (+1) | 2 |
| [8][n] | untie_required | Numeric | — | 10 |

- **Unlabelled:** `NinjaInfo[6][n]` — `0, 200, 650, 150`. It is the x offset of the untie bar image (offset 11483605) and is copied to `_GenINFO[89]`.
- **Display order:** slot.

#### summoning battles
- **Wiki tables:** `Summoning #0`–`#7 "Stone Battles"` (template `SummoningBattle/Row`) — 9, 15, 11, 14, 13, 13, 14, 18 rows; Name, Enemy, Bonus, Attack, HP, Speed.
- **Source:** `CustomLists.SummonEnemies`, a composite of 15 sub-lists (section `SummonEnemies.json`). Status: *new repository*.
  - Per-battle lists `[0]`–`[5]`, `[7]`, `[8]` hold 133–135 entries. `[0]` is the monster id.
  - `[6]`: win-bonus texts (32).
  - `[9]`–`[11]`: 40-entry endless-mode lists.
  - `[12]`: endless modifiers (11).
  - `[13]`, `[14]`: summoning-stone trial HP/DMG bases (9).
- **Evidence:** wiki cells `Walter and his Lil Shrooms | Red Mushroom | 7 | 10 | Green | 5` ↔ index 12: `[0]` `mushR`, `[4]` `Walter_and_his_Lil_Shrooms`, `[5]` `7`, `[7]` `10`, `[8]` `5`. Wiki `Pablo and his Plump Piggies | Piggo | 1 | 8 | White | 0` ↔ index 86: `Pet1`, `[5]` 1, `[7]` 8, `[8]` 0. The wiki's cleaned cells do not follow its header: cell 3 is `[5]`, cell 4 is `[7]`, cell 5 is the stone colour, cell 6 is `[8]`.
- **Rows:** 128 named game rows (`[4] != "_"`). Of these:
  - 9 White (86–94), 15 Green (0–19 real), 12 Yellow (20–31), 14 Blue (32–45), 13 Purple (46–58), 13 Red (59–71), 14 Cyan (72–85) and 18 Teal (115–132) = 108.
  - 20 more are not stone battles: rift 95–99, Crystal gambits 100–105, bosses 106–114.
  - Wiki: 107. Yellow shows 11 of 12 on the wiki. Which one is missing cannot be read from the samples. The colour ranges are inferred from wiki counts and orderings; the bundle's colour assignment was not traced.
- **Proposed repository:** `SummoningBattleRepo` (section `SummonEnemies`), model `SummoningBattle`, category `Worlds/6`, key `name`. Also `SummoningWinBonusRepo` (`[6]`), `SummoningEndlessRepo` (`[9]`–`[12]`).
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| [0][i] | enemy_id | str | Enemy (via MonsterDefinitions) | mushR |
| [4][i] | name | DisplayText | Name | Walter_and_his_Lil_Shrooms |
| [5][i] | win_bonus | Count (1-based into [6]) | Bonus | 7 |
| [7][i] | win_bonus_value | Numeric | (cell 4) | 10 |
| [8][i] | difficulty | Numeric | (cell 6) | 5 |

- **Unlabelled:**
  - `SummonEnemies[1]` — `26, 27, 20`; subtracted from the enemy image x when a battle unit is drawn.
  - `SummonEnemies[2]` — `41, 18, 21`; subtracted from the enemy image y.
  - `SummonEnemies[3]` — `8, 9, 10`; pushed onto each spawned unit's list after its position values. Its effect was not traced.
  - `[8]` is established as `Summoning2("OpponentDifficulty")`. `[7]` is added to `SummWinBonus[[5]−1]` per win and shown ×3.5 in the interface.
  - Wiki columns Attack/HP/Speed: not matched to any list; enemy stats derive from `Summoning2("EnemyDMG")`/`"EnemyHP"` through difficulty.
- **Display order:** by `[8]` (difficulty) within each colour, as the wiki samples show (Jonesy 4, Walter 5, Lex 6).

#### family bonuses
- **Wiki tables:** `Classes #0 "Family Bonuses"` — 21 rows; Class, Family Bonus. `Codex #0 "Family"` — 18 rows; Class, Family Bonus.
- **Source:** `CustomLists.ClassFamilyBonuses` (42 rows × 7), `CustomLists.ClassAccountBonus` (42 × 2), and `CustomLists.ClassFamilyBonusDISPorder` (25; display order). Status: *already read by `GameClassRepo` (wt-W6-inventory; `ClassFamilyBonusDISPorder` not read)*.
  - `_customBlock_FamilyBonsuesREAL(classId, t, lv)` (offset 6462829): for t = 0 it evaluates `ClassFamilyBonuses[classId][3]` with x1 = `[1]` and x2 = `[2]`. For t ≠ 0 it evaluates `[6]` with `[4]`, `[5]`. The input is `max(0, round(lv − ClassAccountBonus[classId][1]))`.
  - `classId` indexes `ClassNames` directly: `ClassNames[7]=WARRIOR`, `ClassFamilyBonuses[7]=+{_TOTAL_STR`, `ClassAccountBonus[7]=["WARRIOR","9"]`.
  - **`GameClassRepo` pairs `ClassFamilyBonuses[i]` with `ClassNames[i+1]` (`NAME_OFFSET = 1`), which attaches every family bonus to the next class** (e.g. `+{_TOTAL_STR` to BARBARIAN). The three tables share one index with `ClassNames`: `ClassAccountBonus[12]` and `ClassNames[12]` are both `DIVINE_KNIGHT`.
- **Evidence:** wiki Codex `Warrior | +Total Strength (+1 every 5 levels)` ↔ `ClassFamilyBonuses[7]` = `["+{_TOTAL_STR","1","5","intervalAdd","_","_","txt"]`.
- **Rows:** 25 classes listed by `ClassFamilyBonusDISPorder` (`7,19,31,2,8,9,…,5`) vs wiki 21 (Classes) and 18 (Codex). The remaining 17 of 42 rows are `NO_FAMILY_BONUS`, `NOPE` or `FILLER`. The wiki Classes cells read `Warrior 38`; the `38` has no counterpart established in these lists.
- **Proposed repository:** correct `GameClassRepo` (offset 0) and add `ClassFamilyBonusDISPorder` for order. Model `GameClass`, category `Misc`, key `name`.
- **Columns (ClassFamilyBonuses):**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| 0 | family_bonus | DisplayText | Family Bonus | +{_TOTAL_STR |
| 1 | x1 | Numeric | (+1 …) | 1 |
| 2 | x2 | Numeric | (… every 5 levels) | 5 |
| 3 | family_scaling | DisplayText | — | intervalAdd |
| 4 | second_x1 | Numeric | — | _ |
| 5 | second_x2 | Numeric | — | _ |
| 6 | second_scaling | DisplayText | — | txt |
| ClassAccountBonus[1] | level_offset | Count | — | 9 |

- **Unlabelled:** `ClassAccountBonus[i][0]` for i = 0–5 is bonus text (`%_Rare_Drop_Chance`); for i ≥ 6 it is the class name. It is collected into `_ClassAccountBonuses` (offset 7018905); the use was not traced. Columns 4–6 of `ClassFamilyBonuses` are placeholders (`_`, `_`, `txt`) in every row, though the bundle reads them as a second bonus.
- **Display order:** `ClassFamilyBonusDISPorder` (offset 5359945).

#### Masterius tasks
- **Wiki tables:** `Masterius #0 "All Tasks"` — 4 rows; Class, Task, Notes.
- **Source:** *computed in code*. `scripts.DialogueDefinitions2["Masterius"]` holds only the generic quest `Masterius1` (`Inner_Voice_Followed:` ≥ 1). It is already read with the dialogue repositories. The per-class task is hard-coded around offset 18781680, keyed on `GA("CharacterClass")`:
  - 10 (Blood Berserker): `…DEFEAT_25_DIFFERENT_MONSTER_TYPES!…`
  - 25 (Beast Master): `…hunt_down_the_legendary_spirit_reindeer,_without_teleporting…`
  - 36 (Bubonic Conjuror): `…eradicate_the_infestation_of_Tremor_Wurms_in_World_5…`
  - 12 (Divine Knight): `…Go_to_the_Valley_of_the_Bean_in_World_1…`
  - Any other class: `Only_Blood_Berserkers,_Beast_Masters,_Bubonic_Conjurors,_and_Divine_Knights_have_a_Master_Class`.
- **Evidence:** wiki `Death Bringer | Kill 25 Unique Mobs` ↔ class 10 Inner Voice `BOUT_TIME_YOU_LISTEN_TO_ME!_WE_MUST_CRUSH_OUR_ENEMIES,_AND_DEFEAT_25_DIFFERENT_MONSTER_TYPES!…`.
- **Rows:** 4 vs 4. The "400 in 200 seconds" figures of the Arcane Cultist row were not located as data.
- **Proposed repository:** `MasterClassTaskRepo` (bundle code; override checked against the dialogue strings), model `MasterClassTask`, category `Misc`, key `class_id`.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| — | class_id | Count | Class (via ClassNames) | 10 |
| — | inner_voice | DisplayText | Task | BOUT_TIME_YOU_LISTEN… |

- **Unlabelled:** none.
- **Display order:** as the wiki (by master class).


## Appendix C — World 7 and minigame shops

Section files: `IdleonWikiBot4.0/generated/sections/1.22/<Name>.json`. Bundle offsets are for `N_1.22.js` and change with every build; a code anchor (the `"Key"==e` rule name or a quoted literal) is given beside each so it can be found again. `Spelunk`, `Research`, `OptionsListAccount`, `Dream`, `Boats` without `CustomLists.` are **save** arrays, not lists.

Composite entries named in `overrides/names/section_indexes/` are quoted with that name. Entries of `Research` and `Spelunky` currently read by a repository: `Research[30,32,33,34,35,36,37,39,44]`, `Spelunky[3,4,5,6,7,14,16,17,18]`. Every other index cited below is read by no repository.

Lists shared by several needs:
- `CustomLists.Spelunky[20]` + `[21]`: *coral reef levels* (table 3) and *tome bonuses* (epilogue rows).
- `CustomLists.Owlz` column 4: *Orion bonuses* (rows 1–6) and *Poppy bonuses* (rows 10–16).
- `CustomLists.Spelunky[27..30]`: both *clamworks* tables.
- Code literals in the Orion/Poppy behaviour: *megafeathers* and *megafish*.
- Code literals in the island behaviour (`_customEvent_IslandStuff`): all four *island expeditions* tables.

---

#### Minehead opponents
- **Wiki tables:** `Mr Minehead's Depth Charge #0 "Opponents & Bonuses"` — 32 rows (`Minehead/row`), columns Minehead, Introduction, Bonus, Hp, Depth Charges.
- **Source:** a join across `CustomLists.Research` (`Research.json`, 52 entries): `Research[10]` "MineheadID" (32), `Research[11]` (32), `Research[15]` (32), `Research[16]` (32), `Research[19]` (32), `Research[20]` "BonusQTY" (32). Hp and Depth Charges are *computed in code*. Status: *new repository*.
  - Position `p` (0–31) is the opponent's place in the fight order. `Research[10][p]` is an id; the name is `Research[11][id]`. Ordinal, title, bonus text and bonus amount are indexed by `p` directly: `Research[15][p]`, `Research[16][p]`, `Research[19][p]`, `Research[20][p]` (rule `"BonusQTY"`: `Research[20][t]`, gated on save `Research[7][4] > t`).
  - Hp: rule `"MaxHP_Opp"`: `(5 + 2p + p²) · 1.8^p · 1.85^floor(max(0,p−4)/3) · 4^floor(max(0,p−5)/7) · max(1, serverVar A_MineHP)^max(0,p−9)`. The wiki template hard-codes `1.01` for `A_MineHP`.
  - Depth Charges: rule `"Mines_Opp"`: `round(min(40, max(1, 1 − (min(1,SuperBitType 66) + min(1,CloudBonus 41) + EmporiumBonus 45) + floor(p/3) + floor(p/7) + floor(p/13) + min(1,floor(p/15)) + floor(p/17))))`. The bonus terms depend on the player; the wiki drops them.
- **Evidence:** wiki `order=1|orderText=first|title=the honorable|name=Bronzehead|bonus=1.10x Total Damage and 1.10x Drop Rate!` ↔ `Research[10][0]="20"`, `Research[11][20]="Bronzehead"`, `Research[15][0]="first"`, `Research[16][0]="the_honorable"`, `Research[19][0]="}x_Total_Damage_and_}x_Drop_Rate!_@_(NOTE:All_Bonu…"`, `Research[20][0]="10"`.
- **Rows:** game 32, wiki 32. Positions 23–31 carry `Nothing..._yet...` in `Research[19]`, and the wiki lists them too. Names differ on two rows: the game has `Brainhead` at both id 0 (p 20) and id 6 (p 21), where the wiki writes `Brainhead 2` for p 21. The game has `Mr_Minehead` (p 30), the wiki `Mr Minehead`.
- **Proposed repository:** `MineheadOpponentRepo`, model `MineheadOpponent`, category `Worlds/7`, key `position` (0-based order; the wiki's `order` is position+1).
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| index `p` | position | Count | Minehead (`order` − 1) | 0 |
| `Research[10][p]` | opponent_id | Count | — (join key) | 20 |
| `Research[11][id]` | name | DisplayText | Minehead / Introduction (`name`) | Bronzehead |
| `Research[15][p]` | ordinal | DisplayText | Introduction (`orderText`) | first |
| `Research[16][p]` | title | DisplayText | Introduction (`title`) | the_honorable |
| `Research[19][p]` | bonus | DisplayText | Bonus (marks filled from `bonus_amount`) | }x_Total_Damage_and_}x_Drop_Rate!… |
| `Research[20][p]` | bonus_amount | Numeric | Bonus (the number) | 10 |

- **Unlabelled:**
  - `Research[12][id]`: 32 entries, samples `0`, `1`, `2` (values 0–4). It indexes `Research[13]` (image scale: `200`, `170`, `100`), `Research[14]` (`3,-3`, `-6,-8`, `-21,-26`) and `Research[21]` (`38,0`, `28,-2`, `15,-20`) when the head image is drawn.
  - `Research[17][id]`: 32 entries, samples `0`, `2`, `5`. It indexes `Research[18]` (colour triples split on `;`, e.g. `255,236,223;228,176,146;96,64,52`) and `Research[22]` (four colours), which colour the name letters and the head image.
- **Display order:** position `p` is the fight order; `Research[10]` maps position to id.

#### coral reef levels
- **Wiki tables:** `Coral Reef #2 "Corals"` — 12 rows, Level, Upgrade Unlocked (Pillar Coral). `Coral Reef #3 "Corals"` — 10 rows, Level, Upgrade (Anemone Coral).
- **Source (table 2):** `CustomLists.NinjaUpg` rows 17–28 (`NinjaUpg.json`, 29 rows). Status: *already read by `NinjaUpgradeRepo` (the unlock level is not modelled)*. Row `r` ≥ 17 becomes selectable when save `Spelunk[13][3]` (the level of `CoralReef` row 3, Pillar) `> r − 17`, so its level is `r − 16`. This is computed in code, in the Ninja Knowledge click handler that reads `NinjaUpg[r][10]`/`[11]`.
- **Source (table 3):** `CustomLists.Spelunky[20]` (11 entries) with `CustomLists.Spelunky[21]` (11 entries), both named "LoreEpiBon" (`Spelunky.json`, 43 entries). Status: *new repository*. The table is shared with *tome bonuses*.
- **Evidence:** table 2: `1 | Strange Symbols` ↔ `NinjaUpg[17] = ['0','0','0','0','Strange_Symbols','2','Symbols_now_drop_from_any_floor…', …]`. Table 3: `1 | x Bones` ↔ `Spelunky[20][0]="}x_Bones"`, `Spelunky[21][0]="420|7000"`.
- **Rows:** table 2: game 12 (`NinjaUpg[17..28]`), wiki 12. The wiki writes `True Batteering` for `True_Battering`. Table 3: game 10 plus `filler` at [10] (whose `Spelunky[21][10]="500|5000"`), wiki 10.
- **Proposed repository (table 3):** `TomeEpilogueBonusRepo`, model `TomeEpilogueBonus`, `Worlds/7`, key `index` (level = index + 1).
- **Columns (table 3):**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| index | index | Count | Level (index + 1) | 0 |
| `Spelunky[20][i]` | bonus | DisplayText | Upgrade | }x_Bones |
| `Spelunky[21][i]` split `|` [0] | bonus_max | Numeric | — | 420 |
| `Spelunky[21][i]` split `|` [1] | tome_score_threshold | Numeric | — | 7000 |

  Rule `"LoreEpiBon"`: for `i < Spelunk[13][2]` (the level of Anemone, `CoralReef` row 2), with `x = floor(max(0, tomeScore − [1]) / 100)`, value = `(1 + (GrimoireUpgBonus 17 + TROLL_SET)/100) · [0] · x^0.7 / (25 + x^0.7)`. Tome score is `ActorEvents_229._GenInfo[84]`. `[0]` is therefore the asymptotic maximum and `[1]` the score subtracted, so the two field names follow the formula.
- **Unlabelled:** none.
- **Display order:** index order; entry `i` shows once `Spelunk[13][2] > i`.

#### coral reef fish
- **Wiki tables:** `Coral Reef #0 "Fish"` — 4 rows, Fish, Coral Unlocked, Location, POW Required.
- **Source:** `CustomLists.Spelunky[19]` (10 entries, each one comma-separated string), `Spelunky.json`. Status: *new repository*. The coral name is *not in the game's data*: the bundle draws corals only as images (`ReefBG*.png`, `Reef?0.png`). Fish `e` unlocks coral `e`: `CoralReef[r]` is drawn only when save `Spelunk[12][r] == 1`, and the rescue sets `Spelunk[12][e] = 1`.
- **Evidence:** `Brain Coral | Refraction Bend | 5K` ↔ `Spelunky[19][0] = "241,614,301,5,3,4,0"` (map 301 = `MapDispName[301] "Refraction_Bend"`, 5·10³). `CoralReef[0]` is `Every_day_you_play,_your_Grind_Time_bubble_gets_+{_LVs` (Brain). Also `[2]="826,732,305,4,7,0,0"` → Balloon Bay, 40M (Anemone = `CoralReef[2]`), `[3]="1147,454,303,9,5,3,7"` → Seaweed Street, 900K (Pillar = `CoralReef[3]`), `[4]="450,318,311,8,11,3,0"` → Coralcave Outskirts, 800B (Paragorgia = `CoralReef[4]`).
- **Rows:** game 4 real, and 6 with map `999` (`[1]`, `[5]`–`[9]`, all `500,500,999,…`, matching the `Orange...`/`Blue...` placeholder rows of `CoralReef`). Wiki 4. The wiki orders its rows Brain, Pillar, Anemone, Paragoria; the game orders them 0, 2, 3, 4 = Brain, Anemone, Pillar, Paragorgia. The wiki spells `Paragoria`.
- **Proposed repository:** `CoralReefFishRepo`, model `CoralReefFish`, `Worlds/7`, key `index` (= `CoralReef` row it unlocks).
- **Columns** (split on `,`):

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| 0 | cage_x | Count | — | 241 |
| 1 | cage_y | Count | — | 614 |
| 2 | map_id | Count | Location (via `MapDispName`) | 301 |
| 3 | pow_mantissa | Numeric | POW Required (`[3]·10^[4]`) | 5 |
| 4 | pow_exponent | Count | POW Required | 3 |
| 5 | fish_offset_x | Numeric | — | 4 |
| 6 | fish_offset_y | Numeric | — | 0 |

  The bundle creates the cage actor at `([0],[1])` on map `[2]`, passes `[3]·10^[4]` to it, and creates the fish actor at `([0]+[5], [6]+[1]−25)`. Only the product `[3]·10^[4]` is named, by matching the wiki column; the bundle's own use of it (`DummyNumber2` handed to the `FishCage` actor) does not name it.
- **Unlabelled:** none beyond the note above.
- **Display order:** index.

#### Coral Kid upgrades
- **Wiki tables:** `Coral Kid #0` — 6 rows, Upgrade #, Effect, Unlocked at, Upgrade cost.
- **Source:** `CustomLists.Spelunky[25]` (6 entries, `Spelunky.json`) for the text. Cost, unlock threshold and bonus are *computed in code*. Status: *new repository* for the text.
  - Cost: rule `"CoralKidUpgCost"`: `1e7 · 6^t · (t==1 ? 1.25 : 1.1)^lvl`, where `lvl = OptionsListAccount[427+t]`.
  - Unlocked at: literal `"0,600,900,1250,1700,2200"` (`_GenINFO[118]` of the Coral Kid menu), compared with `_GenINFO[119]`, which the menu prints as "You current Total Lv".
  - Bonus: rule `"CoralKidUpgBonus"`, per `t`: `10·lvl`; `round(2·lvl)`; `lvl/(25+lvl)·20`; `round(lvl)`; `round(2·lvl)`; `lvl/(40+lvl)·…` (the last is truncated in this read).
  - Opening the menu costs `2e7` Divinity PTS (`OptionsListAccount[426]` gate; drawn with `NotateNumber(2e7)`).
- **Evidence:** `2 | The Max Level of the "Blessing" upgrade for each Divinity is +2 (per level)… | | Base: 60000000 Increment: 1.25x` ↔ `Spelunky[25][1]="The_Max_Level_of_the_''Blessing''_upgrade_for_each_@_Divinity_is_+{_levels_higher!"`, cost `1e7·6^1 = 6e7`, factor `1.25` at `t==1`.
- **Rows:** game 6, wiki 6. For row 2 the wiki's "Unlocked at" is empty where the literal gives 600. Its row 1 reads "20000000 Divinity PTS (10% chance)", which is the menu-opening cost, not an upgrade threshold.
- **Proposed repository:** `CoralKidUpgradeRepo`, model `CoralKidUpgrade`, `Worlds/7`, key `index`.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| index | index | Count | Upgrade # (index + 1) | 1 |
| `Spelunky[25][i]` | description | DisplayText | Effect | The_Max_Level_of_the_''Blessing''… |

  Cost base (`1e7·6^i`), cost growth (`1.25` / `1.1`) and unlock level (literal list) are code values. They are listed here for the maintainer to decide whether a repository carries them.
- **Unlabelled:** none in the list.
- **Display order:** index; entry `s` is shown when `s==0` or the total level ≥ literal[s].

#### Dancing Coral upgrades
- **Wiki tables:** `Dancing Coral #0 "Upgrades"` — 6 rows, Coral Type, Cost, Bonus.
- **Source:** `CustomLists.Spelunky[22]` "DancingCoralCOST" (9), `[23]` (9), `[24]` "DancingCoralBonus" (9), `Spelunky.json`. Status: *new repository*. The shrine name comes from `CustomLists.TowerInfo[18+s][0]` (read by `BuildingRepo`). The coral currency name is the code literal `"Reef_Coral;Vibrant_Coral;Glowing_Coral;Char_Coral;Neon_Coral;Aegean_Coral;Gilded_Coral;Twisted_Coral;Eternal_Coral;"`; entries 1–5 match item display names `Coral1`–`Coral5`. The bonus line is `"+100_Max_LV_for" + TowerInfo[18+s][0]`, followed by `Spelunky[23][s]`.
  - Cost: rule `"DancingCoralCOST"`: `Spelunky[22][t] / (1 + (10·L + 1.05^L)/100)`, `L = Spelunk[4][7]`; the buy button shows `ceil(...)`.
  - Bonus: rule `"DancingCoralBonus"`: `Spelunky[24][t] · max(0, TowerInfo(save)[18+t] − 200)`.
- **Evidence:** `Glowing Coral | 248 | +100 Max LV for Crystal Shrine +3% Spelunking Amber gain per Crystal Shrine LV above Lv.200` ↔ `Spelunky[22][2]="250"` (250/1.01 = 247.5 → ceil 248), `Spelunky[23][2]="+{%_Spelunking_Amber_gain"`, `Spelunky[24][2]="3"`, `TowerInfo[20][0]="Crystal_Shrine"`.
- **Rows:** game 9, wiki 6. Entries 6–8 have `Spelunky[23]="+{%_who_knows"`, `Spelunky[24]="1"` and costs `500000`, `10000000`, `250000000`; the wiki lacks them. The wiki's costs are the game's divided by 1.01 and rounded up, i.e. the cost at `L = 0`, not the listed base.
- **Proposed repository:** `DancingCoralRepo`, model `DancingCoral`, `Worlds/7`, key `index`.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| index | index | Count | Coral Type (via the code literal) | 2 |
| `Spelunky[22][i]` | cost | Numeric | Cost (÷1.01, ceil) | 250 |
| `Spelunky[23][i]` | bonus | DisplayText | Bonus (second line) | +{%_Spelunking_Amber_gain |
| `Spelunky[24][i]` | bonus_per_level | Numeric | Bonus (the number) | 3 |
| `TowerInfo[18+i][0]` | shrine | DisplayText | Bonus (shrine name) | Crystal_Shrine |

- **Unlabelled:** none.
- **Display order:** index; purchased in order, `Spelunk[4][6]` = number bought.

#### clamworks
- **Wiki tables:** `The Clamworks #1 "Upgrades"` — 9 rows, Upgrade, Effect. `The Clamworks #2 "Bonuses from the Clamworks"` — 9 rows, Level, Effect.
- **Source:** table 1: `CustomLists.Spelunky[27]` (9), `[28]` "ClamBonuses" (9), `[29]` "Clam_Cost" (9). Table 2: `CustomLists.Spelunky[30]` (9). All from `Spelunky.json`. Status: *new repository*. The upgrade names (`Pearl Value`, `Clam Comrades`, …) are *not in the game's data*: no list and no bundle literal holds them.
  - Rule `"ClamBonuses"`: `Spelunky[28][t] · OptionsListAccount[455+t]`; for `t==3` it is also multiplied by `MultiKillTOTAL/1000`.
  - Rule `"Clam_Cost"`: `t==9` is the promotion cost `1e5·10^OptionsListAccount[464]`; for others, `Spelunky[29][t]^lvl` is the growth base, with discounts from ClamBonuses 4 and 8.
  - Table 2: entry `i` is drawn when `OptionsListAccount[464] > i` (Worker Class level); `}` is replaced by `round(100·(1+5·(OLA[464]−8)/100))/100`.
- **Evidence:** table 1: `Lucky Day | Pearls have +x % change to be worth 10x when picked up` ↔ `Spelunky[27][2]="Pearls_have_a_$%_chance_to_be_worth_10x_when_picked_up!"`, `Spelunky[28][2]="3"`, `Spelunky[29][2]="1.50"`. Table 2: `3 | +10 LV/Day for Kattlekruk bubbles` ↔ `Spelunky[30][2]="+10_LV/day_for_Kattlekruk_bubbles"`.
- **Rows:** table 1: game 9, wiki 9. Table 2: game 9, wiki 9.
- **Proposed repository:** `ClamworksUpgradeRepo` / model `ClamworksUpgrade` (table 1) and `ClamworksPromotionRepo` / model `ClamworksPromotion` (table 2). Category `Worlds/7`, key `index`.
- **Columns (table 1):**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| index | index | Count | — | 2 |
| `Spelunky[27][i]` | description | DisplayText | Effect | Pearls_have_a_$%_chance… |
| `Spelunky[28][i]` | bonus_per_level | Numeric | — | 3 |
| `Spelunky[29][i]` | cost_growth | Numeric | — | 1.50 |

- **Columns (table 2):**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| index | index | Count | Level (index + 1) | 2 |
| `Spelunky[30][i]` | bonus | DisplayText | Effect | +10_LV/day_for_Kattlekruk_bubbles |

- **Unlabelled:** none.
- **Display order:** index.

#### gallery
- **Wiki tables:** `The Gallery #1 "Trophies"` — 5 rows, Slot Type Name, Slot Tier, Trophy Effect. `#2 "Trophies"` — 3 rows, Name, Catagory, Description (slot sources). `#3 "Trophies"` — 3 rows, same columns (tier sources). `#4 "Nametags"` — 6 rows, # Deposited, Bonus Multi.
- **Source:** tables 1 and 4 are *computed in code*. Tables 2 and 3 are *not in the game's data* as tables: they are the wiki's own index of other entities.
  - Table 1: rule `"InitializeTrophyBonuses"` sets the slot multiplier to `.3` by default. For slots `≥ 48` it uses `2.5` if `PodiumsOwned_Lv4 > slot−48`, `2` for `_Lv3`, `1.5` for `_Lv2`, else `1`. The grade names `Featured`, `Masterpiece`, `World_Class` appear in the Deathskull artifact text literal (`"Gives_+2_Gallery_Slots_and_makes_1_of_them_Featured_grade! …"`); `NinjaInfo[39][58]` says `Turns_a_Gallery_Slot_in_World_7_to_Grade_4`.
  - Table 4: rule `"InitializeNametagBonuses"`: literal `"1,1.6,2,2.3,2.5"` indexed by `min(4, count−1)`, applied when `count ≥ 1` (save `Spelunk[17]`).
  - Table 2 rows come from `ArtifactInfo[33]` (Deathskull; `ArtifactRepo`), `MTXinfo[2][5][0]` (Gallery Showcases), and `Spelunky[14][5]` "TunnelLoreBonus" (`TunnelRepo`), whose boss is `SpelunkRocks[5][11][0]="Esquire_Skuumbus"`.
  - Table 3 rows come from `LegendTalents[9]` (`Superb_Gallerium`; `LegendTalentRepo`), `MTXinfo`, and `ArtifactInfo[33]`.
- **Evidence:** table 4: `2 | 160%` ↔ literal `"1,1.6,2,2.3,2.5"`[1]. Table 1: `Tier 0 | 30%` ↔ `GalleryDN2=.3`. Table 2: `Esquire Skuumbus | Spelunking | +30 Max LV for Cooking Meals! +1 Super Talent PTS! +2 Gallery Slots!` ↔ `Spelunky[14][5]="+30_Max_LV_for_Cooking_Meals!_@_+1_Super_Talent_PTS!_@_+2_Gallery_Slots!"`.
- **Rows:** table 1: game 5 multipliers (.3, 1, 1.5, 2, 2.5), wiki 5. The wiki names tier 4 `n/a`; the game text calls it `World_Class` / `Grade_4`. Table 4: game 5 values plus the implicit 0 at count 0, wiki 6. Tables 2 and 3 have no game list to compare against. `CompanionDB[28][10]` ("…{2_Worldclass_Showcase_Slots_in_Gallery") and `ArtifactInfo[33]` grades 5/7/9/11/13 are further sources the wiki does not list.
- **Proposed repository:** none for tables 2–3, which derive from `ArtifactRepo`, `LegendTalentRepo`, `TunnelRepo` and the gem shop. Tables 1 and 4 hold code constants: `GallerySlotGradeRepo` / `NametagDepositRepo` only if the bot is to carry code literals (category `Worlds/7`).
- **Columns:** not applicable (no list).
- **Unlabelled:** none.
- **Display order:** —

#### posty notes
- **Wiki tables:** `Research #3 "Posty Notes"` — 14 rows, Posty Note, Description, Level unlocked.
- **Source:** `CustomLists.Research[6]` (14 entries) for the text, with `CustomLists.Research[2]` (14 entries, one comma string each) for placement (`Research.json`). Status: *new repository*. Level unlocked is *computed in code*: rule `"PostyNotesOwned"` = `min(14, floor(ResearchLv/10))`, where ResearchLv = save `Lv0[20]`, so note `i` unlocks at `10·(i+1)`. The note image is `ResPosty<i>.png`, and the heading drawn is `"Posty_Note_福"+(i+1)`.
- **Evidence:** `| Adds a new shape to your Research Grid, which boosts the bonuses of all squares it touches! || 20` ↔ `Research[6][1]="Adds_a_new_shape_to_your_Research_Grid,_which_boosts_the_bonuses_of_all_squares_it_touches!"`, `10·(1+1)=20`.
- **Rows:** game 14, wiki 14.
- **Proposed repository:** `PostyNoteRepo`, model `PostyNote`, `Worlds/7`, key `index`.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| index | index | Count | Posty Note (image `ResPosty<i>`) | 1 |
| `Research[6][i]` | description | DisplayText | Description | Adds_a_new_shape_to_your_Research_Grid… |
| `Research[2][i]` split `,` [0] | start_x | Numeric | — | 60 |
| `Research[2][i]` split `,` [1] | start_y | Numeric | — | -129 |
| `Research[2][i]` split `,` [3] | x | Numeric | — | 125 |
| `Research[2][i]` split `,` [4] | y | Numeric | — | 69 |

  `[0]`,`[1]` are the image's attach position; `[3]`,`[4]` are the `moveImageTo` target.
- **Unlabelled:** `Research[2][i]` split `,` [2]: samples `-10`, `13`, `3`. It appears in the same block as a `set_rotation(-14·…)` call, but which field that call reads is not confirmed in this read.
- **Display order:** index.

#### research shapes
- **Wiki tables:** `Research #4 "Shapes"` — 10 rows, Image, Shape, Effect.
- **Source:** `CustomLists.Research[3]` (10), `[4]` (10), `[5]` "Grid_Bonus" (10); geometry in `[0]` (10) and `[1]` (10). All `Research.json`. Status: *new repository*. Rule `"Grid_Bonus"`: a square's bonus is multiplied by `1 + Research[5][shape]/100`.
- **Evidence:** `Green Microsquare | Multiplies highlighted bonuses by 1.50` ↔ `Research[3][2]="Green_Microsquare"`, `Research[4][2]="Multiplies_highlighted_bonuses_by_}x"`, `Research[5][2]="50"`.
- **Rows:** game 10, wiki 10. Disagreement: for `Cyan_Hexagon` (3) and `Maroon_Triangle` (6) the game text is `+{%_Research_EXP_per_highlighted_bonus`, while the wiki writes "Multiplies highlighted bonuses by 1.20 / 1.25".
- **Proposed repository:** `ResearchShapeRepo`, model `ResearchShape`, `Worlds/7`, key `name`.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| index | index | Count | Image (`ResShape<i>.png`) | 2 |
| `Research[3][i]` | name | DisplayText | Shape | Green_Microsquare |
| `Research[4][i]` | description | DisplayText | Effect | Multiplies_highlighted_bonuses_by_}x |
| `Research[5][i]` | bonus | Numeric | Effect (1 + v/100) | 50 |
| `Research[0][i]` | vertices | str | — | 1,1;31,1;31,31;1,31 |
| `Research[1][i]` | size | str | — | 33,33 |

  `Research[0]` is a `;`-separated list of `x,y` vertices and `Research[1]` is `w,h`, halved for the rotation centre (rule `Grid_ShapeVertices`).
- **Unlabelled:** none.
- **Display order:** index; count owned is rule `"ShapesOwned"` (max 10).

#### tome bonuses
- **Wiki tables:** `The Tome #0 "Tome Bonuses"` — 23 rows (5 base, 6 bubbles and 10 epilogue, plus 2 section headers), Bonus, Effect, Source.
- **Source:** three sources, plus code.
  - Base rows: `CustomLists.NinjaInfo[33]` (6 labels, `NinjaInfo.json`). Status: *new repository*. Values are *computed in code* by rule `"TomeBonus"`, `t`=0–7:
    - `t0` = `10·floor(score/100)^0.7`.
    - `t1` (unlocked by `OptionsListAccount[196]`) = `4·floor(max(0,score−4000)/100)^0.7`.
    - `t2` (`OLA[197]`) = `2·floor(max(0,score−8000)/100)^0.7`.
    - `t3`–`t5` = bubbles `W8`, `A9`, `M9`.
    - `t6` (EventShopOwned 0, Golden Tome) = `4·floor(score/1000)^0.4`.
    - `t7` (EventShopOwned 27, Singed Tome) = `3·floor(score/1000)^0.3`.
    - All are multiplied by `(1+(GrimoireUpgBonus 17 + TROLL_SET)/100)`.
    - The screen (`_event_Tome2`) draws `NinjaInfo[33][i]` for `i<6`. Golden/Singed reuse labels 0 and 2 with `+`→``, `%`→`x`.
  - Bubble rows: `CustomLists.AlchemyDescription[0][27]`, `[1][28]`, `[2][28]` (Tome Strength/Agility/Wisdom) and `[0][29]`, `[1][29]`, `[2][29]` (Crop/Stealth/Essence chapters). *Already read by `BubbleRepo`*.
  - Epilogue rows: `CustomLists.Spelunky[20]`/`[21]`, shared with *coral reef levels* (see there).
- **Evidence:** `Red Tome Pages | +% Drop rarity for every 100 Tome Completion Points over 4000` ↔ `NinjaInfo[33][2]="+{%_Drop_Rate"`. Rule `TomeBonus t2`: `2·floor(max(0, score−8e3)/100)^0.7` — the game threshold is **8000**, where the wiki says 4000.
- **Rows:** base: game 6 labels (DMG, Skill_Eff, Drop_Rate, STR, AGI, WIS) + 2 multiplier variants; wiki 5 base rows (Purple, Blue, Red pages, Golden, Singed) — STR/AGI/WIS labels of `NinjaInfo[33][3..5]` appear on the wiki as the bubble rows instead. Bubbles: 6/6. Epilogue: 10/10.
- **Proposed repository:** `TomeBonusRepo`, model `TomeBonus`, category `Misc` (beside `TomeRepo`), key `index`, reading `NinjaInfo[33]`.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| index | index | Count | — | 2 |
| `NinjaInfo[33][i]` | bonus | DisplayText | Effect | +{%_Drop_Rate |

- **Unlabelled:** none.
- **Display order:** index; each shown when `ActorEvents_229._GenInfo[81][i] == 1`.

#### megafish
- **Wiki tables:** `Poppy the Kangaroo Mouse's Fish Pond #3 "Megafish"` — 12 rows, Megafish, Description.
- **Source:** *computed in code* — two string literals pushed onto `_GenINFO` of the Poppy behaviour's initialiser (`_event_13`, near offset 12284481): names `"Squid,Sequin,Nautilus,Koi,Angler,Leech,Aquaray,Jettison,Shoal,Eel,Marlin,Eclectic"` (split `,`) and descriptions `"Unlocks_the_first_3_upgrades_in_the_Tar_Pit,_visit_through_top_left_corner|…|Poppy's_bonuses_are_now_{x_higher_than_they_were_at_first"` (split `|`, 12 parts). There is no CustomLists entry. Effects are read by rule `"RooMegafeather"` with index `t`.
- **Evidence:** `Sequin Megafish | Boosts all of Poppy's Bonuses by 1.5x their base amount` ↔ names[1] `Sequin`, descriptions[1] `Boosts_all_of_Poppy's_Bonuses_by_1.5x_their_base_amount`.
- **Rows:** game 12, wiki 12. The wiki appends " Megafish" to each name.
- **Proposed repository:** none from sections. If the bot is to carry it: `MegafishRepo`, model `Megafish`, `Worlds/7`, key `name`, which would need a bundle-literal reader.
- **Columns:** name (DisplayText, Megafish), description (DisplayText, Description).
- **Unlabelled:** none.
- **Display order:** literal order.

#### megafeathers
- **Wiki tables:** `Orion the Great Horned Owl's Feather Enterprise #2 "Megafeathers"` — 10 rows, Image, Name, Description.
- **Source:** *computed in code* — literals in the Orion behaviour's initialiser (`_event_13`, near offset 12282694): names `"Maple,Amethyst,Frostraven,Phoenix,Obsidian,Evergreen,Pristine,Lavathian,Midas,Fractal"` and 10 `|`-separated descriptions. Effects are read by rule `"OwlMegafeather"`. Shares its form with *megafish*.
- **Evidence:** `Frostraven Megafeather | All upgrades cost 1% less feathers per LV of Feather Generation.` ↔ names[2] `Frostraven`, descriptions[2] `All_upgrades_cost_1%_less_feathers_per_LV_of_Feather_Generation.`
- **Rows:** game 10, wiki 10.
- **Proposed repository:** as for megafish: `MegafeatherRepo`, model `Megafeather`, `Worlds/7`, key `name` (bundle-literal reader).
- **Columns:** name, description (DisplayText).
- **Unlabelled:** none.
- **Display order:** literal order.

#### Bubba gifts
- **Wiki tables:** `Bubba the Chonky Seal's Arctic Market of Meats #1 "Gifts"` — 6 rows, Gift, Description.
- **Source:** `CustomLists.Spelunky[39]` (6), `[40]` (6), `[41]` "GiftPassiveBonus" (6), `Spelunky.json`. Status: *new repository*. `BubbaUpgradeRepo` reads `BubbaUpg`, which does not hold these. Rule `"GiftPassiveBonus"`: `Spelunky[41][t] · min(5, 1 + TotUpgBonus 17/100)`, active when the gift is selected (save `Bubba[0][2]` or `[0][3]` == t+1).
- **Evidence:** `Beach Ball | +50% extra happiness for Bubba from all sources Gives +200 happiness instantly when triggered` ↔ `Spelunky[39][1]="Beach_Ball"`, `Spelunky[40][1]="+{%_extra_happiness_for_Bubba_from_all_sources_@_貴貯_@_Gives_+200_happiness_instantly_when_triggered"`, `Spelunky[41][1]="50"`.
- **Rows:** game 6, wiki 6.
- **Proposed repository:** `BubbaGiftRepo`, model `BubbaGift`, `Worlds/7`, key `name`.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| `Spelunky[39][i]` | name | DisplayText | Gift | Beach_Ball |
| `Spelunky[40][i]` | description | DisplayText | Description (split on `@_貴貯_@`: passive, then trigger) | +{%_extra_happiness… |
| `Spelunky[41][i]` | bonus | Numeric | Description (the `{`/`}` value) | 50 |

- **Unlabelled:** none.
- **Display order:** index.

#### Bubba bonuses
- **Wiki tables:** `Bubba the Chonky Seal's… #2 "Bonuses from Bubba"` — 7 rows, Image, Bonus per Level.
- **Source:** `CustomLists.Spelunky[32]` (8) and `[33]` "Bubbastuff" (8), `Spelunky.json`. Status: *new repository*. Rule `"BubbaRoG_Bonuses"` (t = 1–7): `(1 + Bubba_RoG_all/100)·(1+Companions 51)·Spelunky[33][t]·ceil((Bubba[1][3] − (t−1))/7)`. The Bubba Boon level cycles over the 7 bonuses.
- **Evidence:** `+5% Critter Gain` ↔ `Spelunky[32][2]="+{%_Critter_Gain"`, `Spelunky[33][2]="5"`.
- **Rows:** game 8, wiki 7. Entry 0 (`{/minute`, `1`) is the meat-slice rate readout (rule `MeatsliceRate`), not a bonus; the wiki omits it.
- **Proposed repository:** `BubbaBonusRepo`, model `BubbaBonus`, `Worlds/7`, key `index` (1–7).
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| index | index | Count | Image (`Bubba Bonus <i>`) | 2 |
| `Spelunky[32][i]` | bonus | DisplayText | Bonus per Level (text) | +{%_Critter_Gain |
| `Spelunky[33][i]` | bonus_per_level | Numeric | Bonus per Level (number) | 5 |

- **Unlabelled:** none.
- **Display order:** index.

#### Orion bonuses
- **Wiki tables:** `Orion the Great Horned Owl's Feather Enterprise #1 "Bonuses of Orion"` — 6 rows, Image, Stat Bonus per Upgrade.
- **Source:** `CustomLists.Owlz` rows 1–6, column 4 (`Owlz.json`, 29 rows). Status: *already read by `OrionUpgradeRepo`*: column 4 is modelled as `OwlUpgrade.bonus`. The per-level amounts are *computed in code*: rule `"OwlBonuses"` uses coefficients `5, 10, 2, 4, 1, 2` for bonus 0–5, times `ceil((OptionsListAccount[255] − k)/6)` and the Megafeather/LegendPTS/Companion multipliers.
  - Column 4 is not a property of the upgrade in the same row. The side panel draws `Owlz[i][4]` for `i = 0..7`: `i=0` shows the feather rate, `i=1..6` shows `OwlBonuses(i−1)`, and `i=7` shows an `OptionsListAccount` value. This panel is where the wiki table comes from.
- **Evidence:** `+10 Base Damage` ↔ `Owlz[2][4]="+{_Base_DMG"`; rule `OwlBonus[1]=10·…·ceil((OLA[255]−1)/6)`.
- **Rows:** game 6 (`Owlz[1..6][4]`), wiki 6.
- **Proposed repository:** extend `OrionUpgradeRepo`, or add `OrionBonusRepo` / model `OrionBonus`, `Worlds/7`, key `index`. Fields: `bonus` (DisplayText, `Owlz[i+1][4]`) and `bonus_per_level` (Numeric, code constant).
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| `Owlz[i+1][4]` | bonus | DisplayText | Stat Bonus per Upgrade | +{_Base_DMG |

- **Unlabelled:** `Owlz[7][4]` = `{`, drawn with an `OptionsListAccount` value (index truncated in this read).
- **Display order:** row order; the bonus cycle is `k = (level−1) mod 6`.

#### Poppy bonuses
- **Wiki tables:** `Poppy the Kangaroo Mouse's Fish Pond #2 "Bonuses from Poppy"` — 7 rows, Image, Bonus per Level.
- **Source:** `CustomLists.Owlz` rows 10–16, column 4. Status: *already read by `PoppyUpgradeRepo`* (column 4 modelled as `OwlUpgrade.bonus`). Per-level amounts are *computed in code*: rule `"RooBonuses"` uses coefficients `3, 3, 5, 2, 2, .5, 3` for bonus 0–6, times `ceil((OptionsListAccount[271] − k)/7)`. The panel draws `Owlz[9+n][4]` for `n = 0..7` (`n=0` is the fish rate `{/minute`).
- **Evidence:** `+0.5% AFK Gains` ↔ `Owlz[15][4]="+{%_AFK_Gains"`, `RooBonus[5]=.5·…`.
- **Rows:** game 7 (`Owlz[10..16][4]`), wiki 7.
- **Proposed repository:** extend `PoppyUpgradeRepo`, or add `PoppyBonusRepo` / model `PoppyBonus`, `Worlds/7`, key `index`.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| `Owlz[i+10][4]` | bonus | DisplayText | Bonus per Level | +{%_AFK_Gains |

- **Unlabelled:** `Owlz[21..24][4]`: samples `+{%_Accuracy`, `+{%_Total_DMG`, `+{%_AFK_Gains` (and `+{%_Cash`). The Poppy panel loop (`n < 8`, rows 9–16) does not draw these; no other read was found.
- **Display order:** row order.

#### VIP library
- **Wiki tables:** `Talent Book Library #0 "VIP Bookshelf"` — 7 rows, Talent, VIP Membership % Required.
- **Source:** `CustomLists.RANDOlist[57]` (8 entries, `RANDOlist.json`). Status: *already read by `RandoListRepo`* as the generic element list `vip_membership_star_talent` (index 57); no model pairs threshold and talent. The talent is `CustomLists.TalentOrder[641+i]` (read by `TalentTreeRepo`), named through `TalentIconNames`. Rule `"VIPlibbooksowned"`: count of `i < min(7, len)` with `VIPmembership ≥ RANDOlist[57][i]`; the book icon is `UISkillIcon<641+i>.png`.
- **Evidence:** `Coins For Charon | 30%` ↔ `RANDOlist[57][2]="30"`, `TalentOrder[643]=643`, `TalentIconNames[643]="COINS_FOR_CHARON"`.
- **Rows:** game 7, plus sentinel `999999` at [7]; wiki 7.
- **Proposed repository:** `VipBookRepo`, model `VipBook`, category `Misc`, key `talent`.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| index | index | Count | — | 2 |
| `TalentOrder[641+i]` | talent_id | Count | Talent (via `TalentIconNames`) | 643 |
| `RANDOlist[57][i]` | membership_required | Numeric | VIP Membership % Required | 30 |

- **Unlabelled:** none.
- **Display order:** index.

#### island expeditions
- **Wiki tables:** `Island Expeditions #0` — 6 rows, Icon, Island, Description. `#1 "Islands Unlock Cost Based On How Many Islands Been Unlocked Before"` — 6 rows, Island, Base, 1–5. `#2 "Possible Shimmer Island Challenges"` — 22 rows, Challenge, Required For 10 Shimmers, For Max. 40 Shimmers. `#3` — 10 `Sources/datarow` rows.
- **Source:** *computed in code* — literals and expressions in the World 2 island behaviour (initialiser of the behaviour that defines `_customEvent_IslandStuff`). There is no CustomLists entry; `IslandInfo`/`IslandInfobox` are the Sailing islands.
  - Table 0: `_GenINFO[7]` = descriptions `["Trade_garbage_that_washs_up_each_day_for_items", "Guaranteed_Random_Event_once_a_week", "Fight_daily_giant_crystal_mobs_that_drop_candy", "Catch_legendary_fish_for_crafting_World_6_equips", "Do_Weekly_Challenges_for_Shimmer_Upgrades", "Dump_your_time_candy_here_for..._nothing...?"]`. `_GenINFO[8]` = names `TRASH, RANDO, CRYSTAL, SEASALT, SHIMMER, FRACTAL`, each drawn followed by `"ISLAND"`.
  - Table 1: `_customEvent_IslandStuff` trigger `"r"` sets `_GenINFO[6]` = `[10,12,15,50,25,70] + D`, where `D = 0/15/45/100/200/500` for 0–5 islands already unlocked (save `OptionsListAccount[169]`; paid from `OLA[162]`). The initialiser's `[4,12,20,28,40,52] + 0/8/32/80/200/500` is overwritten by trigger `"r"` before display.
  - Table 2: `_GenINFO[19]` = 22 challenge sentences and `_GenINFO[20]` = 22 thresholds (`5e4, 15e3, 15e3, 15e3, 15e3, 14, 18, 18, 20, 5e6, 2e4, 500, 250, 25, 15e5, 15e5, 240, 12, 11, 9, 10, 600`). Shimmers = `ceil(10·min(4, (score/threshold)^0.5))`, so the maximum of 40 is reached at `16 × threshold`.
  - Table 3: Trash Island shop click handler: `t0 DropSomething("StampB47")`, `t1 "StampB32"`, `t2 "StampA38"`, `t3 "StampA39"`, `t7 "TalentBook1"`, `t8 "EquipmentNametag6b"`; costs `_GenINFO[2]`. Fractal Island bonus literal [0] = `"1_in_100000_chance_for_Trophy_per_hr_of_Nothing_AFK"` (Trophy18 `Master_of_Nothing`), with thresholds `_GenINFO[25]` = `24, 200, 750, 2500, 1e4, 2e4, 4e4, 6e4`. The Seasalt Island fish drops (Icefish `Fish9`, Caulifish `Fish12`, Shellfish, Jumbo Shrimp) were *not located* in this sweep (searched `DropSomething("Fish…")`).
- **Evidence:** table 1: `| 10 | 25 | 55 | 110 | 210 | 510` ↔ `10 + {0,15,45,100,200,500}`. Table 2: `Get as much STR stat as you can. | 15000 STR | 240000 STR` ↔ `"Get_as_much_STR_stat_as_you_can."`, threshold `15e3`, `16·15000 = 240000`. Table 3: `Skelefish Stamp … Trash Island` ↔ `DropSomething("StampB47")` (`StampB47` = `Skelefish_Stamp`).
- **Rows:** table 0: 6/6. Table 1: 6×6/6×6. Table 2: 22/22. Table 3: the Trash shop also sells `TalentBook1` (Special Talent Book) at t7, and t4–t6 are upgrades (OLA 163/165/164), none of which the wiki lists.
- **Proposed repository:** none from sections. If the bot carries code literals: `IslandExpeditionRepo` (island, description, base cost), `ShimmerChallengeRepo` (sentence, threshold), category `Worlds/2`.
- **Columns:** not applicable (no list).
- **Unlabelled:** `_GenINFO[18]` literal `"+{,Base_STR" … "+{%,Skill_Eff"` (7 Shimmer upgrade labels) and `_GenINFO[24]` (8 Fractal bonuses). Neither is on these wiki tables.
- **Display order:** literal order.

#### ballot bonuses
- **Wiki tables:** `Bonus Ballot #0 "Bonuses"` — 34 rows, Image, Buff, Type.
- **Source:** `CustomLists.NinjaInfo[38]` (105 entries = 35 triples, `NinjaInfo.json`). Status: *new repository*: no repository models it, and `ReadoutRepo` only checks its marks. Rule `"VotingBonusz"`: `NinjaInfo[38][1+3t] · VotingBonuszMulti`; the text is `NinjaInfo[38][3t]`. The "Type" column is *not in the game's data* (the wiki's own stacking notes).
- **Evidence:** `Increases STR AGI WIS and LUK for all characters by 15%` ↔ triple 2 `['Increases_STR_AGI_WIS_and_LUK_for_all_characters_by_+{%', '15', '0']`.
- **Rows:** game 35, wiki 34. Triples 0 and 1 are identical (`All_your_characters_deal_}x_more_damage_to_enemies`, `25`, `0`); the wiki lists it once. The wiki's row 1 matches triple 1 (the rule treats `t==1` as the default bonus).
- **Proposed repository:** `BallotBonusRepo`, model `BallotBonus`, category `Worlds/6` (Bonus Ballot) or `Misc`, key `index`, reading triples.
- **Columns** (triple offset):

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| 0 | description | DisplayText | Buff | Increases_STR_AGI_WIS_and_LUK_for_all_characters_by_+{% |
| 1 | bonus | Numeric | Buff (the value) | 15 |

- **Unlabelled:** `NinjaInfo[38][2+3t]`: samples `0`, `3`, `5` (values 0, 3, 4, 5, 6). When `PixelHelperActor[3].ActorEvents_201._GenINFO[58] < value`, the bonus gives 0 and the text gains the suffix `_@杆`.
- **Display order:** index.

#### meritocracy bonuses
- **Wiki tables:** `Multi Meritocracy #0 "Bonuses"` — 27 rows, Image, Buff.
- **Source:** `CustomLists.NinjaInfo[41]` "MeritocBonusz" (84 entries = 28 triples). Status: *new repository*. Rule `"MeritocBonusz"`: `NinjaInfo[41][1+3t] · MeritocBonuszMulti` when `t == OptionsListAccount[453]`.
- **Evidence:** `Multiplies all Gaming Bits gained by 8x` ↔ triple 1 `['Multiplies_all_Gaming_Bits_gained_by_}x', '700', '0']` (1 + 700/100 = 8).
- **Rows:** game 28, wiki 27. Triple 0 (`Multiplies_everything_in_the_game_by_1.00x`, `0`, `0`) is the neutral entry; the wiki omits it.
- **Proposed repository:** `MeritocracyBonusRepo`, model `MeritocracyBonus`, `Worlds/6` or `Misc`, key `index`.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| 0 | description | DisplayText | Buff | Multiplies_all_Gaming_Bits_gained_by_}x |
| 1 | bonus | Numeric | Buff (the value) | 700 |

- **Unlabelled:** `NinjaInfo[41][2+3t]`: samples `0`, `0`, `0` (all 28 are 0). No bundle read of this offset was found (searched `NinjaInfo[41][Math.round(2+`).
- **Display order:** index.

#### equinox bar
- **Wiki tables:** `Equinox #3 "Equinox Bar"` — 10 rows, Upgrade Number, Requirement.
- **Source:** *computed in code* — rule `"BarFillReq"`: `(120 + 40·N) · 1.02^N`, `N = Σ_{n=0..13} Dream[2+n]` (save; total Equinox upgrade levels).
- **Evidence:** `1 | 163` ↔ `(120+40)·1.02 = 163.2`.
- **Rows:** a function, not a list; the wiki shows N = 1–10.
- **Proposed repository:** none (formula). The wiki's own formula text agrees.
- **Columns / Unlabelled / Display order:** —

#### Killroy room upgrades
- **Wiki tables:** `Killroy's Slaughterhouse #2 "Room Upgrades"` — 6 rows, Upgrade, Description.
- **Source:** *not found*. Searched: every CustomLists section (substring, underscores as spaces) for `Second Timer`, `Talent Drops`, `Bonus Skulls`, `Faster Respawn`, `Dungeon Drops`, `Pearl Drops`; the bundle for the same with underscores, for `Sec_Timer`/`_Sec_`, and quoted literals containing `Timer` or `Skull`. The only Killroy rules found are `KillroyRoom` (flag, save `NONdummies[46]`), `KillroyBonuses` (`OptionsListAccount[228–230, 467–469…]` saturating curves, not matched to these rows), `KillroyDMG`, `KillroyXtra`, `KillroyXtra2`. The upgrade names and texts are presumably image-only (the wiki uses `Killroy_Upgrade_<n>.png`), but that is unconfirmed.
- **Evidence / Rows / Columns:** —
- **Proposed repository:** none.

#### sailing chests
- **Wiki tables:** `Sailing #4 "Chests"` — 6 rows, (image), Name, Chance to Get*, Actual float values.
- **Source:** *computed in code* — `_customBlock_AddChest`: `r = randomFloat() / (1 + (CaptBonusCalc(4, captain) + ArtifactBonus 9)/200)`. Then tier = 5 if `r < 1e-8`, 4 if `< 23e-5`, 3 if `< .006`, 2 if `< .04`, 1 if `< .2`, else 0. Chest value is multiplied by `1.85^tier` and artifact odds by `1.4^tier` for tier < 5.
- **Evidence:** wiki `4.3% | 0.05` ↔ game threshold `.04` (tier 2). The wiki's thresholds `1.0, 0.25, 0.05, 0.007, 0.0003, 0.000001` differ from the game's `(1), .2, .04, .006, 2.3e-4, 1e-8`. The base chances in 1.22 are 80%, 16%, 3.4%, 0.577%, 0.02299%, 0.000001%.
- **Rows:** 6 tiers / 6 wiki rows. The chest names are images on the wiki; no name list was searched beyond this function.
- **Proposed repository:** none (code constants).
- **Columns / Unlabelled / Display order:** —

#### ship tiers
- **Wiki tables:** `Sailing #3 "Ships"` — 1 row, Level, 1, 25, 50, 100, 200, 300+.
- **Source:** *computed in code* — rule `"BoatFrame"`: `lvl = Boats[t][3] + Boats[t][5]` (save). Frame 0 if `< 25`, 1 if `< 50`, 2 if `< 100`, 3 if `< 200`, 4 if `< 300`, 5 if `< 400` or `ResearchStuff("Grid_Bonus",105,1) == 0`, else 6.
- **Evidence:** wiki `25` → Tier 2 ↔ `25 > lvl ? 0 : 50 > lvl ? 1 …`.
- **Rows:** game 7 frames, wiki 6. Frame 6 (level ≥ 400, gated by Research grid square 105) is absent from the wiki.
- **Proposed repository:** none (code constants).
- **Columns / Unlabelled / Display order:** —


## Appendix D — Dungeons, dialogue, colosseum, Worlds

Build 1.22. Section files are under `generated/sections/1.22/`; bundle offsets refer to `N_1.22.js`. Wiki text is from the W6 inventory cache (`wt-W6-inventory/generated/cache/w6_inventory/articles.json`).

---

#### dungeon rooms

- **Wiki tables:**
  - `Dungeons/Crypt of Snakenhotep #0 "Set 1 Rooms"`: 22 rows; Img, Room, Pass, Wazam
  - `Dungeons/Crypt of Snakenhotep #1 "Set 2 Rooms"`: 10 rows; Img, Room, Pass, Wazam
  - `Dungeons/Crypt of Snakenhotep #2 "Set 3 Rooms"`: 8 rows; Img, Room, Pass, Wazam
- **Source:** `CustomLists.DungPlatforms` (`DungPlatforms.json`, 42 entries, each 8 strings). Status: *new repository*. The set a room belongs to is *not in the game's data*. The run's room order arrives as a string of letters in `NONdummies[23]`, copied from `_GenINFO[88]`, which a party message sets (`"4"==s[0] … this._GenINFO[88]=s[4]`, @9134891). No room-pool list exists in any section or in the bundle.
- **Evidence:** the wiki image `Dung2Map3.png` names the row index. The bundle builds the same file name (`addImgInst("Dung2Map"+…)`, @9341619).
  - Wiki: `Defeat Grumblos that randomly appear while mining rocks! || Kill 3+ Grumblo || Kill 8+ Grumblo`
  - Game `DungPlatforms[3]`: `[5] "Defeat_Grumblos_that_randomly_appear_while_mining_rocks!_{s_left."`, `[6] "8,3"`
- **Rows:** there are 42 game rows and 40 wiki rows. Rows 8 and 9 (`Enter_the_portal_to_dive_into_your_subconsious...`, thresholds `999,999`) are the entry room (`NONdummies[24]==-1 → _RoomID=8`) and the boss-portal room (`_RoomID=9` after rooms 5, 10 and 15). The wiki leaves both out, and every other row appears on the wiki. The wiki's sets are:
  - Set 1: 1–6, 10, 11, 13, 15, 19, 22, 23, 25–27, 29–34
  - Set 2: 0, 14, 16, 18, 20, 21, 24, 28, 35, 36
  - Set 3: 7, 12, 17, 37–41

  The wiki's room text differs from the game text in three rows:
  - Row 34: game `Crumblo_the_giant_grumblo!` against wiki "Crumble…".
  - Row 37: game `…before_they_spawn_mobs_all_over!` against wiki "…before the spam mobs…".
  - Row 14: game `[`/`}` placeholders against wiki "X".
- **Proposed repository:** `DungeonRoomRepo`, model `DungeonRoom`, category `Dungeon`, key `index` (the row position, which is the game's `_RoomID`).
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| — | index | Count | Img (`Dung2Map{index}.png`) | 3 |
| 5 | description | DisplayText | Room | `Defeat_Grumblos_that_randomly_appear_while_mining_rocks!_{s_left.` |
| 6[0] | wazam_score | Count | Wazam (the number in it) | 8 |
| 6[1] | pass_score | Count | Pass (the number in it) | 3 |
| 4[5] | background | Count | — (the bundle loads `<n>bg.png` and picks the backdrop set by 9/14, 11 and 13) | 0 |

  Position 6 is established by the bundle. When the room score `_GenINFO[54]` reaches `_RLs[6][0]`, the game raises `DungWazam`; when it reaches `_RLs[6][1]`, it raises `DungPass` (@ the `"DungWazam"` / `"DungPass"` actor creation). The placeholders in position 5 are `{` (seconds left), `}` (a live count) and `[` (a target count). The wiki replaces or drops them. The wiki's Pass and Wazam cells are the wiki's own prose around these two numbers.
- **Unlabelled:**
  - `DungPlatforms[i][0]`: a flat list of platform numbers in groups of three (`_NumberOfNodes = len/3`). Samples:
    - `407,566,183,65,400,229,…`
    - `514,1039,184,43,…`
    - `527,1053,163,13,…`
  - `DungPlatforms[i][1..3]`: three `;`-separated lists of `,`-separated numbers, one group per node, parsed into `_RLs[1..3]`. Samples:
    - `1;0,3;3;1,2,5;5;3,4;`
    - `0;0,1;0;1,0,1;0;1,0;`
    - `0;0,127;0;127,0,447;0;447,0;`
  - `DungPlatforms[i][4][0]`: written to `Platforms[1]`. Samples 31, 44, 43.
  - `DungPlatforms[i][4][1]`, `[4][2]`: used as the camera's clamp bounds (`min(max(x,480), [4][1]-480)`, `min(…, [4][2]-270)`). Samples 1280/800, 1408/736, 1920/544.
  - `DungPlatforms[i][4][3]`, `[4][4]`: the camera's start, as an x value and a node (`NodeY[[4][4]]`). Samples 300/5, 80/3, 656/0.
  - `DungPlatforms[i][7][0]`, `[7][1]`: a node and an x value. Once the room is complete, a player within 50 px of that point triggers the transition. Samples 5/538, 2/1164, 0/900.
  - `DungPlatforms[i][7][2]`: not seen read. Samples 1, 1, 1.
  - `DungPlatforms[i][7][3]`, `[7][4]`: an x value and a node where a `rockS` monster (`Skeleton_Rune`) is created; `-1` in `[7][3]` skips it. Samples 458/0, 728/6, 44/1.
  - `DungPlatforms[i][7][5]`, `[7][6]`: a node and an x value where the room's NPC (`questDisp`) is placed. Samples 5/650, 0/850, 0/650.
- **Display order:** the wiki orders by row index within each set. The sets themselves are not in client data.

---

#### dungeon jobs

- **Wiki tables:**
  - `Dungeons/Glacial Basement #0 "Jobs"`: 18 rows; Icon, Job Description, Req Amt, Notes
  - `Dungeons/Glacial Basement #1 "Jobs"` (caption "Ice Dollar Store"): 6 rows; Purchase, Cost, Effect
- **Source:**
  - Table #0 comes from `CustomLists.Dungeon3Jobs` (`Dungeon3Jobs.json`, 18 entries, each 4 strings). Status: *new repository*.
  - Table #1 is *computed in code*. The cost is `1+Math.ceil(n/2)` for slot `n` = 0..5 (@9058906). The check `_GenINFO[90]>=1+Math.ceil(n/2)` against the Ice Dollar count `_GenINFO[90]` (incremented by picking up `Cashb`, "Ice_Dollar") gates the purchase. Slot 0 sets `_GenINFO[45]="NPCshop"` (27%: `"RandomGrey"`). Slots 1–5 are one-time (`_GenINFO[94][n]=1`). The purchase names and effects are *not in the game's data*. No text for them exists in the bundle or in any section, so they are the wiki's own. Searches for `Guard_Dmg`, `More_Mobs`, `IceDollar`, `Dung3Shop` and other `Dung3*` identifiers found only `Dung3Ice` and `Dung3Job`.
- **Evidence:**
  - Table #0: wiki `Defeat Flake monsters. || 9 || Bottom Right platform.` matches game `Dungeon3Jobs[2]` = `["Defeat_Flake_monsters._{s_left.", "9", "0", "0"]`.
  - Table #1: wiki costs `1, 2, 2, 3, 3, 4` match `1+ceil(n/2)` for n = 0..5.
- **Rows:** table #0 has 18 game rows and 18 wiki rows, one to one in order. The wiki icon `Dung3Job{index}.png` is the row index. Table #1 has 6 slots in code and 6 wiki rows.
- **Proposed repository:** `DungeonJobRepo`, model `DungeonJob`, category `Dungeon`, key `index`.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| — | index | Count | Icon (`Dung3Job{index}.png`) | 2 |
| 0 | description | DisplayText | Job Description | `Defeat_Flake_monsters._{s_left.` |
| 1 | required_amount | Count | Req Amt | 9 |
| 3 | clears_progress | Flag | — | 0 |

  Position 0: the game replaces `{` with the seconds left (`_GenINFO[99]`, which starts at 40), and the wiki drops `{s_left.`. Position 1: the bundle draws `progress/[1]` and compares the progress `_GenINFO[98][job]` against it. Position 3: when the job ends, `"1"==Dungeon3Jobs[job][3]` calls `DungAction("Dungeon3",-999,job)`, which sets the progress to 0. Otherwise, when the requirement is met, it subtracts `[1]` from the progress. The Notes column is the wiki's own.
- **Unlabelled:**
  - `Dungeon3Jobs[i][2]`: samples `"0"`, `"0"`, `"0"`, and all 18 rows are `"0"`. No read of it was seen.
- **Display order:** list order. The game picks jobs at random (`_GenINFO[96]=c.randomInt(…)`, avoiding the last five in `_GenINFO[97]`).

---

#### dungeon summoning

- **Wiki tables:**
  - `Dungeons/Grandfrog's Gazebo #0 "Summoning Info"` (Frog Parts): 8 rows; Image, Name, Description, Source, Summons, Drop chance
  - `Dungeons/Grandfrog's Gazebo #1 "Summoning Info"` (Summoning Grandfrogger): 4 rows; Image, Boss, Ingredients
  - `Dungeons/Grandfrog's Gazebo #2 "Summoning Info"` (Choppin Summons): 5 rows; When, Summons, Tool Req
  - `Grandfrogger #1 "Items needed to summon"`: 3 rows; Items Needed
  - `Rotting Grandfrogger #1 "Items needed to summon"`: 4 rows; Items Needed
  - `Forlorn Grandfrogger #1 "Items needed to summon"`: 5 rows; Items Needed
  - `Vengeful Grandfrogger #1 "Items needed to summon"`: 1 row; Items Needed
- **Source:** status *computed in code*, as literals in the bundle. None of it is in any CustomLists entry.
  - **Item name and description:** `scripts.ItemDefinitions2`, `DungeonA1`…`DungeonA8` (`Type: DUNGEON_ITEM`), already extracted. This is item data.
  - **Source monster and drop chance:** the kill handler, @4570619–4574290. It reads `if(<monster>==_MonsterType) 100*random() < <pct>*TotalStats("Drop_Rarity")*DungeonStat("DropRate_Adjust") → DropSomething("DungeonA<n>")` with these pairs:
    - `frogG`→A1 40
    - `frogP`→A2 31
    - `frogBIG`→A3 28
    - `frogD`→A4 22
    - `frogY`→A5 19
    - `frogR`→A6 16
    - `frogW`→A7 12.5
    - `frogGG`→A8 17
  - **Summons:** `_customEvent_DungeonStuffs4`, @9200097. `"MobSpawn<n>"` creates a monster for each item dropped in the cauldron:
    - 1 → `frogP`
    - 2 → `frogBIG`
    - 3 → `frogD`
    - 4 → `frogY`
    - 5 → `frogR`
    - 6 → `frogW`
    - 7 and 8 create no monster
  - **Boss ingredients:** `_DungINFO` slots per stage `_DungINFO[0]`:
    - Stage 0 (@9307773): `[2]=15, [3]=5, [4]=1`
    - Stage 1 (@9116150): `[3]=12, [4]=5, [5]=2, [6]=1`
    - Stage 2 (@9116787): `[4]=8, [5]=7, [6]=4, [7]=3, [8]=1`
    - Stage 3 (@9117605): `[8]=30, [31]=30`

    Slot `k` holds the count of `DungeonA<k-1>`, and slot 8 at stage 3 is `DungeonA8`.
  - **Choppin summons:** `_customBlock_DungAction("ChopTree",1,i)`, @7768985. Per stage it sets `DungActDN` (a threshold compared with `i`), `DungActDN2` (the popup key `<x>_hatchet_needed`) and `DungActDN3` (the monster created):
    - Stage 3: 26, `void_imperium`, `frogY`
    - Stage 2: 18, `plat`, `frogBIG`
    - Stage 1: 10, `iron`, `frogP`
    - Any other stage: 7, `copper`, `frogG`
- **Evidence:**
  - Wiki `Grandfrogger: Poisoned Leg x15, Minced Bluebeef x5, Bloated Cyst x1` matches stage 0 `_DungINFO[2]=15,_DungINFO[3]=5,_DungINFO[4]=1`.
  - Wiki `Poisoned Leg || … || Dungeon Frog || Poisonic Frog || 20%` matches `"frogG"==…_MonsterType)100*c.randomFloat()<40*…DropSomething("DungeonA1"` and `"MobSpawn1"==…CreateMonster("frogP"`.
- **Rows and differences:**
  - Parts: 8 in the game and 8 on the wiki.
  - Bosses: 4 stages and 4 wiki rows, and every ingredient count agrees.
  - Choppin: 4 code branches and 5 wiki rows. The wiki's fifth row, "After Vengeful", is the code's default branch.
  - Drop chance: for rows 2–7 the wiki gives 28, 22, 19, 16, 12.5, 17. Those are the game values of the row below each one. Wiki row 1 (20) and row 8 (10) match no game value.
  - Tool Req: the wiki's "Iron Hatchet" and "Golden Axe" (stages 0–1) differ from the game's popup keys `copper` and `iron`. Stages 2–3 agree (`plat`, `void_imperium`).
  - Names: `DungeonA8` is `Eldritch_Ripcage` in `ItemNamesLANG` and the item definition, and the wiki calls it "Eldritch Froggore". `frogG` is `Frog` in `MonsterDefinitions`; the wiki says "Dungeon Frog". `frogBIG` is `Gigafrog`; the wiki says "Blue Gigafrog".
- **Proposed repository:** `FrogCauldronRepo`, model `FrogCauldronStage`, category `Dungeon`, key `stage` (0–3). Nothing in `generated/sections` holds these values. The repository would need the extraction to capture the kill handler's `DropSomething` literals and the `_DungINFO` stage assignments as a section. Otherwise the values go to an override table. The item rows themselves belong to the existing item data.
- **Columns** (of the proposed model; the positions are code sites, not list positions):

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| stage branch | stage | Count | Boss (via `frogGR`, `frogGR2`, `frogGR3`, `frogGR4`) | 0 |
| `_DungINFO[2..8]` | ingredients | list (item, Count) | Ingredients / Items Needed | `DungeonA1` ×15 |
| `DungActDN3` | chop_summon | str (monster id) | Choppin: Summons | `frogG` |
| `DungActDN2` | chop_tool_key | str | Choppin: Tool Req (the key only) | `copper` |
| kill handler | part_source | str (monster id) | Frog Parts: Source | `frogG` |
| kill handler | part_drop_percent | Numeric | Frog Parts: Drop chance | 40 |
| `MobSpawn<n>` | part_summons | str (monster id) | Frog Parts: Summons | `frogP` |

  The last three are per part, not per stage, and could be a second model `FrogPart` keyed by item id.
- **Unlabelled:**
  - `DungActDN`: 7, 10, 18 and 26, the threshold `i >= DungActDN` for the ChopTree action. What `i` measures is not established.
  - `_DungINFO[31]`: set to 30 at stage 3 and decremented by `MobSpawn8`. Purpose not established.
- **Display order:** item order A1–A8, and stage order 0–3.

---

#### boss dialogue

- **Wiki tables:**
  - `Dungeons/Crypt of Snakenhotep #5 "Bosses"`: 9 rows; Dialogue, Conditions
  - `Dungeons/Grandfrog's Gazebo #5 "Bosses"`: 4 rows; Dialogue, Conditions
  - `Emperor #0 "Drops"`: 10 rows; DropTable templates
  - `Emperor #1` (Attacks): 5 rows; `Emperor #2` (When you take damage): 2 rows; `Emperor #3` (Defeat): 19 rows; one text column each
  - `Massive Troll #0` (Greeting): 10 rows
  - `Massive Troll #1` (Mission Tasks & Dialog Clues): 11 rows; Mission, Dialog Text Clue
  - `Massive Troll #2` ('Death'): 9 rows
  - `Massive Troll #3` (Post 'Death'): 3 rows
  - `Massive Troll #4` (Mindgame Victory): 2 rows
  - `Massive Troll #5` (Mindgame Loss): 4 rows
- **Source:**
  - `Massive Troll #0`, `#1` and `#2` come from `CustomLists.RANDOlist[73]`, `[74]` and `[75]` (`RANDOlist.json`, 115 entries). They are *already read by `RandoListRepo`* under the names `troll_boss_openers`, `troll_minigames` and `troll_dying` (`overrides/tables/randolist.toml`). Each is modelled only as a flat `elements` list.
  - `Emperor #0` is a drop table. It is *already read by `EnemyTableRepo`* (`MonsterDrops["Boss6A"]`), and the wiki writes it with the `DropTable` templates.
  - Every other table is *computed in code*, as string literals passed to `_customBlock_DialogueETC(<speaker>, <text>, x, y)` or pushed onto `this._DeadDialogue`:

    | Table | Bundle source | Lines |
    |---|---|---|
    | Snakenhotep | calls @9123386–9224044 | 9 |
    | Grandfrogger | calls @9204075–9206343 | 4 |
    | Emperor attacks | calls @19310230–19314313 | 5 |
    | Emperor damage | calls @19316004–19316134 | 2 |
    | Emperor defeat | `_DeadDialogue.push(...)` @19329212 | 19 |
    | Massive Troll post-death | calls @22719598–22720310 | 3 |
    | Massive Troll mindgame victory | calls @22723618–22723762 | 2 |
    | Massive Troll mindgame loss | calls @22725252–22725703 | 4 |

    The Conditions column is the wiki's reading of the code branch around each call, so it is the wiki's own.
- **Evidence:**
  - Wiki `More travelersssss... I know why you're here. Enter the portal to enter your ssssssubconsious thoughts, …` matches `k._customBlock_DialogueETC("Snakenhotep","More_travelersssss..._I_know_why_you're_here._Enter_the_portal_to_enter_your_ssssssubconsious_thoughts,_and_return_to_me_once_you've_found_what_you_sssseek.",676,100)`.
  - Wiki `Oh hi again cutie... how you doing?` matches `RANDOlist[73][0]` `"Oh_hi_again_cutie..._how_you_doing?"`.
- **Rows:** 9/9, 4/4, 5/5, 2/2, 19/19 (`_DeadDialogue`), 10/10 (`[73]`), 11/11 (`[74]`, which also holds 4 empty strings), 9/9 (`[75]`), 3/3, 2/2, 4/4. The wiki's text differs from the game text in these places:
  - `[74][9]` reads `Ya_got_35_seconds...` where the wiki reads "25 seconds".
  - The game strings carry glyph characters where the wiki shows emoji or nothing. `^` appears where the wiki shows ☺, `\` where it shows 😎, `|` where it shows 🤢, and `#` where the wiki shows nothing. The mapping of these glyphs is not established from the bundle.
  - `@` separates lines (`_@_`) in the game text, and the wiki joins the lines.
- **Also in the bundle, not on these wiki tables:** a second `_DeadDialogue` list of 16 lines at @18570461 ("You_snuck_up_on_me..._in_my_own_dojo…"). It is spoken through the `Kattlekruk` call at @18557985, in the same scene script; the attribution is by proximity and is not verified. There is also `King_Doot` `_KingDootSays`, @21476819.
- **Proposed repository:** `BossDialogueRepo`, model `BossLine`, category `Enemy`, key `(boss, group, index)`. The three Troll lists would come through `RandoListRepo`. The literals need a section the extraction does not produce yet: every `_customBlock_DialogueETC` call and every `_DeadDialogue` list, with its speaker.
- **Columns:**

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| call arg 0 | boss | str | table caption / page | `Snakenhotep` |
| (source site) | group | str | caption ("Attacks", "Defeat", …) | `defeat` |
| call arg 1 / list element | text | DisplayText | Dialogue / the single column | `You_win..._this_time...` |

- **Unlabelled:**
  - The 3rd and 4th arguments of `_customBlock_DialogueETC`. Samples `676,100`, `215,1010`, and the Troll calls. They appear to be the screen position of the box, but this is not verified.
- **Display order:** list order for `RANDOlist` and `_DeadDialogue`, and bundle order for the literals.

---

#### colosseum waves

- **Wiki tables:**
  - `Colosseum/Astro #1 "Waves"`: 16 rows (`Colosseumwave/row`)
  - `Colosseum/Chillsnap #1 "Waves"`: 16 rows
  - `Colosseum/Dewdrop #1 "Waves"`: 16 rows
  - `Colosseum/Molten #1 "Waves"`: 26 rows (25 `row` + 1 `row2`)
  - `Colosseum/Sandstone #1 "Waves"`: 16 rows
  - `Colosseum/Whimsical #1 "Waves"`: 51 rows (50 `row` + 1 `row2`)

  Every row has waveno and M1…Mn/N1…Nn. The last row of each table is a "Total".
- **Source:** `CustomLists.ColosseumWaves` (`ColosseumWaves.json`, 6 entries of 15, 15, 15, 15, 25 and 50 waves, each wave a list of `[monster, quantity, platform, base_score]`). Status: *already read by `ColosseumRepo`*, and all four columns are modelled (`ColosseumEnemy`). No new repository is needed. Only a presentation of `Colosseum.waves` is missing.
- **Evidence:**
  - Wiki `{{Colosseumwave/row|waveno=10|M1=Frog|N1=28|M2=Gigafrog|N2=12}}` matches `ColosseumWaves[0][9]` = `[["frogBIG","12","4","175"],["frogG","10","4","150"],["frogG","10","2","480"],["frogG","8","1","650"]]`.
  - Wiki `Total N1=297` matches the sum of all Dewdrop quantities, which is 297.
- **Rows:** game waves and wiki wave rows are equal: 15, 15, 15, 15, 25 and 50, plus one Total row each. Totals agree for Dewdrop (297), Molten (574) and Whimsical (976). The wiki's presentation rules are:
  1. It sums one monster's entries within a wave across platforms (Molten wave 1: `w5a1` 8 + 14 → "Suggma 22").
  2. It does not always sum. Molten wave 25 (`row2`) lists `w5a4` twice (8 and 8).
  3. It orders monsters its own way (wave 10 puts Frog before Gigafrog).
  4. Names are `scripts.MonsterDefinitions[id].Name` (`mushG` → `Green_Mushroom`).
- **Proposed repository:** none. `ColosseumRepo` / `Colosseum` / `ColosseumEnemy` (category `Misc`, key colosseum name) already hold it.
- **Columns** (existing, for the presentation):

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| wave position | (list index) | — | waveno | 10 |
| 0 | monster | str | M*n* (via MonsterDefinitions Name) | `frogG` |
| 1 | quantity | Count | N*n* (summed per monster) and Total | 10 |
| 2 | platform | Count | — | 4 |
| 3 | base_score | Count | — | 150 |

- **Unlabelled:** none.
- **Display order:** wave order is the list order. Within a wave, the wiki's order is its own.

---

#### area features (stations and NPCs per area)

- **Wiki tables:** `Worlds #0 … #132`, one table per area, 133 tables. The wikitext holds 129 `{{AreaSection|ID|Area|World|x|y}}` headers and 351 `{{Worldtable/row|image|name|what it is}}` rows. Row kinds:

  | Kind | Rows |
  |---|---|
  | NPC | 99 |
  | Enemy | 99 |
  | "Source for …" (skilling) | 53 |
  | Vendor | 9 |
  | Construction | 10 |
  | Storage | 7 |
  | Worship totem | 6 |
  | Secret / miniboss / world boss | about 10 |
  | Dungeon entrance | 3 |
  | Colosseum | 3 |
  | Interfaces and minigames | the rest |

  The sample rows are `Worlds #0 "World 1 - Blunder Hills"` (12 rows), `#1` (2), `#2` (4), `#3` (7) and `#4` (4).
- **Source:** status *already read by several repositories*. What the game holds, per part of a row:

  | Part of a Worlds row | Game source | Read by | Match on the wiki |
  |---|---|---|---|
  | Area name, World | `MapDispName`, map index ÷ maps per world | `MapNameRepo`, `MapRepo` | 127 of 129 area names resolve to a map index (not resolved: "Amarok Arena", "Castle Interior"). "Meel's Crypt" resolves but has no x/y on the wiki |
  | Enemy rows | `MapAFKtarget[i]` → `scripts.MonsterDefinitions[id].Name` | `MapRepo.enemy` | 97 of 99 (not matched: "The Hole", Gloomie Mushroom and Ancient Golem, `MapAFKtarget` = `Nothing`) |
  | NPC rows | NPC actors of type `NPCs` in the scene file (`_maps`, animation from code), plus `MapMainNPC[i]` | `MapLayoutRepo`, `MapSceneRepo`; joined per NPC as `Npc.derived_maps` in `NpcRepo` | 93 of 103 (not matched: Doggy ×2, Killroy, Architect Toucan, Rift Ripper, Portale Peacock, Coral Reef, Zenith Market, The Clamworks, Billroy) |
  | Stations (Forge, Anvil, Storage Chest, Vendor, Colosseum, dungeon entrances) | `Scenery` actors in `_maps` with animations such as `Furnace`, `AnvilG`/`Anvil`, `Chest`, `GrassShopKeep`, `Colosseum` | `MapLayoutRepo` (`PlacedActor.animations`) | by animation name; the wiki's label is its own |
  | Skilling "Source for" rows (trees, ores, bug nests, spelunking) | `MapAFKtarget[i]` (main) and `MapAFKtargetSide[i]` (side), names via MonsterDefinitions | `MapRepo`, `MapSceneRepo` | e.g. Spore Meadows `OakTree` → `Oak_Tree`; Freefall Caverns `Iron` + `Gold` |
  | Trapping rows | `TrappingInfo[k][0]` = map index | `CritterRepo` (`map_index`) | `TrappingInfo[0][0]` = 16 (`Jungle_Perimeter`), wiki "Froge (Trapping)" there |
  | Worship totem rows | `WorshipMapType` (map index → totem) | `WorshipRepo` | 8 entries |
  | Vendor rows | `ShopLocations` (9 map indices) | `VendorRepo` | 9 vendor rows |
  | `x`, `y` of `AreaSection` | `MapDetails[i][2][0]`, `[2][1]`: the map's label position on the world map (the bundle's mouse-over bounds use them, @5310710) | `MapPortalsRepo` reads `MapDetails` but does **not** model `[2]` (its docstring calls it "screen coordinates nothing reads") | correlated, not equal. The wiki value is the game value minus about (60, 15); the offsets observed run from (55,19) to (63,17), so they were placed by hand |

  The following are the wiki's own and are *not in the game's data*:
  - the area `ID` codes (`BT`, `BCP`, `B1`, …)
  - every "what it is" description ("Convert Ore to Bars", "NPC / Stamps Interface", "Optional Miniboss. Spawns at the top of every hour.")
  - the kind labels (NPC, Enemy, Secret NPC, Boss)
  - the link targets
  - the choice of which scenery is worth a row
- **Evidence:**
  - Wiki `{{AreaSection|ID=B2|Area=Froggy Fields|World=1|x=459|y=195}}` with rows Frog (Enemy), Typhoon, Picnic Stowaway, Hamish, Rocklyte (NPC) and Dewdrop Colosseum. Map index 2:
    - `MapDispName[2]` = `Froggy_Fields`
    - `MapAFKtarget[2]` = `frogG` (`Frog`)
    - `MapMainNPC[2]` = `Picnic_Stowaway`
    - `MapDetails[2][2]` = `[519, 211, 0]`
    - scene `GrasslandsB` actors: `NPCs` `Picnic_Stowaway`, `Hamish`, `Rocklyte`, `Typhoon`; `Scenery` `Colosseum`
- **Rows:** 351 wiki rows in 129 areas; the game has 327 map slots (`MapName`) and 161 decoded scenes (`_maps`). The rows on one side only are listed in the Match column above.
- **Proposed repository:** no new repository. One unmodelled column is `MapDetails[i][2]`, to be added to `MapInfo` in `MapPortalsRepo` (category `Misc`, key map index):

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| 2[0] | world_map_label_x | Count | AreaSection `x` (offset) | 519 |
| 2[1] | world_map_label_y | Count | AreaSection `y` (offset) | 211 |

  The value 9999 in both is the game's sentinel for a map not shown on the world map (e.g. `MapDetails[3][2]` = `[9999, 9999, 0]`), so it is not a coordinate.
- **Unlabelled:**
  - `MapDetails[i][2][2]`: samples 0 (`MapDetails[0]`), 1 (`MapDetails[8]`), 1 (`MapDetails[9]`). Values are 0 (151 maps) or 1 (176). The bundle pushes it into the world-map draw list beside the label's x and y (@5400290); its use there was not traced.
- **Display order:** the wiki orders areas within each world by its own layout. Map index order is close to it but not identical (Pet Park and Grandfrog's Backyard are inserted beside their neighbours).

---

#### event quests

- **Wiki tables:** `Events/Valenslimes Day #6 "Dig Locations"`: 2 rows (`Quest/row`); name, text, difficulty, requirements, consumed, rewards. This is the 2021 edition. The 2023 edition on the same page is `{{QuestTable|npc=Loveulyte}}`, which is already bot data.
- **Source:** `CustomLists.SceneNPCquestInfo` rows `Heart_Hogger` and `Heartbreaker` (`SceneNPCquestInfo.json`, 350 entries; each row `[title, npc, difficulty, dialogue_index]`). Also `scripts.DialogueDefinitions["Loveulyte"]` lines 2 and 5 (quest text, requirements, consume flag, rewards). Status: *already read by `QuestNameRepo` and `NpcRepo`*, and every wiki column is modelled (`QuestName.name`, `QuestName.difficulty`; `Quest.text`, `item_requirements`, `custom_requirements`, `consume_items`, `rewards`). The 2021 amounts on this table are *not in the game's data*. Build 1.22 holds the current edition's values only.
- **Evidence:**
  - Wiki `Heart Hogger || Defeat monsters and collect their old Love Letters for this joy-hogging blobulyte. || 2 || 25 Lovey Dovey Letter || Yes || 15 Choco Box, 10 Gem, 1 1 HR Time Candy`
  - `SceneNPCquestInfo`: `["Heart_Hogger","Loveulyte","2","2"]`
  - Dialogue line 2: `QUEST:Defeat_monsters_and_collect_their_old_Love_Letters_for_this_joy-hogging_blobulyte.`, `ItemTypeReq ["Quest39"]` (`Lovey_Dovey|Letter`), `ItemNumReq [3]`, `ConsumeItems true`, `Rewards ["Quest40",7,"Timecandy1",1]` (`Choco_Box` ×7, `1_HR_Time_Candy` ×1)
- **Rows:** 2 in the game and 2 on the wiki. Name, text, difficulty (2 and 4), consumed (Yes/No) and the Heartbreaker requirement (`Defeat_Heart_Slimes:` 20) agree. These differ:
  - Heart Hogger letter count: wiki 25 against game 3.
  - Rewards: wiki "15 Choco Box, 10 Gem (+1 HR candy)" against game `Choco_Box` ×7 + `1_HR_Time_Candy` ×1 (Heart Hogger) and `Choco_Box` ×8 + `2_HR_Time_Candy` ×1 (Heartbreaker).
- **Proposed repository:** none. `QuestNameRepo` (model `QuestName`, category `Npc`, key npc + dialogue index) and `NpcRepo` (model `Npc`, `Quest`) already cover it. The 2021 table is a record of an earlier edition. Its values can only be kept as the wiki's own, or dropped in favour of `{{QuestTable|npc=Loveulyte}}`.
- **Columns** (existing):

| Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
|---|---|---|---|---|
| SceneNPCquestInfo 0 | name | DisplayText | name | `Heart_Hogger` |
| SceneNPCquestInfo 2 | difficulty | Count | difficulty | 2 |
| Dialogue `QUEST:` text | text | DisplayText | text | `Defeat_monsters_and_collect_…` |
| Dialogue `ItemTypeReq`/`ItemNumReq`, `CustomArray` | item_requirements / custom_requirements | list | requirements | `Quest39` ×3 |
| Dialogue `ConsumeItems` | consume_items | Flag | consumed | true |
| Dialogue `Rewards` | rewards | list | rewards | `Quest40` ×7, `Timecandy1` ×1 |

- **Unlabelled:** none.
- **Display order:** `SceneNPCquestOrder` (`Loveulyte1`, `Loveulyte2`) and dialogue order.


## Appendix E — Tables derived from a formula

Game version 1.22. Bundle: `N_1.22.js`; offsets are character positions in it. Lists are
`generated/sections/1.22/<Name>.json`. "Save value" means a value read from the player's save
(`getGameAttribute(...)` of a non-list attribute); a generated table replaces it with its step column.
Haxe `Math.round` is `floor(x + 0.5)` (half up), which is what every recomputation below uses.

Shared conclusion for the three Alchemy shop tables (Distilled/Dense Water, Bargain Tag, Obols): they are
one formula over one list, `AlchemyDescription[5]` (the Liquid Shop), and can be one generated table.

---

#### Alchemy #8 "Distilled Water/Dense Water Costs"
- **Wiki:** 16 rows (purchase 0 to 15); columns Purchase#, Cost, Cumulative Cost. First row: `0 | 1 | 1`.
- **Source:** `_customBlock_CauldronStats`, branch `"CauldronCosts"`, Liquid Shop tab (offset 5064863):
  `if("CauldronCosts"==e)return 1==...._GenINFO[17]?Math.round(c.asNumber(...AlchemyDescription[0|t][0|i][11+s|0])*Math.pow(c.asNumber(...AlchemyDescription[0|t][0|i][4]),c.asNumber(a.engine.getGameAttribute("CauldronInfo")[10][0|c.asNumber(i)])))`
  - `t` = 5 (the Liquid Shop group of `AlchemyDescription`), `i` = the shop row, `s` = which liquid (0, 1).
  - `CustomLists.AlchemyDescription[5][i][11+s]`: base cost in the liquid named at column `5+s`.
  - `CustomLists.AlchemyDescription[5][i][4]`: cost growth per purchase.
  - `CauldronInfo[10][i]`: save value, purchases of row `i` so far (the table's step; the article says it resets daily).
  - Rows: DISTILLED_WATER = row 2 (base 1 Liquid1, growth 1.37); DENSE_WATER = row 11 (base 1 Liquid3, growth 1.37).
  - Formula: `cost(n) = round(base * growth^n)`; the cumulative column is the running sum.
- **Check:** n=0: round(1·1.37⁰)=1, cumulative 1. n=1: round(1.37)=1, cumulative 2. Both match; the last two rows
  (14: 82 / 302, 15: 112 / 414) also match.
- **Status:** *needs a formula the bot lacks* (`round(base * growth^n)`; not a `scaling.py` curve). Inputs are in
  `AlchemyDescription[5]`, which `BubbleRepo` (`repos/world2/bubble_repo.py`) already reads as the "Liquid Shop"
  cauldron, but it keeps columns 1-3 as a `Scaling` and 11-14 as ingredient quantities; column 4 (the growth) is not
  kept by the `Bubble` model.
- **Proposed shape:** one table for the whole Liquid Shop: `item` (row name), `liquid` (column 5+s), `purchase`
  (0..15, the step), `cost`, `cumulative_cost`; per item also `base_cost`, `cost_growth`.
- **Unlabelled:** `AlchemyDescription[5][i]` columns 1, 2, 3 (e.g. `1, 1, 0` for Distilled Water), column 10
  (`4` for Distilled Water, `0` for Mediocre Obols), and columns 15-16 (`0, 1`); none is read by the cost branch.
  The number of rows the article prints (16) is its own choice; no purchase cap was located in this branch.

#### Alchemy #9 "Bargain Tag Costs"
- **Wiki:** 14 rows; columns #, Cost. First row: `1 - 3 | 1 {{Liquid|2}} + 1 {{Liquid|3}}`. Rows group purchase
  numbers with equal cost; # counts from 1.
- **Source:** the same `"CauldronCosts"` branch as Alchemy #8. Row 10 `BARGAIN_TAG`: liquids `Liquid2`, `Liquid3`
  (columns 5, 6), base 1 and 1 (columns 11, 12), growth 1.19 (column 4). Purchase #k costs
  `round(1 * 1.19^(k-1))` of each liquid.
- **Check:** #1-3: 1.19⁰, 1.19¹, 1.19² = 1, 1.19, 1.42 → 1 each; matches. #4-6: 1.685, 2.005, 2.386 → 2 each; matches.
  #18 → 19 and #19 → 23 (last wiki rows) also match.
- **Status:** *needs a formula the bot lacks* (same as Alchemy #8); input list `AlchemyDescription[5]`, column 4 not kept.
- **Proposed shape:** rows of the Liquid Shop table above; the article's grouping of equal costs (`1 - 3`) is
  presentation and can be done by the template from `purchase`, `cost`.
- **Unlabelled:** as Alchemy #8.

#### Alchemy #10 "Purchased Obol Costs" (Mediocre Obols)
- **Wiki:** 4 rows; columns #, Cost of Last Purchased, Cumulative Cost, Average Cost. First row: `1 | 10 {{Liquid|1}} | 10 | 10`.
- **Source:** the same `"CauldronCosts"` branch. Row 0 `MEDIOCRE_OBOLS`: `Liquid1`, base 10 (column 11), growth 2.2.
  Purchase #k costs `round(10 * 2.2^(k-1))`.
- **Check:** #1 = 10, cumulative 10, average 10; #2 = 22, cumulative 32, average 16. Both match (#3: 48 / 80 / 26.67;
  the wiki prints 26.6, a truncation).
- **Status:** *needs a formula the bot lacks* (as Alchemy #8); input `AlchemyDescription[5]` row 0.
- **Proposed shape:** Liquid Shop table rows plus `average_cost` = `cumulative_cost / purchase`.
- **Unlabelled:** as Alchemy #8. The article stops at 4 purchases; no cap of 4 was located in the cost branch.

#### Alchemy #11 "Purchased Obol Costs" (Decent Obols)
- **Wiki:** 4 rows; same columns. First row: `1 | 20 {{Liquid|1}} 3 {{Liquid|2}} | 20 · 3 | 20 · 3`.
- **Source:** same branch. Row 7 `DECENT_OBOLS`: `Liquid1` base 20 (column 11), `Liquid2` base 3 (column 12),
  growth 2.5. Purchase #k costs `round(20·2.5^(k-1))` Liquid1 and `round(3·2.5^(k-1))` Liquid2.
- **Check:** #1: 20 and 3; #2: 50 and round(7.5)=8, cumulative 70 and 11, average 35 and 5.5. Both match.
- **Status:** *needs a formula the bot lacks* (as Alchemy #8); input `AlchemyDescription[5]` row 7.
- **Proposed shape:** as Alchemy #10, one `cost` per liquid.
- **Unlabelled:** as Alchemy #8.

#### Alchemy #12 "Purchased Obol Costs" (Grand Obols)
- **Wiki:** 4 rows; same columns. First row: `1 | 5 {{Liquid|2}} 3 {{Liquid|3}} | ...`.
- **Source:** same branch. Row 9 `GRAND_OBOLS`: `Liquid2` base 5, `Liquid3` base 3, growth 2.2.
- **Check:** #1: 5 and 3; #2: 11 and round(6.6)=7, cumulative 16 and 10, average 8 and 5. Both match
  (#3: 24 and round(14.52)=15, also matches).
- **Status:** *needs a formula the bot lacks* (as Alchemy #8); input `AlchemyDescription[5]` row 9.
- **Proposed shape:** as Alchemy #10.
- **Unlabelled:** as Alchemy #8.

#### Arcade #8 "Bonus Cost"
- **Wiki:** 6 rows; columns Bonus Name, Full Cost, w/ Max Reduction. First row: `Standard Cost | 32,457 | 19,475`.
- **Source:** `_customBlock_DungeonCalc`, branch `"ArcadeCost"` (offset 7755225):
  `if("ArcadeCost"==e)return 100==a.engine.getGameAttribute("ArcadeUpg")[0|t]?5:39==t?Math.round(Math.max(.6,1-k._customBlock_StampBonusOfTypeX("GoldBallz")/100)*(5+3*c.asNumber(a.engine.getGameAttribute("ArcadeUpg")[0|t]))):51==t||54==t||999==t?Math.round(Math.max(.6,1-...("GoldBallz")/100)*(10+(5*L+Math.pow(L,1.43)))):70<=t?...(20+(10*L+Math.pow(L,1.92))):62<=t?...(20+(10*L+Math.pow(L,1.69))):55<=t&&60!=t&&61!=t?...(20+(10*L+Math.pow(L,1.83))):...(5+(3*L+Math.pow(L,1.3)))`
  - `t` = the bonus's row in `CustomLists.ArcadeShopInfo`; `L` = `ArcadeUpg[t]`, save value (the level).
  - `StampBonusOfTypeX("GoldBallz")`: the Gold Ball stamp's bonus; `Math.max(.6, ...)` caps the reduction at 40%.
  - Row groups (constants in code): 39 → `5+3L`; 51, 54 → `10+5L+L^1.43`; ≥70 → `20+10L+L^1.92`;
    62-69 → `20+10L+L^1.69`; 55-59 → `20+10L+L^1.83`; all others → `5+3L+L^1.3`. Level 100 returns 5.
  - Full cost = Σ over L = 0..99 of `round(f(L))`; with max reduction = Σ `round(0.6·f(L))`.
- **Check:** Standard: Σ round(5+3L+L^1.3) = 32,457, matches; reduced Σ round(0.6·f) = 19,472, the wiki prints
  19,475 (does not match by 3; round-after-sum gives 19,474, also not the wiki's). Gold Ball Gain (row 39):
  15,350 and 9,210, both match. Emperor/Prisma (51, 54): 55,201 and 33,121, both match.
  Remaining wiki rows: 62-69 (Minehead ... Cook Mastery EXP) 139,478 matches, reduced 83,683 vs wiki 83,687;
  55-59 (Spelunking Amber ... Meritocracy) 210,735 matches, reduced 126,443 vs wiki 126,441; ≥70 (Kingdom Resources,
  Marble Drop Rate, Jelly Bloodcells) 284,977 matches, reduced 170,991 vs wiki 170,987. Every full cost matches;
  the reduced column differs by 0-4 in four of six rows, so the wiki's reduced figures were not made by
  per-level `round(0.6·f(L))`.
- **Status:** *computable from data the bot holds*: already implemented in
  `idleonwikibot/core/wiki/data_pages.py` (`_ARCADE_COSTS`, `_arcade_step`, `_arcade_cost_to_max`,
  published as `costToMax` on `Module:Arcade/data.json`). The reduced column (factor 0.6) is not produced; it is
  the constant `.6` in the code. Not a `scaling.py` curve.
- **Proposed shape:** per arcade bonus (row of `ArcadeShopInfo`): `order`, `cost_group`, `cost_to_max`,
  `cost_to_max_reduced` (factor 0.6); or per level `level` (0..99), `cost`, `cost_reduced`.
- **Unlabelled:** the `999==t` alternative beside 51 and 54 (no row 999 exists in `ArcadeShopInfo`, which has 73 rows);
  the level-100 price of 5, paid in `OptionsListAccount[324]` rather than gold balls (`OptionsListAccount[75]`).

#### Arcane Cultist #0 "Leveling Up Arcane Crystal's Bonus"
- **Wiki:** 50 rows; columns Bonus, Kills Diff., Total Kills. First row: `1.001x | 100 | 100`. The page's own
  calculator and an HTML comment name the game's key `"ArcaneMapMulti"`.
- **Source:** `_customBlock_ArcaneType`, branch `"ArcaneMapMulti"` (offset 10952294):
  `"ArcaneMapMulti"==e?1>t?0:(2*Math.max(0,k._customBlock_getLOG(t)-3.5)+Math.max(0,k._customBlock_Log2(t)-12))*(k._customBlock_getLOG(t)/2.5)+(Math.min(2,t/1e3)+Math.max(5*(k._customBlock_getLOG(t)-5),0))`
  - `t` = kills on the map (save value, `MapBon[map][...]`); the result is a percentage.
  - `getLOG(x) = Math.log(Math.max(x,1))/2.30259`; `Log2(x) = Math.log(Math.max(x,1))/Math.log(2)` (offset of
    `_customBlock_getLOG=function`).
  - Displayed (offset 3770242) as `Math.floor(1e3*(1+bonus/100))/1e3` followed by `x`.
  - No list input; every constant is in the code (3.5, 12, 2.5, 2, 1e3, 5, 5).
- **Check:** kills 100: `min(2, 0.1)` = 0.1% → 1.001x; 200 kills → 1.002x. The wiki's thresholds are reproduced
  exactly with an exact log10 (100, 200, 3,431 for 1.021x, 4,313 for 1.025x, 3,150,513 for 1.500x, 172,375,471 for
  2.000x). With the game's own `/2.30259` and the floor display, the first kill count showing each step differs:
  101 for 1.001x (1.001 × 1000 floors to 1000 in floating point), 3,150,579 for 1.500x, 172,380,090 for 2.000x.
  The first two rows therefore match the wiki's method but are 1 kill apart from the game's display at 1.001x.
- **Status:** *needs a formula the bot lacks* (plain arithmetic: `bonus% = (2·max(0, lg(k)−3.5) + max(0, log2(k)−12))
  · lg(k)/2.5 + min(2, k/1000) + max(0, 5·(lg(k)−5))`, with `lg(k) = ln(k)/2.30259`). No input list.
- **Proposed shape:** step `multiplier` (1.001..1.020 by 0.001 for the first rows, then 1.025..2.000 by 0.025),
  computed `kills_total` (least kills whose displayed multiplier reaches the step), `kills_from_previous`.
- **Unlabelled:** none in the formula; the wiki's choice of steps is its own.

#### Breeding #7 "Shiny Mobs"
- **Wiki:** 4 rows × 5 pairs (levels 1-20); columns Level, Days to Obtain. First row: `1 | 0 | 2 | 3 | 3 | 11 | 4 | 33 | 5 | 85`.
  The article's `<math>` formula, `floor(1 + L^1.6 · 1.7^L)`, is not the game's; its table follows the game's.
- **Source:** `_customBlock_Breeding`, branch `"SpecialPassives"` (offset 7848863):
  `for(...PetszzBrDN1=1,e=0;19>e;)t=e++,c.asNumber(a.engine.getGameAttribute("Breeding")[i+22|0][0|s])>Math.floor((1+Math.pow(t+1,1.6))*Math.pow(1.7,t+1))&&(...PetszzBrDN1=t+2);return ...PetszzBrDN1`
  and `"REQ"`: `Math.floor((1+Math.pow(Lv,1.6))*Math.pow(1.7,Lv))`.
  - `Breeding[i+22][s]`: save value, days of shiny progress of pet `s` in world `i`.
  - Level = 1 + the number of `n` in 1..19 with days > `floor((1 + n^1.6) · 1.7^n)`. Level cap 20 (19 iterations).
  - No list input.
- **Check:** level 2 needs `floor((1+1)·1.7)` = 3 days; level 3 needs `floor((1+2^1.6)·1.7²)` = floor(4.0314·2.89) = 11.
  Both match (level 1 = 0 by definition). Note the game compares with `>`: level `n+1` is reached once days exceed
  the listed number.
- **Status:** *needs a formula the bot lacks* (`days(n) = floor((1 + n^1.6) · 1.7^n)` for level n+1). No input list.
- **Proposed shape:** `level` (1..20), `days_required` (0 for level 1, else `days(level−1)`).
- **Unlabelled:** none.

#### Coins #1 "Money Bonuses"
- **Wiki:** 9 rows; columns DropRate, Effective Multi %. First row: `1.00 | 100%`. Rows: 1, 1.5, 2, 4, 5, 7, 9, 11, 13.
- **Source:** `k._customBlock_DropOdds` (offset of `_customBlock_DropOdds=function`), called from the monster-drop
  roll (offset 4244256) as `DropOdds(e, MonsterDrops[mob][row][1])`:
  `n=t*x._customBlock_TotalStats("Drop_Rarity"),...,2<ChanceREALdrprt*e?Math.round(ChanceREALdrprt*e):ItemDropFloat<Math.pow(1-p,e)?0:ItemDropFloat<p*Math.pow(1-p,e-1)*e+Math.pow(1-p,e)?1:2`
  - `t` = the drop's chance, `CustomMaps.MonsterDrops[mob][0][1]` for the `COIN` row (0.5 for 130 of the mobs,
    1 for 63, other values for a few; list `MonsterDrops`, read by `EnemyTableRepo` (`repos/enemy/enemy_table_repo.py`)).
  - `TotalStats("Drop_Rarity")` = the player's drop rate (the table's step); `e` = kills counted (1 for one kill).
  - The coin quantity is then `round(MonsterDrops[..][2] · DropOdds)` scaled by `(random + .5) · MonsterCash` (offset 4252663).
  - With chance 0.5 and one kill: `p = 0.5·DR`; for `p ≤ 1` the expected count is `p`; for `1 < p ≤ 2` exactly 1;
    for `p > 2` it is `round(p)`.
- **Check:** DR 1.00 → p = 0.5 → expected 0.5 drops = 100% of the DR-1 baseline; DR 1.50 → 0.75 → 150%. Both match.
  Further rows also match: DR 2–4 → 1 drop (200%); just over 4 → round(2.005) = 2 (400%, the article's "+0.01");
  5 → round(2.5) = 3 (600%); 7 → 4 (800%).
- **Status:** *needs a formula the bot lacks* (`DropOdds` above). It depends on the mob's coin chance; the wiki's
  table is the chance-0.5 case only.
- **Proposed shape:** `drop_rate` (step: the breakpoints `2·k/chance`), `coin_drops` (expected count),
  `effective_multi_pct`; optionally per `coin_chance` (0.5, 1).
- **Unlabelled:** `1.271001`, a marker value for `PremiumGem`/`Timecandy` drops in the same roll (not used for coins).

#### Construction #1 "Powering up"
- **Wiki:** 20 rows (ranks 1★-20★); columns Rank, Cost Multi., Power/Cycle, Power Cap, Cycles to Rank, Efficiency.
  First row: `1★ | 1x | 1x | 50 | 50 | 100%`.
- **Source:** `_customBlock_Refinery` (offset 7693827):
  `if("PowerCAP"==e)return Math.max(c.asNumber(...RANDOlist[18][0|Math.min(t,...RANDOlist[18].length-2)]),25);if("CostsMulti"==e)return -1!=...indexOf("SaltySpitoon")&&...Tasks[2][2][6]>=...?Math.floor(Math.pow(t,1.3)):Math.floor(Math.pow(t,1.5));...if("PowerPerCycle"==e)return Math.floor(Math.min(25e4,Math.pow(t,1.3)*(1+m._customBlock_Companions(35))))`
  - `t` = the salt's rank (save value `Refinery[3+salt][1]`; the table's step).
  - Cost multiplier: `floor(rank^1.5)`; `floor(rank^1.3)` instead once the Salt Merit task (`Tasks[2][2][6]`) covers that salt.
  - Power per cycle: `floor(min(250000, rank^1.3 · (1 + Companions(35))))` (a companion doubles it).
  - Power cap: `max(CustomLists.RANDOlist[18][min(rank, len−2)], 25)`; the list is 26 long, 50 … 1,000,000.
  - Cycles to rank = cap / power; efficiency = power / cost multiplier (the wiki's derived columns).
- **Check:** rank 1: cost 1, power 1, cap 50, cycles 50, 100%. Rank 2: cost floor(2.83)=2, power floor(2.46)=2,
  cap 200, cycles 100, 100%. Both match; rank 20 (89x, 49x, 800,000, 16,326, 55%) also matches.
- **Status:** input held: `RANDOlist[18]` is read by `RandoListRepo` and named `ref_power_qty_lvl_up` in
  `overrides/tables/randolist.toml`. *Needs a formula the bot lacks* for the three curves (`floor(rank^1.5)`,
  `floor(rank^1.3)`, cap lookup); not `scaling.py` curves.
- **Proposed shape:** `rank` (1..24, the readable length of the cap list), `cost_multi`, `cost_multi_with_merit`,
  `power_per_cycle`, `power_cap`, `cycles_to_rank`, `efficiency_pct`.
- **Unlabelled:** `Companions(35)` (a companion's bonus, index 35); `Tasks[2][2][6]` (the Salt Merit count, per the
  article's own section name); the `len−2` clamp (the cap list's last element is never read).

#### Cooking #2 "Leveling Meals"
- **Wiki:** 11 rows × 10 cells (meal levels 0-109, `{{PlateDisplay|index=|platename=|current=|total=}}`).
  First cells: `0 White — —`, `1 Copper 1 | 15 | 15`, `2 Copper 2 | 27.04 | 42.04`.
- **Source:** `_customBlock_CookingR`, branch `"CookingMenuMealCosts"` (offset 7810866):
  `Math.max(.001,1/Math.max(1,5*m._customBlock_Companions(162)))*Math.pow(10,22*Math.floor((L+1e3)/1111))*(1/Math.min(5,Math.max(1,1+10*p._customBlock_AchieveStatus(233)/100)))*Math.max(.001,Math.pow(Math.max(.58,.8-.22*...("CloudBonus",33)),Math.min(OptionsListAccount[193],Dream[11])))*(10+(L+Math.pow(L,2)))*Math.pow(1.2+.05*L,L)*Math.pow(1+.4*Math.floor((L+1e3)/1111),L)`
  - `L` = `Meals[0][meal]`, save value (the meal's current level; the table's step). The result is the number of the
    meal itself needed to go from `L` to `L+1`.
  - Base (no bonuses): `(10 + L + L²) · (1.2 + 0.05L)^L · (1 + 0.4·floor((L+1000)/1111))^L · 10^(22·floor((L+1000)/1111))`.
    The last two factors are 1 below level 111.
  - Reductions (player state, excluded from a base table): `Companions(162)`, achievement 233, the dream cloud 33
    over `OptionsListAccount[193]` / `Dream[11]`.
- **Check:** L=1: 12 · 1.25 = 15, cumulative 15. L=2: 16 · 1.3² = 27.04, cumulative 42.04. Both match; L=3 gives
  54.12825 and L=16 gives 18,481,152, as the wiki.
- **Status:** *needs a formula the bot lacks* (base formula above). No list input.
- **Proposed shape:** `level` (0..max, the step; the article stops at 109, the game's cap is not in this branch),
  `cost` (to the next level), `cumulative_cost`. The plate names (`White`, `Copper 1` … `Orberal 10`) were not
  traced to the game and would stay presentation.
- **Unlabelled:** `Companions(162)`, `AchieveStatus(233)`, `CloudBonus` 33 and `OptionsListAccount[193]`, `Dream[11]`
  (the inputs of the reductions); the `(L+1000)/1111` step, which first changes the cost at level 111.

#### Divinity #1 "Sacrifice Costs"
- **Wiki:** 51 rows (divines pleased before: 0-50); columns Divines Pleased Before, 1%, 5%, 10%, 25%, 50%, 100%.
  First row: `0 | 1 | 5 | 10 | 25 | 50 | 100`. Rows from 4 on print unrounded decimals.
- **Source:** `_customBlock_Divinity` (inside the Gaming block), branches `"OfferingCost"` and `"OfferingOdds"`
  (offset 10644312):
  `"OfferingCost"==e?(...,s=(20*Math.pow(c.asNumber(a.engine.getGameAttribute("Divinity")[25])+1.3,2.3)*Math.pow(2.2,c.asNumber(...Divinity[25]))+60)*m._customBlock_Divinity("OfferingOdds",t,0),...,2<Divinity[25]&&(s*=Math.pow(Math.min(1.8,Math.max(1,1+u.getServerVarLoad("DivCostAfter3")/100)),Divinity[25]-2)),1>s?1:1e6>s?Math.ceil(s):s)`
  - `n` = `Divinity[25]`, save value (divines pleased so far; the table's step).
  - Odds: `OfferingOdds` maps the offering tier `Divinity[t+26]` 0-5 to 0.01, 0.05, 0.1, 0.25, 0.5, 1 (the columns).
  - `DivCostAfter3`: a server variable (`u.getServerVarLoad`), not in the bundle; it is 40 in the `servervars` map
    of the four save fixtures under `idleon-efficiency-main/tests/fixtures/saves/` (third-party files).
  - Cost = `(20·(n+1.3)^2.3 · 2.2^n + 60) · odds`, times `min(1.8, 1 + DivCostAfter3/100)^(n−2)` when n > 2;
    below 1 → 1; below 1e6 → ceil.
- **Check:** n=0: 96.568 · odds → 1, 5, 10, 25, 49, 97; the wiki prints 50 and 100 in the last two columns
  (does not match; the article's note "First Three Divines Unlock Are Calculated Differently" has no counterpart in
  this branch). n=1: 358.83 · odds → 4, 18, 36, 90, 180, 359; matches. With DivCostAfter3 = 40, n=3 gives
  87 … 8,623 and n=4 gives 42,658.95 before the ceil; both match the wiki.
- **Status:** *needs a new input*: the server variable `DivCostAfter3` (not a CustomList; the bot does not read
  server variables); and *needs a formula the bot lacks* (above).
- **Proposed shape:** `divines_pleased` (0..50), then `cost_1pct`, `cost_5pct`, `cost_10pct`, `cost_25pct`,
  `cost_50pct`, `cost_100pct`; the server value stated beside the table.
- **Unlabelled:** `Divinity[25]`, `Divinity[t+26]` (save slots); the constants 1.3, 2.3, 2.2, 60, 20, the 1.8 cap.

#### Dungeons #0 "Party Chance Multiplier"
- **Wiki:** 10 rows; columns Number of people, Effective droprate. First row: `1 | 1`.
- **Source:** `_customBlock_DungeonStat` (function at 7743793), branch at offset 7746251:
  `if("PartySize"==e)return ...._GenINFO[56].length;if("DropRate_Adjust"==e)return Math.pow(1/Math.max(p._customBlock_DungeonStat("PartySize"),1),.5);`
  Used in every dungeon mob's drop roll, e.g. (offset 4570570)
  `100*c.randomFloat()<40*x._customBlock_TotalStats("Drop_Rarity")*p._customBlock_DungeonStat("DropRate_Adjust")`.
  - Per-player drop multiplier `1/√n`; the wiki's effective droprate is `n · 1/√n = √n`.
  - No list input.
- **Check:** n=1: 1; n=2: 2/√2 = 1.4142. Both match.
- **Status:** *needs a formula the bot lacks* (`√n`). No input list.
- **Proposed shape:** `party_size` (1..10), `drop_rate_adjust` (1/√n), `effective_drop_rate` (√n).
- **Unlabelled:** the maximum party size (10 on the wiki) was not located in this branch.

#### Elemental Sorcerer #0 "Breakpoints"
- **Wiki:** 10 rows × 2 pairs; columns Points, Level (points 1-20). First row: `1 | 88 | 11 | 497`.
- **Source:** `w._customBlock_FamilyBonsuesREAL` (offset 6462697):
  `...ClassFamilyBonuses[0|e];return ...,0==t?x._customBlock_ArbitraryCode5Inputs(""+...FamBonusLz[3],FamBonusLz[1],FamBonusLz[2],Math.max(0,Math.round(i-c.asNumber(...ClassAccountBonus[0|e][1]))),0,0)`
  and its use as talent levels (offset 4051007): `Math.floor(c.asNumber(a.engine.getGameAttribute("DNSM").h.FamBonusQTYs.h[68]))`.
  - `CustomLists.ClassFamilyBonuses[34]` = `+{_LV_FOR_ALL|TALENTS_ABOVE_LV_1`, `20`, `350`, `decay`.
  - `CustomLists.ClassAccountBonus[34][1]` = 69 (level offset).
  - Bonus = `decay(20, 350, level − 69)` = `20·x/(x+350)`, `x = round(level − 69)`; talents gain `floor(bonus)`.
- **Check:** 1 point: x=19 → 1.03 (x=18 → 0.98), level 88; matches. 2 points: x=39 → 2.005, level 108; matches.
  Rows up to 13 match with `floor`. From 14 on the wiki's levels are the first at which the bonus rounds to the
  point at two decimals (14 → 885, 19 → 6,685, 20 → 1,399,719 where the bonus is 19.995); with the game's `floor`
  the levels are 886, 1,119, 1,469, 2,053, 3,219, 6,719 for 14-19, and 20 is never reached (the curve's limit).
  Whether `FamBonusQTYs[68]` is stored already rounded was not established.
- **Status:** *computable from data the bot holds*: `ClassFamilyBonuses` and `ClassAccountBonus` are read by
  `GameClassRepo` (`repos/misc/game_class_repo.py`); the curve is `decay` in `models/formula.py`
  (`Scaling(func="decay", x1=20, x2=350).at(level − 69)`).
- **Proposed shape:** per class with a family bonus: `points` (1..19, or up to `x1−1` for `decay`),
  `class_level_required` = least level with `floor(decay(level − offset)) ≥ points`. Generalises to every
  `decay` family bonus.
- **Unlabelled:** none; the wiki's 20th row reflects display rounding, not a reachable value.

#### Gaming #2 "Imports" (Elegant Seashell ranks)
- **Wiki:** 6 rows of 3 cells (ranks 0-39); cell `Rank r | Total: N To Rank Up: D`. First row:
  `Rank 0 Total 11 / 11`, `Rank 1 Total 11 / 11`, `Rank 2 Total 55 / 44`.
- **Source:** `_customBlock_GamingStatType`, branch `"ShellRankREQ"` (offset 10634102):
  `"ShellRankREQ"==e?0>=t?0:(15*t+Math.pow(5*t,1.2))*Math.pow(1.25,t)-17`
  and the rank-up test (offset 10191906): `GamingSprout[28][1]>=m._customBlock_GamingStatType("ShellRankREQ",GamingSprout[28][2]+1,0)`.
  - `t` = the rank; `GamingSprout[28][1]` = plants evolved, `GamingSprout[28][2]` = current rank (save values).
  - Evolutions needed for rank r = `ceil((15r + (5r)^1.2) · 1.25^r − 17)`. No list input.
- **Check:** r=1: 10.37 → 11; r=2: 54.64 → 55, difference 44. Both match (the wiki's "Rank 0" cell repeats rank 1's
  figure). r=39: 6,890,064.4 → 6,890,065, as the wiki.
- **Status:** *needs a formula the bot lacks* (above). No input list.
- **Proposed shape:** `rank` (1..39+), `evolutions_total`, `evolutions_from_previous`.
- **Unlabelled:** `GamingSprout[28]` (save slot, three fields).

#### Gaming #3 "Imports" (Bog Log guesses)
- **Wiki:** 11 rows; columns Guess #, Time, Chance. First row: `1 | 1 Hour | 0.9`.
- **Source:** the Log minigame in the Gaming actor (offsets 10429273, 10430465):
  `for(var n=0|c.asNumber(a.engine.getGameAttribute("CustomLists").h.RandoListo2[6][0|Math.min(c.asNumber(e._GenINFO[52]),9)]);i<n;){...e._DN1=c.randomInt(0,9)...}` (death cards among 10)
  and on a star: `e._GenINFO[37]=...+3600*c.asNumber(...RandoListo2[7][0|Math.max(0,Math.min(c.asNumber(e._GenINFO[52]),12))]),e._GenINFO[52]=Math.round(...+1)`.
  - `r` = `_GenINFO[52]`, the round (0 at the first guess).
  - Death cards: `CustomLists.RandoListo2[6][min(r, 9)]` = 1, 1, 1, 2, 3, 4, 5, 7, 8, 9; 10 cards
    (`randomInt(0,9)`), so chance = `1 − deaths/10`.
  - Time won: `CustomLists.RandoListo2[7][min(r, 12)]` hours = 1, 1, 2, 3, 5, 8, 12, 24, 36, 72, 96, 96, 120.
- **Check:** guess 1 (r=0): 1 death → 0.9, 1 hour; guess 2 (r=1): 0.9, 1 hour. Both match; guesses 3-10 also match
  (2 h … 3 days; 0.9 … 0.1). Guess 11: the lists give 0.1 and 96 hours; the wiki prints "None." and 1.0
  (does not match; no end of the game at round 10 was located).
- **Status:** *computable from data the bot holds*: `RandoListo2` is read by `RandoListo2Repo`
  (`repos/misc/rando_listo2_repo.py`); entries 6 and 7 carry no name in `overrides/tables/randolisto2.toml`.
  The chance is `1 − n/10` (no `scaling.py` curve needed).
- **Proposed shape:** `guess` (1..13), `death_cards`, `chance`, `hours_won`.
- **Unlabelled:** `RandoListo2[6]` and `[7]` (unnamed entries); the clamps 9 and 12 (rounds past them reuse the last
  value).

#### Giant Monsters #1 "Giant Spawn Chances" (0-15)
- **Wiki:** 16 rows; columns Spawn Count, Spawn Chance, Displayed Value. First row: `0 | 0.006666666667 | 1 in 150`.
- **Source:** `x._customBlock_ArbitraryCode`, branch `"GiantMob"` (offset 4019378):
  `"GiantMob"==e)return 5<p._customBlock_prayersReal(5,0)?5>c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[57])?1/((100+50*Math.pow(OptionsListAccount[57]+1,2))*(1+p._customBlock_prayersReal(18,1)/100))*(1+(p._customBlock_Shrine(6)+...AlchVials.h.GiantMob)/100):1/(2*Math.pow(n+1,1.95)*(1+prayersReal(18,1)/100)*Math.pow(n+1,1.5+n/15))*(1+(Shrine(6)+AlchVials.GiantMob)/100):0`
  - `n` = `OptionsListAccount[57]`, save value (giants spawned so far; the table's step).
  - Base chance: `1/(100 + 50(n+1)²)` for n < 5; `1/(2(n+1)^1.95 · (n+1)^(1.5+n/15))` from 5.
  - Zero unless prayer 5 (Tachion of the Titans) is equipped; prayer 18's curse, Shrine 6 and the `GiantMob` vial
    modify it (excluded from a base table).
  - Displayed on the stats page as `NotateNumber(1/chance, "Big")` (offset 6639828).
- **Check:** n=0: 1/150 = 0.0066667; n=1: 1/300 = 0.0033333. Both match (n=5: 0.000568806, "1 in 1.76k", as the wiki).
- **Status:** *needs a formula the bot lacks* (two-piece formula above). No input list.
- **Proposed shape:** `spawn_count` (0..30), `spawn_chance`, `one_in` (1/chance).
- **Unlabelled:** `OptionsListAccount[57]`; the display rounding of `NotateNumber("Big")` was not traced (the wiki's
  `k` figures equal `ceil(1/chance/1000)`).

#### Giant Monsters #2 "Giant Spawn Chances" (16-30)
- **Wiki:** 15 rows; same columns. First row: `16 | 0.00000138497641 | 1 in 723k`.
- **Source:** as Giant Monsters #1, the `n ≥ 5` piece.
- **Check:** n=16: 1/(2·17^1.95·17^(1.5+16/15)) = 1.38497641e-6 (1/chance = 722,034, shown as 723k);
  n=17: 8.823434971e-7 (1,133,345 → 1134k). Both match.
- **Status:** *needs a formula the bot lacks* (as #1).
- **Proposed shape:** one table with Giant Monsters #1 (`spawn_count` 0..30).
- **Unlabelled:** as #1.

#### Killroy's Slaughterhouse #3 "Killroy Prime"
- **Wiki:** 51 rows × 5 pairs; cells Total Kills, Multiplier (first million kills, each multiplier step).
  First row: `0 | 1.00x | 1 | 1.01x | 6 | 1.02x | 16 | 1.03x | 32 | 1.04x`.
- **Source:** `_customBlock_RiftStuff`, branch `"KillroyDMG"` (offset 10669458):
  `for(...DeathNoteMobs.length...)o+=c.asNumber(u.h[_]),i.h.KilRoDmg=o ... o=Math.floor(Math.pow(c.asNumber(a.engine.getGameAttribute("DNSM").h.KilRoDmg),.4)),i.h.KilRoDmg=o`
  - Total kills = Σ `KRbest[mob]` (save map) over every mob in `CustomLists.DeathNoteMobs`.
  - `KillroyDMG = floor(total^0.4)`. Displayed (offset 8852184) as `round(100·(1 + KillroyDMG/100))/100`.
  - Applied to damage (offset 4087204) as `1 + max(0, min(2, KillroyDMG/100))`: capped at 3.00x.
- **Check:** 1 kill → 1 → 1.01x; 6 kills → floor(2.05) = 2 → 1.02x. Both match; every threshold of the first two
  rows (16, 32, 56, 89, 130, 182, 243) and the last (998,124 → 3.51x) matches. Rows above 3.00x are the display;
  the damage cap of 3.00x is reached at 565,686 kills (200^2.5).
- **Status:** *needs a formula the bot lacks* (`floor(kills^0.4)`). `DeathNoteMobs` is read by `DeathNoteRepo`
  but only defines which kills count; no list value enters the table.
- **Proposed shape:** `multiplier_pct` (0..251), `kills_required` (least integer k with `floor(k^0.4) ≥ p`),
  `multiplier` = 1 + p/100, `applies_to_damage` (false above 200).
- **Unlabelled:** none in the formula.

#### Killroy's Slaughterhouse #4 "Killroy Prime"
- **Wiki:** 11 rows of `{{Sources/datarow}}` (row template), e.g. `1 HR Time Candy | Killroy's Skull Shop | Killroy's Slaughterhouse#Skull Shop Killroy | Skull Shop`.
  The heading is inherited from the section above; the rows are item sources (Skull Shop stock and Room drops), not
  a derived table.
- **Source:** not a formula. The Skull Shop items are the list `SkullShopDesc` (read by `SkullShopRepo`,
  `repos/misc/skull_shop_repo.py`); the Room drops were not traced here.
- **Check:** not applicable.
- **Status:** *not found* as a formula table (misfiled in this group; belongs with the item-source tables).
- **Proposed shape:** none here; the item-source generator covers it.
- **Unlabelled:** none.

#### Sailing #0 "Slot Unlock Costs"
- **Wiki:** 2 rows (Captain Slots, Ship Slots) × slots 2-20. First row: `Captain Slots | 69 | 262 | 734 | …`.
- **Source:** `_customBlock_Sailing`, branch `"NewCaptBoatSlot"` (offset 10584442):
  `"NewCaptBoatSlot"==e)return 0==t?(60*i+15*Math.pow(i,2.2))*Math.pow(1.52,i)*.6:(60*i+15*Math.pow(i,2.25))*Math.pow(1.55,i)`
  - `t` = 0 captain, 1 boat; `i` = slot index from 0 (slot 2 is `i = 1`).
  - Paid in gold bars when `Sailing[1][0] >= cost` (offset 10138242), so the integer needed is `ceil(cost)`.
  - No list input.
- **Check:** captain slot 2: (60 + 15)·1.52·0.6 = 68.4 → 69; slot 3: 261.89 → 262. Ship slot 2: 116.25 → 117;
  slot 3: 459.72 → 460. All match.
- **Status:** *needs a formula the bot lacks* (two curves above). No input list.
- **Proposed shape:** `slot` (2..20), `captain_slot_cost`, `ship_slot_cost` (each `ceil` of the formula).
- **Unlabelled:** the factor `.6` on the captain curve.

#### Upgrade Vault #2 "Increasing Bonus"
- **Wiki:** 8 rows; columns Upgrade's Level, Bonus Amount (prose per level band) for Cooking Knowledge; a header row
  states the multiplier `1 + floor(L/25)·0.2`. First row: `First 25 | Nothing changes.`
- **Source:** `_customBlock_Summoning`, branch `"VaultUpgBonus"`, row 60 (offset 10768068):
  `60==t?(UpgVault[60]*UpgradeVault[60][5]+(Math.max(0,L-25)+(Math.max(0,L-50)+(2*Math.max(0,L-100)+(3*Math.max(0,L-200)+(5*Math.max(0,L-300)+(7*Math.max(0,L-400)+10*Math.max(0,L-450))))))))*(1+Math.floor(L/25)/5)*(1+m._customBlock_Summoning("VaultUpgBonus",61,0)/100)`
  - `L` = `UpgVault[60]`, save value (the level; the table's step).
  - `CustomLists.UpgradeVault[60][5]` = 2 (per-level bonus); row 60 is `Cooking_Knowledge`, max level 500 (column 4).
  - Band extras (constants in code): +1 above 25, +1 above 50, +2 above 100, +3 above 200, +5 above 300,
    +7 above 400, +10 above 450, per level. Vault row 61's bonus multiplies the result.
  - Row 0 has the same shape with only the 25/50/100 extras.
- **Check:** 1-25: 2 per level, no extra; matches "Nothing changes". 25-50: 3 per level (1 more); matches.
  50-100: 4 per level, 2 more than base; the wiki says "3% Additional In Total" (does not match; the later rows, e.g.
  100-200 = 6 per level, "4% additional", match).
- **Status:** *computable from data the bot holds* for the per-level base (`UpgradeVault`, read by
  `UpgradeVaultRepo`, `repos/misc/upgrades/upgrade_vault_repo.py`); *needs a formula the bot lacks* for the band
  extras and the `floor(L/25)/5` multiplier (constants in code, not a `scaling.py` curve).
- **Proposed shape:** `level` (0..500, or the band starts 0, 25, 50, 100, 200, 300, 400, 450), `bonus_per_level`,
  `band_multiplier` (1 + floor(L/25)/5), `total_bonus`.
- **Unlabelled:** `UpgradeVault[60]` columns 3, 6, 7, 8 (`0`, `3300`, `0`, `0`); the vault indices with plain
  per-level bonus listed in the same branch, which include `999` twice (no row 999 exists).


## Appendix F — The Caverns (W2)

Build 1.22. `CL` = `a.engine.getGameAttribute("CustomLists").h`; `GA(x)` = `a.engine.getGameAttribute(x)`; `H("X",t,i)` = `m._customBlock_Holes("X",t,i)`. Save `Holes[9]` is one resource bank read by position: slots 0-9 are the ten sediments (`Holes[9][3]` is paid for the Mythril bell method in `BellUpgAfford`), 10-19 the harp notes (`HarpNewNote_Cost` glyph `HolesInfo[29][0].charAt(10+n)`), 20-29 the rupies (`CanWeAfford_Jar` pays `Holes[9][20+n]`), 30+ the fountain waters. Resource names are never text in the game: each is one glyph of `HolesInfo[29][0]`.

Existing repositories read only two HolesInfo entries: `HoleBuildingRepo` reads `[40]`, `BellBonusRepo` reads `[59]`. `BellActionRepo` and `HarpNotesRepo` declare no section (hand tables in `overrides/tables/hole_tables.toml`). `SummonEnemies` is read by no repository.

### HolesInfo index table

| Index | Entries | What it holds (bundle use / matched wiki table) | Read by |
|---|---|---|---|
| 0 | 60 | x/y offsets of cavern UI images, `[2n]`,`[2n+1]` by cavern | — |
| 1 | 30 | bar width offsets indexed by `H("CavernsOwned")` | — |
| 2 | 18 | Cosmo upgrade node x/y, group 0 (`HolesInfo[2+g]`); tail overwritten to `"1200"` beyond `CosmoUpgCoded` | — |
| 3 | 24 | Cosmo upgrade node x/y, group 1 | — |
| 4 | 24 | Cosmo upgrade node x/y, group 2 | — |
| 5-7 | 18/24/24 | near-copies of 2-4; no literal or computed reference reaches them | — |
| 8-19 | 2..8 | Cosmo enhancement pip offsets, `HolesInfo[7+EnhanceMaxLV+4g][2k]` | — |
| 20 | 8 | villager descriptions (`Explorer_@___@_Each_LV...`), drawn by villager tab | — |
| 21 | 10 | `SedimentMax`: rock to clear per sediment (save `Holes[9][n]` starts at `-HolesInfo[21][n]`) and the sediment cap multiplier `(1+HolesInfo[21][t]/100)` — Shallow Caverns #0 | — |
| 22 | 6 | glyph per sediment bar tier `floor((Holes[8][r]+5)/20)` | — |
| 23 | 120 | 30 click rectangles (4 values each) for cavern entrances | — |
| 24 | 13 | titles of skilling nodes and monuments (`THE_MOTHERLODE`, `MONUMENT_OF_BRAVERY`...) | — |
| 25 | 4 | "…_Efficency_needed:" labels per skilling node | — |
| 26 | 4 | monster ids of the skilling nodes (`Motherlode`, `Bug14`...), used to set their `Defence` | — |
| 27 | 4 | layer prefixes (`LAYER_`, `HIVE_`, `TRUNK_`, `DEPTH_`) | — |
| 28 | 16 | Den amplifier name/description pairs — Shallow Caverns #2 | — |
| 29 | 1 | glyph string, one character per `Holes[9]` resource slot | — |
| 30 | 8 | monument hour thresholds — Bravery/Justice/Wisdom "Unlocks by Hours" | — |
| 31 | 46 | monument hour unlock texts, 8 per monument (`n+8*monument`) — same tables | — |
| 32 | 58 | monument reward texts, 10 per monument (`n+10*monument`); `Monument_4..6` placeholders — "Rewards" tables | — |
| 33 | 24 | `Bravery_EnemyName` by wave — Shallow Caverns #9 | — |
| 34 | 25 | Bravery enemy line by wave, clamped to the last — Shallow Caverns #9 | — |
| 35 | 10 | Bravery defeat line, `randomInt(0,9)` — Shallow Caverns #7 | — |
| 36 | 20 | Bravery run-away line, `randomInt(0,18)` — Shallow Caverns #8 | — |
| 37 | 60 | `MonumentROGbonuses`: per-level value (<30) or decay cap (>=30), 10 per monument — "Rewards" tables | — |
| 38 | 8 | villager sprite frame per villager (`DummyNumber5` for `tribesman`) | — |
| 39 | 7 | value pushed per villager for the `tribedown` actor | — |
| 40 | 106 | `BuildCost`: building display order | `HoleBuildingRepo` |
| 41 | 6 | monument names (`Bravery`, `Justice`, `Wisdom`, `Compassion`, `Type5`, `Type6`) for AFK text | — |
| 42 | 12 | `BellCosts`: base cost per bell improvement method (first 6 used) | — |
| 43 | 1 | `"lol"`; not referenced | — |
| 44 | 1 | glyph string (Justice action letters; harp note glyph) | — |
| 45 | 7 | harp string strum effect and LV bonus text — Glowshroom Tunnels #0 | — |
| 46 | 1 | glyph string, one character per harp string type (its name glyph) | — |
| 47 | 7 | `HarpStringLVbonus` per string level | — |
| 48 | 24 | Lamp wish icon x/y (12 pairs) | — |
| 49 | 17 | measurement icon glyph — Minau #0 | — |
| 50 | 17 | `CanWeAffordMeasurement`: cost resource slot in `Holes[9]` — Minau #0 | — |
| 51 | 17 | glyph per measurement drawn at x=369 | — |
| 52 | 17 | `MeasurementBonusTOTAL`: index into `[53]` — Minau #0 | — |
| 53 | 13 | measurement multi-stat names — Minau #0 | — |
| 54 | 17 | measurement bonus text — Minau #0 | — |
| 55 | 17 | `MeasurementBaseBonus` (`TOT` suffix selects the `x*lv/(100+lv)` form) | — |
| 56-58 | 9/12/12 | `EnhanceMaxLV` per Cosmo group (`HolesInfo[56+t][i]`) | — |
| 59 | 14 | `BellBonuss` | `BellBonusRepo` |
| 60 | 6 | bell improvement method text — Shallow Caverns #11 | — |
| 61 | 6 | `BellMethodsQTY` multiplier per method | — |
| 62 | 90 | Justice cases — Glowshroom Tunnels #6 | — |
| 63 | 17 | Justice NPC names — Glowshroom Tunnels #6 | — |
| 64 | 8 | jar y offset by `JarAesthetic` | — |
| 65 | 10 | jar type description — Underground Overgrowth #1 | — |
| 66 | 10 | jar production bar image number (`PetTerritoryBar<n>.png`) | — |
| 67 | 40 | `JarCollectibleBonus` — Underground Overgrowth #2 | — |
| 68 | 20 | cavern names (Bolaia study list) — Bolaia #0 | — |
| 69 | 18 | Bolaia study bonus text — Bolaia #0 | — |
| 70 | 20 | `StudyBolaiaBonuses` per level — Bolaia #0 | — |
| 71 | 19 | `GambitBonuses` — Underground Overgrowth #6 | — |
| 72 | 44 | Wisdom board card-slot order (chosen when `GenINFO[205]`≠0) | — |
| 73 | 44 | Wisdom board card-slot order (chosen when `GenINFO[205]`=0) | — |
| 74 | 44 | a third slot order; not referenced | — |
| 75 | 10 | fountain glyph per water | — |
| 76 | 5 | `Holes2`: fountain upgrades that cannot be marbleized (`"g_i"`, `CanWeBUY_Marbleize`) | — |

Monument blocks inside 30/31/32/37: monument 0 = Bravery (Shallow Caverns), 1 = Justice (Glowshroom Tunnels), 2 = Wisdom (Underground Overgrowth), per `[41]`.

---

#### The Caverns/Bolaia #0 "Bolaia, Student of Cavern Lore"
- **Source:** `CustomLists.HolesInfo[68]` (name), `[69]` (text), `[70]` (per-level value), joined by position. Status: *new repository*.
- **Evidence:** wiki `The Well || You only lose 25% sediment when bar expanding instead of 50% Also, +(10 per lvl)% Bucket Fill Rate per Bar Expansion`; game `[68][0]="THE_WELL"`, `[69][0]="You_only_lose_25%_sediment_when_bar_expanding_instead_of_50%_Also,_+{%_Bucket_Fill_Rate_per_Bar_Expansion"`, `[70][0]="10"`.
- **Rows:** game 20 names / 18 texts / 20 values (`[68][18..19]="BRUH"`, `[70][18..19]="0"`); wiki 15 (The Well … Temple). Game rows 15-17 (`FOUNTAIN`, `TRENCH`, `THE_COVE`) are not on the wiki.
- **Proposed repository:** `BolaiaStudyRepo`, model `BolaiaStudy`, category `Worlds/5/Hole`, key cavern position (string of index; names repeat as `BRUH`).
- **Columns:**

| Pos | Field | Type | Wiki column | Sample |
|---|---|---|---|---|
| [68][i] | cavern | DisplayText | Cavern | `THE_WELL` |
| [69][i] | description | DisplayText | Bonus | `…+{%_Bucket_Fill_Rate_per_Bar_Expansion` |
| [70][i] | bonus_per_level | Numeric | Bonus ("10 per lvl") | `10` |

- **Unlabelled:** none. The bundle's `StudyBolaiaBonuses` gives `level*[70][t]`, except t=3 `min(32,12+level*[70][3])` and t=9 `50+level*[70][9]`; `{` renders the bonus, `}` renders `1+bonus/100` (so `[70][2]=5` shows as the wiki's "0.05x per level"). Study requirement `4000*1.25^lvl*1.5^floor(t/5)` is `StudyReqForBolaia` (code).

#### The Caverns/Glowshroom Tunnels #0 "Glowshroom Tunnels" (Letter Strings)
- **Source:** `CustomLists.HolesInfo[45]` (effect and LV bonus text, split at `_@_LV_bonus:_`), `[47]` (LV bonus per level). Letter and name are glyphs, not text. Status: *new repository*.
- **Evidence:** wiki `[[File:C String Letter.png]] || [[File:Note String.png]] || Creates X of the note you're tuned to! || +% Harp Note Gain`; game `[45][0]="Creates_{_of_the_note_you're_tuned_to!_@_LV_bonus:_+}%_Harp_Note_Gain"`, `[47][0]="10"`.
- **Rows:** game 7; wiki 7. Game row 6 is placeholder text (`AijowfWE_wjioaef…`); wiki shows it as `N/A`.
- **Proposed repository:** `HarpStringRepo`, model `HarpString`, category `Worlds/5/Hole`, key index.
- **Columns:**

| Pos | Field | Type | Wiki column | Sample |
|---|---|---|---|---|
| [45][i] before `_@_LV_bonus:_` | strum_effect | DisplayText | Strum Effect | `Creates_{_of_the_note_you're_tuned_to!` |
| [45][i] after `_@_LV_bonus:_` | level_bonus | DisplayText | LV Bonus | `+}%_Harp_Note_Gain` |
| [47][i] | level_bonus_per_level | Numeric | — | `10` |

- **Unlabelled:** Letter — drawn from `GA("Number2Letter")[13+i]` in a symbol font; Name — `HolesInfo[46][0].charAt(i)`, a glyph. Neither is text in the game; the wiki shows both as images.

#### The Caverns/Glowshroom Tunnels #3 "Glowshroom Tunnels" (Kills Required and Monarch HP)
- **Source:** computed in code: `MushKillsLeft` and `MonarchHP`. Status: *computed in code*.
- **Evidence:** wiki `1 || 17000 || 750000000000`; game `if("MonarchHP"==e)return 1e11*Math.pow(7.5,N(GA("Holes")[11][26]))`, `if("MushKillsLeft"==e)return Math.max(0,5e3*Math.pow(3.4,N(GA("Holes")[11][26]))-N(GA("Holes")[11][27]))` → n=1: 17000, 7.5e11.
- **Rows:** wiki 21 (opals 0-20); game unbounded.
- **Proposed repository:** none; the rows are the two formulas over `Holes[11][26]`.
- **Columns:** Opals Obtained = `Holes[11][26]`; Kills = `5000*3.4^n`; Monarch HP = `1e11*7.5^n`.
- **Unlabelled:** none.

#### The Caverns/Glowshroom Tunnels #4 "Glowshroom Tunnels" (Justice Unlocks by Hours)
- **Source:** `CustomLists.HolesInfo[30]` (hours) and `[31][8..15]` (text, `n+8*1`). Status: *new repository*.
- **Evidence:** wiki `1 || Start with X coins`; game `[30][0]="1"`, `[31][8]="Start_with_$_coins"`.
- **Rows:** game 8; wiki 8.
- **Proposed repository:** `MonumentUnlockRepo` (one repository for all three monuments), model `MonumentUnlock`, category `Worlds/5/Hole`, key `monument:position` (`1:0`).
- **Columns:**

| Pos | Field | Type | Wiki column | Sample |
|---|---|---|---|---|
| block | monument | DisplayText (`[41][m]`) | — | `Justice` |
| [30][n] | hours_required | Count | Hours | `1` |
| [31][n+8m] | description | DisplayText | Bonus | `Start_with_$_coins` |

- **Unlabelled:** none. Placeholders: `$` → `H("J_StartCoins")`, `#` → `H("W_attempts")`, `{`/`}` → `Bravery_MinDMG`/`Bravery_MaxDMG`, `~` → `"`.

#### The Caverns/Glowshroom Tunnels #5 "Glowshroom Tunnels" (Justice Monument Dialogue)
- **Source:** dialogue in code: two literals in the Justice run-end handler, chosen by whether any reward was collected (`NoRewards!` flag). Status: *dialogue in code*.
- **Evidence:** wiki `So uh... I guess I should've saved at least SOMETHING for retirement eh? Maybe next time... || No Retirement Chests`; game `e._GenINFO[75]="So_uh..._I_guess_I_should've_saved_at_least_SOMETHING_for_retirement_eh?_Maybe_next_time..."` under `Object.prototype.hasOwnProperty.call(e._GenINFO[143].h,"NoRewards!")`.
- **Rows:** game 2; wiki 2.
- **Proposed repository:** none from a section; the two strings live in code.
- **Columns:** Dialogue = the literal; Ending = the branch (`NoRewards!` set → no chests).
- **Unlabelled:** none.

#### The Caverns/Glowshroom Tunnels #6 "Glowshroom Tunnels" (List of all NPC interactions)
- **Source:** `CustomLists.HolesInfo[62]` (cases, `|`-separated) and `[63]` (NPC names, indexed by field 0). Status: *new repository*.
- **Evidence:** wiki `Little Timmy || Can I has X coins pwease? || -1x Court Coins +2x Popularity || - 1x Popularity`; game `[62][0]="0|Can_I_has_{_coins_pwease?|c-1.h2|h-1|ch|coincheck"`, `[63][0]="Little_Timmy"`.
- **Rows:** game 90; wiki 85.
- **Proposed repository:** `JusticeCaseRepo`, model `JusticeCase`, category `Worlds/5/Hole`, key index.
- **Columns:**

| Pos | Field | Type | Wiki column | Sample |
|---|---|---|---|---|
| 0 | npc (→ `[63]`) | DisplayText | Name | `0` → `Little_Timmy` |
| 1 | text | DisplayText | Possible Text | `Can_I_has_{_coins_pwease?` |
| 2 | approve_effects | str | Approve icon column | `c-1.h2` |
| 3 | reject_effects | str | Reject icon column | `h-1` |
| 4 | scaled_currencies | str | the "x" on each number | `ch` |
| 5 | approve_check | str | Notes ("Can approve without the necessary coins") | `coincheck` |

- **Unlabelled:** effect letters `c`, `h`, `m`, `d`, `r` — the bundle reads them per letter in `JusticeAccept`; the wiki pairs them with Court Coins, Popularity, Mental Health, Dismissals and Retirement Chest (`popcheck` guards `h`, `chestcheck` guards `r`, `dismisscheck` guards `d`). Field 4: a letter present multiplies that currency by `ceil((case+1)/5)` (`indexOf(t)` then `*Math.ceil((GenINFO[131]+1)/5)`); `c` for `THE_HARBINGER` gets a further multiplier. Field 5 values: `no`, `coincheck`, `popcheck`, `chestcheck`, `dismisscheck`. `[63][1]` is spelled `Reainmated_Hand`; the wiki writes Reanimated Hand.

#### The Caverns/Glowshroom Tunnels #7 "Glowshroom Tunnels" (Thanks)
- **Source:** not in the game's data (wiki contributor credits). Status: *not in the game's data*.
- **Evidence:** wiki `Corndag, James Jenkins, Sheepie, Irineu, JustSlaw, Shirov2, CatsHQ`; no game row.
- **Rows:** wiki 2; game 0.
- **Proposed repository:** none.
- **Columns:** —
- **Unlabelled:** —

#### The Caverns/Glowshroom Tunnels #8 "Glowshroom Tunnels" (Rewards from Judging)
- **Source:** `CustomLists.HolesInfo[32][10..19]` (text) and `[37][10..19]` (value or cap); the `+1 Opal` row is a code literal (`10==DN2?…"+1_Opal"`). Status: *new repository*.
- **Evidence:** wiki `x Artifact Find Chance || Multiplicative || Wave 1+ || Decay || 6x`; game `[32][12]="}x_Artifact|Find_Chance"`, `[37][12]="500"` (≥30 → decay; `1+500/100` = 6x).
- **Rows:** game 10 + opal; wiki 11.
- **Proposed repository:** `MonumentRewardRepo` (all three monuments), model `MonumentReward`, category `Worlds/5/Hole`, key `monument:position` (`1:2`).
- **Columns:**

| Pos | Field | Type | Wiki column | Sample |
|---|---|---|---|---|
| block | monument | DisplayText (`[41][m]`) | — | `Justice` |
| [32][n+10m] | description | DisplayText | Bonus | `}x_Artifact|Find_Chance` |
| [37][n+10m] | value | Numeric | Cap (decay rows) | `500` |
| derived | scale_type | Flag | Scale Type | `value<30` → Linear, else Decay |

- **Unlabelled:** none. Buff Type is the wiki's own classification, not in the data. Can Appear At is computed in code: Justice rolls `randomInt(0, min(9, 2+min(1,w/11)+min(3,w/16)+min(3,floor(rand^2*w/25))))`, w = `GenINFO[131]`. The decay form is `0.1*ceil(lv/(250+lv)*10*value)`.

#### The Caverns/Minau #0 "Measurements"
- **Source:** `CustomLists.HolesInfo[49]`-`[55]`, joined by position. Status: *new repository*.
- **Evidence:** wiki `1 || [[File:Opal.png]] || +% Villager EXP Gain || [[Tome]] Score || Mythril`; game `[54][0]="+{%_VILLAGER|EXP_GAIN"`, `[52][0]="3"` → `[53][3]="TOME_SCORE"`, `[50][0]="3"` (`Holes[9][3]`, Mythril), `[55][0]="45TOT"`.
- **Rows:** game 17 (`MeasurementsOwned` caps at 17); wiki 16. Game row 16 `+{%_FOUNTAIN|COINS_VALUE` is not on the wiki.
- **Proposed repository:** `MeasurementRepo`, model `Measurement`, category `Worlds/5/Hole`, key index. `[53]` may be carried as a lookup inside the model rather than its own repository.
- **Columns:**

| Pos | Field | Type | Wiki column | Sample |
|---|---|---|---|---|
| index | level | Count (index+1) | Level | `1` |
| [54][i] | description | DisplayText | Bonus | `+{%_VILLAGER|EXP_GAIN` |
| [52][i] → [53] | multi_stat | DisplayText | Multi Stat | `TOME_SCORE` |
| [50][i] | cost_resource | Numeric (`Holes[9]` slot) | Cost | `3` |
| [55][i] | base_bonus | str | — | `45TOT` |

- **Unlabelled:** `[49][i]` icon glyph (`雕`); `[51][i]` glyph drawn at x=369 (`誇`). `[53][5]="IDK_YET"`, `[53][11..12]="7","3"`. Cost resource names are glyphs (`HolesInfo[29][0].charAt([50][i])`); the name itself is not text in the game. `MeasurementCost` (code) = `(250+50*lv)*1.6^(t-6*floor(t/10))*1.1^lv / (1+Fountain_BonTOT(2,14)/100)`. `TOT` in `[55]`: `(1+Cosmo)*(value*lv/(100+lv))`, otherwise `value*lv`. `[52]=10` draws the stat in brackets `[`…`\`.

#### The Caverns/Shallow Caverns #0 "Shallow Caverns" (Sediments)
- **Source:** `CustomLists.HolesInfo[21]` (rock to clear). Sediment names are not in the game's data (glyphs `HolesInfo[29][0].charAt(0..9)`). Status: *new repository*.
- **Evidence:** wiki `{{Icons|Goldust|text=Goldust}} ||| Clear 50 {{Icons|Rock Layer}}`; game `[21][1]="50"`, and `GA("Holes").push(GA("DummyList2"))` after `DummyList2.push(-1*N(CL.HolesInfo[21][n]))`.
- **Rows:** game 10; wiki 10.
- **Proposed repository:** `SedimentRepo`, model `Sediment`, category `Worlds/5/Hole`, key index.
- **Columns:**

| Pos | Field | Type | Wiki column | Sample |
|---|---|---|---|---|
| [21][i] | rock_to_clear | Count | Rocks to Unlock | `50` |

- **Unlabelled:** the same number also multiplies the cap: `SedimentMax = 100*1.5^Holes[8][t]*(1+HolesInfo[21][t]/100)`. Name column: not in the game's data.

#### The Caverns/Shallow Caverns #1 "Shallow Caverns" (Cost of Opals in Gravel)
- **Source:** computed in code: `WellOpal_cost`. Status: *computed in code*.
- **Evidence:** wiki `4 || 1042`; game `if("WellOpal_cost"==e)return …s=(1+(3*N(GA("Holes")[11][9])+Math.pow(N(GA("Holes")[11][9]),2)))*Math.pow(3.5+N(GA("Holes")[11][9])/10,N(GA("Holes")[11][9]))…1==GA("Holes")[11][9]?6:2==GA("Holes")[11][9]?60:Math.floor(…)` → n=3: 1042. Paid from `Holes[9][0]` (`CanWeAfford_Well`), Gravel.
- **Rows:** wiki 18 (opals 1-18); game unbounded.
- **Proposed repository:** none; formula over `Holes[11][9]` with overrides n=1→6, n=2→60, floored below 1e9.
- **Columns:** Opal = `Holes[11][9]+1`; Cost = the formula.
- **Unlabelled:** none.

#### The Caverns/Shallow Caverns #2 "Shallow Caverns" (Amplifiers)
- **Source:** `CustomLists.HolesInfo[28]` (name, description pairs); Score and Max Level computed in code (`AmpMulti`, `AmpStoneMAX`). Status: *new repository*.
- **Evidence:** wiki `Bigger Bite || Hounds now have a base attack value of X || +0.11x || 100`; game `[28][0]="BIGGER_BITE"`, `[28][1]="Hounds_now_have_a_base_attack_value_of_{"`; `AmpMulti` term `11*N(GA("Holes")[12][0])/100`; `AmpStoneMAX` returns `100` for t=0.
- **Rows:** game 8 pairs; wiki 8.
- **Proposed repository:** `DenAmplifierRepo`, model `DenAmplifier`, category `Worlds/5/Hole`, key index.
- **Columns:**

| Pos | Field | Type | Wiki column | Sample |
|---|---|---|---|---|
| [28][2i] | name | DisplayText | Name | `BIGGER_BITE` |
| [28][2i+1] | description | DisplayText | Buff | `Hounds_now_have_a_base_attack_value_of_{` |

- **Unlabelled:** none in the list. Score per level (11, 9, 8, 10, 8, 7, 10, 7 ÷100) and max level (`2→20, 4→30, 5→20, 6→24, 7→40, else 100`) exist only in code. `[28][6]="BIGGER_BOW_WOW"`; the wiki writes Bigger Bow Bow.

#### The Caverns/Shallow Caverns #3 "Shallow Caverns" (Score Requirements)
- **Source:** computed in code: `HoundNextOpalScoreReq`. Status: *computed in code*.
- **Evidence:** wiki `2 || 3258`; game `if("HoundNextOpalScoreReq"==e)return 12*(150+(30+N(GA("Holes")[7][2]))*N(GA("Holes")[7][2]))*Math.pow(1.5,N(GA("Holes")[7][2]))` → n=1: 3258.
- **Rows:** wiki 50 (two column pairs × 25); game unbounded.
- **Proposed repository:** none; formula over `Holes[7][2]`.
- **Columns:** Opal = n+1; Score Req = the formula.
- **Unlabelled:** none.

#### The Caverns/Shallow Caverns #4 "Shallow Caverns" (Bravery Unlocks by Hours)
- **Source:** `CustomLists.HolesInfo[30]` and `[31][0..7]`. Status: *new repository* (same `MonumentUnlockRepo` as Glowshroom Tunnels #4).
- **Evidence:** wiki `1 || Swords deal MinDmg-MaxDmg damage`; game `[30][0]="1"`, `[31][0]="Swords_deal_{~}_damage"`.
- **Rows:** game 8; wiki 8.
- **Proposed repository:** `MonumentUnlockRepo`, key `0:n`.
- **Columns:** as Glowshroom Tunnels #4.
- **Unlabelled:** none.

#### The Caverns/Shallow Caverns #5 "Shallow Caverns" (Rewards from Fighting)
- **Source:** `CustomLists.HolesInfo[32][0..9]` and `[37][0..9]`; `+1 Opal` is a code literal. Status: *new repository* (same `MonumentRewardRepo`).
- **Evidence:** wiki `x Bravery Bonuses Multi || Additive || Wave 47+ || Decay || 3.5x`; game `[32][9]="}x_Bravery|Bonuses_Multi"`, `[37][9]="250"` (`1+250/100`).
- **Rows:** game 10 + opal; wiki 11.
- **Proposed repository:** `MonumentRewardRepo`, key `0:n`.
- **Columns:** as Glowshroom Tunnels #8.
- **Unlabelled:** none. Can Appear At (code): `randomInt(0, min(9, 2+min(1,w/2)+min(3,w/4)+min(3,floor(rand^2*w/15))))`, w = `GenINFO[76]`.

#### The Caverns/Shallow Caverns #6 "Shallow Caverns" (HP of Each Wave)
- **Source:** computed in code: `Bravery_MonsterHP`. Status: *computed in code*.
- **Evidence:** wiki `2 || 32.5`; game `if("Bravery_MonsterHP"==e)return(10+15*N(…_GenINFO[76]))*Math.pow(1.3,N(…_GenINFO[76]))` → w=1: 32.5.
- **Rows:** wiki 100 (four column pairs × 25); game unbounded.
- **Proposed repository:** none; formula over the wave index `GenINFO[76]` (wave − 1).
- **Columns:** Wave = w+1; HP = the formula.
- **Unlabelled:** none.

#### The Caverns/Shallow Caverns #7 "Shallow Caverns" (Bravery Monument Defeat Dialogue)
- **Source:** `CustomLists.HolesInfo[35]`. Status: *new repository*.
- **Evidence:** wiki `So you as well have an undying lust for battle, I wish you could've fought with me in my final hour...`; game `[35][0]="So_you_as_well_have_an_undying_lust_for_battle,_I_wish_you_could've_fought_with_me_in_my_final_hour..."`.
- **Rows:** game 10 (`randomInt(0,9)`); wiki 10.
- **Proposed repository:** `BraveryLineRepo`, model `BraveryLine`, category `Worlds/5/Hole`, key `kind:index` (`defeat:0`), carrying `[35]` and `[36]` together.
- **Columns:**

| Pos | Field | Type | Wiki column | Sample |
|---|---|---|---|---|
| [35][i] | text | DisplayText | (single column) | `So_you_as_well_have…` |

- **Unlabelled:** none.

#### The Caverns/Shallow Caverns #8 "Shallow Caverns" (Bravery Monument Running Away Dialogue)
- **Source:** `CustomLists.HolesInfo[36]`. Status: *new repository* (same `BraveryLineRepo`, kind `run`).
- **Evidence:** wiki `Maybe when I was younger, before I came to understand the virtue of bravery...`; game `[36][0]="Maybe_when_I_was_younger,_before_I_came_to_understand_the_virtue_of_bravery..."`.
- **Rows:** game 20, of which `randomInt(0,18)` reaches 0-18; 17 distinct texts (index 14 = 15, 17 = 18 = 19). Wiki 17.
- **Proposed repository:** `BraveryLineRepo`, key `run:i`.
- **Columns:** as #7.
- **Unlabelled:** none; index 19 is never drawn.

#### The Caverns/Shallow Caverns #9 "Shallow Caverns" (Bravery Monument Enemy Dialogue)
- **Source:** `CustomLists.HolesInfo[33]` (name, `Bravery_EnemyName`) and `[34]` (line), by wave. Status: *new repository*.
- **Evidence:** wiki `DIRTY NAPKIN || Eww gross who knows where that thing has been`; game `[33][0]="DIRTY_NAPKIN"`, `[34][0]="Eww_gross_who_knows_where_that_thing_has_been"`.
- **Rows:** game 24 names, 25 lines; wiki 25. Past the list the name is computed: `";]_BORED_GAMER_"+(wave+1-HolesInfo[33].length)`; the line clamps to `[34][24]`.
- **Proposed repository:** `BraveryEnemyRepo`, model `BraveryEnemy`, category `Worlds/5/Hole`, key wave index.
- **Columns:**

| Pos | Field | Type | Wiki column | Sample |
|---|---|---|---|---|
| [33][i] | name | DisplayText | Enemy | `DIRTY_NAPKIN` |
| [34][i] | line | DisplayText | DIalogue | `Eww_gross_who_knows_where_that_thing_has_been` |

- **Unlabelled:** `[33][5]="THE_1[_OF_GERMS"` (wiki `THE 1% OF GERMS`) and the code's `;]_BORED_GAMER_` (wiki `:/ BORED GAMER`): `[` and `;]` are font substitutions the wiki renders as `%` and `:/`.

#### The Caverns/Shallow Caverns #11 "Shallow Caverns" (Improvement Methods)
- **Source:** `CustomLists.HolesInfo[60]` (method text); cost currency in code (`BellUpgAfford`); base cost `[42]`, multiplier `[61]`. Status: *new repository*.
- **Evidence:** wiki `+% Bell Clean/hr || Mythril`; game `[60][1]="+{%_Bell_Clean/hr"`, `BellUpgAfford` `1==t?(…s=GA("Holes")[9][3]…)`.
- **Rows:** game 6; wiki 6.
- **Proposed repository:** `BellMethodRepo`, model `BellMethod`, category `Worlds/5/Hole`, key index.
- **Columns:**

| Pos | Field | Type | Wiki column | Sample |
|---|---|---|---|---|
| [60][i] | description | DisplayText | Method | `+{%_Bell_Clean/hr` |
| [42][i] | base_cost | Numeric | — | `100` |
| [61][i] | quantity_multiplier | Numeric | — | `10` |

- **Unlabelled:** `[42][6..11]` (`"1"` ×6), read by no branch (`BellCosts` takes t<6). Currency per method exists only in code: 0 `GA("Money")`, 1 `Holes[9][3]`, 2 `GA("Gaming")[0]`, 3 `Holes[9][14]`, 4 `GA("Divinity")[39]`, 5 `Holes[9][25]`; the wiki names these Coins, Mythril, Bits, Eighth Note, Atoms, Turquoise Rupie. Cost growth: `[42][t]*1.25^lv` (t=0), `*1.5^lv` (t=2), else `*1.1^lv`.

#### The Caverns/Shallow Caverns #12 "Shallow Caverns" (Cost for each Ping)
- **Source:** computed in code: `BellEXPreq` with t=1. Status: *computed in code*.
- **Evidence:** wiki `1 || 36`; game `1==t?(10+(10*N(GA("Holes")[18][3])+Math.pow(N(GA("Holes")[18][3]),2.5)))*Math.pow(1.75,N(GA("Holes")[18][3]))` → n=1: 36.75.
- **Rows:** wiki 30 (three column pairs × 10); game unbounded.
- **Proposed repository:** none; formula over `Holes[18][3]`.
- **Columns:** Opals gotten so far = `Holes[18][3]`; Cost = the formula.
- **Unlabelled:** none.

#### The Caverns/Underground Overgrowth #0 "Underground Overgrowth" (Rupie Types)
- **Source:** computed in code: `JarRupieTypeGiven` (which rupie each jar gives and the holdings that open the next). Type words come from `HolesInfo[65]` descriptions; rupie names are not in the game's data. Status: *computed in code*.
- **Evidence:** wiki `[[File:rupie1.png]] || 100 [[File:rupie0.png]]` under Basic / Simple Jar; game `0==t?1e3<=N(GA("Holes")[9][21])?c.randomInt(0,2):100<=N(GA("Holes")[9][20])?c.randomInt(0,1):0`.
- **Rows:** wiki 12 rupies; code covers jar t = 0 (0-2), 3 (3-5), 5 (10), 6 (6-8), 8 (11), else 9.
- **Proposed repository:** none; thresholds 100, 1000 (t=0), 1e4, 5e5 (t=3), 6e6, 5e7 (t=6) are literals in the branch.
- **Columns:** Type (Basic/Decent/Elegant/White/Dark/Master) = words in `[65][0,3,6,5,8,9]`; Rupie = image; Req = the literal; Source = jar index t.
- **Unlabelled:** none.

#### The Caverns/Underground Overgrowth #1 "Underground Overgrowth" (Jar Types)
- **Source:** `CustomLists.HolesInfo[65]` (description); cost computed in code (`JarNewJar_Cost`); jar names are not in the game's data. Status: *new repository*.
- **Evidence:** wiki `Tall Jar || Has a % chance to contain an opal || 50 [[File:rupie0.png]]`; game `[65][1]="Has_a_{%_chance_to_contain_an_Opal"`; `JarNewJar_Cost` `50*Math.pow(1+N(GA("Holes")[11][37]),1.5)*Math.pow(4.8,N(GA("Holes")[11][37]))` → n=0: 50, paid in `Holes[9][20+n]` (`CanWeAfford_Jar`).
- **Rows:** game 10; wiki 10.
- **Proposed repository:** `JarTypeRepo`, model `JarType`, category `Worlds/5/Hole`, key index.
- **Columns:**

| Pos | Field | Type | Wiki column | Sample |
|---|---|---|---|---|
| [65][i] | description | DisplayText | Bonus | `Has_a_{%_chance_to_contain_an_Opal` |

- **Unlabelled:** `[66][i]` (`"3"` for i=1) — image number of the jar's production bar, `PetTerritoryBar<n>.png`. Name column: not in the game's data. Cost to unlock jar i = `JarNewJar_Cost` at n=i−1 in rupie slot `20+i−1`.

#### The Caverns/Underground Overgrowth #2 "Underground Overgrowth" (Collectibles)
- **Source:** `CustomLists.HolesInfo[67]` (`name|per-level|Filler|description`). Status: *new repository*.
- **Evidence:** wiki `Abnormal Rupie || Rupies found are worth +20% more. || 1`; game `[67][0]="ABNORMAL_RUPIE|20|Filler|Rupies_found_are_worth_+{%_more._@_Current_Rupie_Value:$"`.
- **Rows:** game 40; wiki 40.
- **Proposed repository:** `JarCollectibleRepo`, model `JarCollectible`, category `Worlds/5/Hole`, key name.
- **Columns:**

| Pos | Field | Type | Wiki column | Sample |
|---|---|---|---|---|
| 0 | name | DisplayText | Name | `ABNORMAL_RUPIE` |
| 1 | bonus_per_level | Numeric | Bonus (the number) | `20` |
| 2 | Unlabelled | str | — | `Filler` |
| 3 | description | DisplayText | Bonus | `Rupies_found_are_worth_+{%_more._@_Current_Rupie_Value:$` |

- **Unlabelled:** field 2, `Filler` on all 40 rows, read by no branch. `JarCollectibleBonus = Holes[24][t]*field1*(1+LegendPTS_bonus(29)/100)`. The wiki's Page column (16 × `1`, 24 × `2`) has no field in the list.

#### The Caverns/Underground Overgrowth #3 "Underground Overgrowth" (Wisdom Unlocks by Hours)
- **Source:** `CustomLists.HolesInfo[30]` and `[31][16..23]`. Status: *new repository* (same `MonumentUnlockRepo`).
- **Evidence:** wiki `1 || Start with X Attempts`; game `[30][0]="1"`, `[31][16]="Start_with_#_Attempts"`.
- **Rows:** game 8; wiki 8.
- **Proposed repository:** `MonumentUnlockRepo`, key `2:n`.
- **Columns:** as Glowshroom Tunnels #4.
- **Unlabelled:** none.

#### The Caverns/Underground Overgrowth #4 "Underground Overgrowth" (Bonuses from Thinking)
- **Source:** `CustomLists.HolesInfo[32][20..29]` and `[37][20..29]`; `+1 Opal` is a code literal. Status: *new repository* (same `MonumentRewardRepo`).
- **Evidence:** wiki `+% Gambit Points || Additive || Wave 6+ || Decay || 35%`; game `[32][27]="+{%_Gambit|Points"`, `[37][27]="35"`.
- **Rows:** game 10 + opal; wiki 11.
- **Proposed repository:** `MonumentRewardRepo`, key `2:n`.
- **Columns:** as Glowshroom Tunnels #8.
- **Unlabelled:** none. Can Appear At (code): `randomInt(0, min(9, max(2, 2+min(1,w/4)+min(3,(w+2)/4)+min(3,floor(rand^2*(w+2)/3)))))`, w = `GenINFO[196]`.

#### The Caverns/Underground Overgrowth #5 "Underground Overgrowth" (Challenges)
- **Source:** `CustomLists.SummonEnemies[4][100..105]` (names, drawn as the opponent name via `SummonEnemies[4][GenINFO[132]]`); Description and Challenge not found. Status: *new repository* (names only).
- **Evidence:** wiki `King's Gambit || Survive as long as you can... || Survive for as long as you can`; game `SummonEnemies[4][100]="King's_Gambit"` (column 100: `["Crystal1","35","42","20","King's_Gambit","20",…,"0","20"]`).
- **Rows:** game 6 (100-105); wiki 6.
- **Proposed repository:** `SummonEnemyRepo`, model `SummonEnemy`, category `Worlds/6` (as `SummonUnitRepo` and `SummonUpgradeRepo`), key column index; the Gambit rows are its columns 100-105.
- **Columns:**

| Pos | Field | Type | Wiki column | Sample |
|---|---|---|---|---|
| [0][i] | monster_id | str | — | `Crystal1` |
| [4][i] | name | DisplayText | Name | `King's_Gambit` |

- **Unlabelled:** `SummonEnemies[1..3][i]` (`35`,`42`,`20`), `[5][i]` (`20`), `[7][i]` (`0`), `[8][i]` (`20`); `[6]`, `[9..14]` are shorter lists of other lengths. Description and Challenge text: no string in the bundle or sections matches (`but_a_single_HP`, `done_to_thee`, `Survive_as_long_as` absent). Unlock per challenge: `GambitChallengeUnlocked` = t=0 or `B_UPG(88+t)` (HolesBuildings rows 89-93, `Horsey_Gambit` … `Noob_Gambit`, already read by `HoleBuildingRepo`).

#### The Caverns/Underground Overgrowth #6 "Underground Overgrowth" (Gambit Bonuses)
- **Source:** `CustomLists.HolesInfo[71]` (`value|log-scaled|note|bonus`); points required computed in code (`GambitPtsREQ`). Status: *new repository*.
- **Evidence:** wiki `5024 || 1 Opal per pow 10 points || You know how POW 10 works! …`; game `[71][1]="1|1|You_know_how_POW_10_works!_You'll_get_an_opal_at_10_total_score,_then_100,_then_1000,_then_10000,_etc...|1_Opal_per_POW_10_Points_梦"`; `GambitPtsREQ` `2e3+1e3*(t+1)*(1+t/5)*Math.pow(1.26,t)` → t=1: 5024.
- **Rows:** game 19; wiki 19.
- **Proposed repository:** `GambitBonusRepo`, model `GambitBonus`, category `Worlds/5/Hole`, key index.
- **Columns:**

| Pos | Field | Type | Wiki column | Sample |
|---|---|---|---|---|
| 0 | value | Numeric | Bonus (the number) | `20` (row 2) |
| 1 | scales_with_points | Flag | Note ("INCREASES the more Gambit Points") | `0` |
| 2 | note | DisplayText (`no` = none) | Note | `For_example,_having_a_party_of_4…` |
| 3 | description | DisplayText | Bonus | `+{%_Flurbos_per_party_member_梦` |

- **Unlabelled:** none. `GambitBonuses`: row 0 = `max(1,ceil(log2(pts)-8+(log10(pts)-1)))`; field 1 = 1 → `value*log10(pts)`; else `value`. `梦` and `而` are glyphs inside the text. Points required per row = `GambitPtsREQ(t)`.


## Appendix G — Events (W3)

44 wiki tables on the `Events/` pages, mapped to the game's data. Five groups:

| Group | Tables | Source | Status |
|---|---|---|---|
| 1. Event shop upgrades | 10 | `CustomLists.NinjaInfo[39]` + a code literal for the live lineup | *new repository* |
| 2. Event minigame prizes | 7 | tier chains in `scripts.ActorEvents_670`; two chances in `MonsterDrops.luckEvent2` | *computed in code* (rewards); chances *not in the game's data* |
| 3. Event box loot | 21 | open handlers in `scripts.ActorEvents_38` keyed by `_TRIGGERtext` | *computed in code* |
| 4. Event item summons | 3 | same handlers, branches that call `_customBlock_CreateMonster` | *computed in code* |
| 5. Other | 3 | quest data / crossover code / none | mixed, see the group |

Offsets below are byte offsets into `N_1.22.js`. `OLA[n]` abbreviates `a.engine.getGameAttribute("OptionsListAccount")[n]`; `D` abbreviates `a.engine.getGameAttribute("DummyNumber")` where a quote is marked as abbreviated.

Account-wide values the groups share, each established by the code named:

| Value | Meaning | Established by |
|---|---|---|
| `OLA[310]` | Event Points held | shop purchase subtracts `NinjaInfo[39][1+2i]` from it (offset 11636668) |
| `OLA[311]` | Event shop upgrades owned, one letter per upgrade (`Number2Letter` index = upgrade index) | shop draws "`_@_You_own_this_upgrade_~)`" when the letter is present (11705192) |
| `OLA[75]` | Golden Balls | `EventShopOwned` 41 (Golden Registrant, "gives 1000 Gold Balls") adds `1e3` to it (13145823) |
| `OLA[74]` | Arcade balls | crossover tier 8 adds 750 and says "I_deposited_the_750_balls_to_your_arcade!" |
| `OLA[25]` | Event boxes opened | dialogue "Dont_worry,_I'm_keeping_track.._that's_"+OLA[25]+"_boxes_opened!" (3rdYearAnni) |

---

#### 1. Event shop upgrades

- **Wiki tables:** (rows include the two divider rows "Obtaining all bonuses from … unlocks …")
  - `Events/Anniversary #1 ""` — 14 rows; Upgrade, Event Point Price, Description (2026)
  - `Events/Giftmas #1 "Giftmas Shop"` — 14 rows; same columns (2025)
  - `Events/Giftmas #5 "Dig Locations"` — 4 rows; same columns (2024)
  - `Events/Goldrush #1 ""` — 14 rows; same columns (2026)
  - `Events/Shop #0 ""` — 45 rows; Upgrade, Event Point Price, Description, Source
  - `Events/Summer Break #0 ""` — 4 rows (2025 shop)
  - `Events/Summer Break #1 ""` — 4 rows (2025 Blackmarket)
  - `Events/Summer Break #4 ""` — 4 rows (2024)
  - `Events/Valenslimes Day #1 ""` — 14 rows (2026)
  - `Events/Valenslimes Day #4 "Dig Locations"` — 4 rows (2025)
- **Source:** `CustomLists.NinjaInfo[39]` in `generated/sections/1.22/NinjaInfo.json` — 112 entries = 56 upgrades as pairs `[name_@_description, price]`. Status: *new repository* (no repository reads index 39; `overrides/names/section_indexes/NinjaInfo.toml` has no entry for it). The lineup on sale is a code literal, *computed in code*: the 38th push of `_GenINFO` in the `scripts.ActorEvents_670` init, `"10 7 53 30 19 13 55 37 51 43 54 52".split(" ")` (offset ≈12272184), read four per page through `_GenINFO[219]`.
- **Evidence:**
  - wiki `Events/Anniversary #1`: `|[[File:Coin Stacking.png|link=]] Coin Stacking||15||Get a 1.50x multiplier to ALL coin gain, and profit bigtime!`
  - game `NinjaInfo[39][18]` = `"Coin_Stacking_@_Get_a_1.50x_multiplier_to_ALL_coin_gain,_and_profit_big_time!"`, `NinjaInfo[39][19]` = `"15"`
- **Rows:** one game price per upgrade (the 1.22 price). Every wiki price that differs:

  | Wiki table | Upgrade [index] | Wiki | Game |
  |---|---|---|---|
  | Anniversary #1 (2026) | Monumental Reverence [47] | 100 | 175 |
  | Giftmas #1 (2025) | Secret Pouch [12] | 27 | 30 |
  | Giftmas #1 | Summoning Star [15] | 30 | 50 |
  | Giftmas #1 | Royal Vote Button [16] | 25 | 35 |
  | Giftmas #1 | King of the Rack [30] | 30 | 35 |
  | Giftmas #1 | Plain Showcase [26] | 25, "Get +2 more Legend Talent PTS for World 7" | 35, "Get +1 more trophy slot for the Gallery in World 7" (the wiki text is Legend Scroll [32]'s) |
  | Giftmas #1 | Omega Bubble [31] | 75 | 90 |
  | Giftmas #5 (2024) | Village Encouragement [6] | 30 | 40 |
  | Goldrush #1 | Ribbon Connoisseur [13] | 55 | 60 |
  | Goldrush #1 | Smiley Statue [19] | 70 | 90 |
  | Summer Break #0 (2025) | Storage Chest [10] | 15 | 20 |
  | Summer Break #0 | Smiley Statue [19] | 30 | 90 |
  | Summer Break #1 (2025) | Extra Page [8] | 22 | 20 |
  | Summer Break #4 (2024) | Golden Tome [0] / Stamp Stack [1] / Bubble Broth [2] | 25 / 20 / 15 | 35 / 30 / 20 |
  | Valenslimes #1 (2026) | Golden Tome [0] / Storage Chest [10] / Omega Bubble [31] / Higgs Boson [28] | 25 / 15 / 75 / 200 | 35 / 20 / 90 / 150 |
  | Valenslimes #4 (2025) | More Storage | 10 | not in `NinjaInfo[39]` (index 10 Storage_Chest carries the same description) |
  | Shop #0 | 14 rows differ in price: Golden Tome, Stamp Stack, Bubble Broth, Village Encouragement, Secret Pouch, Summoning Star, Royal Vote Button, Storage Chest, Omega Bubble, Higgs Boson, Monumental Reverence as above, plus Storage Vault [11] 32 vs 40, Ribbon Connoisseur [13] 35 vs 60, Smiley Statue [19] 30 vs 90; More Storage (10) is not in the game | | |

  Text-only differences: Coin Stacking "bigtime" vs "big_time"; Tiny Cog Twins "production" vs "producion"; Golden Registrant "the Grand Tourny" vs "Grand_Tournament"; wiki notes "Works like Sacred Methods Pack…" are the wiki's own. Upgrades in the game absent from every wiki table: Coolral [25], Legend Scroll [32], Noble Sluggo [48], Doggie Sticker [49], 6 Star Cardifiers [50], Elegant Ribbons [51], Fishmaxxing [52], Dough Roller [53], Bejeweled Ladle [54], Boat Discount [55]. The 1.22 lineup (Storage Chest, Gilded Vote Button, Dough Roller, King of the Rack / Smiley Statue, Ribbon Connoisseur, Boat Discount, Rift Guy Sticker / Elegant Ribbons, Magnate Exotica, Bejeweled Ladle, Fishmaxxing) matches no wiki table.
- **Proposed repository:** `EventShopRepo`, model `EventShopUpgrade`, category `Events`, key `name`. Optional second reader `EventShopLineupRepo` (code literal, 12 indexes) keyed by position.
- **Columns** (`NinjaInfo[39]`, pair *i* = entries 2i, 2i+1):

  | Pos | Field (snake_case) | Type | Wiki column it fills | Sample |
  |---|---|---|---|---|
  | pair index | `index` | Count | — (image `EventShopBuy<i>.png`) | 9 |
  | 2i, before `_@_` | `name` | DisplayText | Upgrade | `Coin_Stacking` |
  | 2i, after `_@_` | `description` | DisplayText | Description | `Get_a_1.50x_multiplier_to_ALL_coin_gain,_and_profit_big_time!` |
  | 2i+1 | `price` | Count | Event Point Price | `15` |
  | lineup literal position | `lineup_position` | Count | row order; page = position // 4 (wiki: shop, Blackmarket, Forbidden Aisle) | 0 → index 10 |

- **Unlabelled:** none in `NinjaInfo[39]`. The page names "Blackmarket" and "Forbidden Aisle" are the wiki's; the code only flips `_GenINFO[219]` between pages 0/1/2 when all four upgrades of a page are owned (offsets 11639685, 11641361).
- **Per event:** the game holds one lineup, the one on sale in the build (the code literal); past lineups and past prices are not in the game's data. The "Source" column of `Events/Shop` and every per-edition table are the wiki's own record. `"Event_Collection:_"+len(OLA[311])+"/"+NinjaInfo[39].length/2` (offset 11709459) counts owned upgrades across all events. An upgrade's effect is read by `m._customBlock_Summoning("EventShopOwned", <index>, 0)`.

---

#### 2. Event minigame prizes

- **Wiki tables:** all columns Prize; Chance (row 7 is the "Jackpot Guaranteed in N" line)
  - `Events/Anniversary #0 "5th Year Ticket Prizes"` — 7 rows (2026)
  - `Events/Anniversary #3 "Dig Locations"` — 7 rows, caption "Wheel Spin Prizes" (2025)
  - `Events/Giftmas #0 "Ticket Prizes"` — 7 rows, Starry Night Delight (2025)
  - `Events/Giftmas #4 "Dig Locations"` — 6 rows, "Wheel Spin Prizes" (2024)
  - `Events/Goldrush #0 "Pots o' Gold Prizes"` — 7 rows (2026)
  - `Events/Valenslimes Day #0 "Bittersweet Bites Prizes"` — 7 rows (2026)
  - `Events/Valenslimes Day #3 "Dig Locations"` — 7 rows, "Wheel Spin Prizes" (2025)
- **Source:** reward tiers are code in `scripts.ActorEvents_670`; the minigame shown is `_GenINFO[213]` (pushed as `4` in the init; branches exist for values 0–4). Tier chains present in 1.22:

  | Selector | Minigame | Tier chain offset | Top prize |
  |---|---|---|---|
  | `_GenINFO[213]`=0 | wheel (`EventWheel_<n>.png`) | 11782355 | `EquipmentNametag30` Cropfall Nametag |
  | `_GenINFO[213]`=1 | 25-tile ticket (5th Year Ticket) | 11787017 | `EquipmentNametag36` Wonderful 5th Year Nametag |
  | `_GenINFO[213]`=3 | coin slots (Pots o' Gold) | 11796736 | `EquipmentNametag33` Pot of Gold Nametag |
  | trigger `"j"`, score `_GenINFO[227]` | also calls `GiveCookRibbon` | 12138798 | `EquipmentNametag41` All That Glitters Nametag |
  | trigger `"l"`, score `_GenINFO[271].length` | — | 12141836 | `EquipmentNametag42` Singed Nametag |

  Status: rewards *computed in code*; chances *not in the game's data* — each is the outcome of a play (tile scores, coin random walk, wheel angle), not a stored number. Exception: `MonsterDrops.luckEvent2` holds `["EquipmentNametag33","0.01804",…]` and `["EquipmentNametag34","0.03360",…]`, *already read by `EnemyTableRepo`*. `CodeGrantRepo` (`_grants`) records the nametag items only (route `_event_Events` / `_event_7`), not tiers or amounts.
- **Evidence:**
  - wiki `Events/Anniversary #0`: `|{{Icons|Cosmic Ball|text=Cosmic Balls}} 5x, {{ItemDisplay|Event Point}}s 10x, {{ItemDisplay|Wonderful 5th Year Nametag}} 1x||{{Chancedisplay|0.02037}}`
  - game (11787017): `5555<=Math.ceil(i._DN3*i._DN4)?(i._DN4=0,a.engine.getGameAttribute("OptionsListAccount")[310]=Math.round(c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[310])+10),a.engine.getGameAttribute("OptionsListAccount")[324]=Math.round(c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[324])+5),w._customBlock_GiveItem("EquipmentNametag36",1,new l)`
  - wiki `Events/Goldrush #0`: `…{{ItemDisplay|Pot of Gold Nametag}} 1x||{{Chancedisplay|0.01804}}` ; game `MonsterDrops.luckEvent2[2]` = `["EquipmentNametag33","0.01804","1","N/A"]`
- **Rows:**
  - Anniversary #0 (5th Year Ticket) — current; all six prize rows match the code (score ≥5555 / 3500 / 2000 / 1250 / 750 / else → EP 10/7/4/3/2/1, `OLA[324]` +5/+3/+2/+1, Golden Balls 4000/2000 on the last two, nametags 36/35/18/10). Chances not in data.
  - Goldrush #0 (Pots o' Gold) — current; matches except the second tier: code gives `OLA[75]` +12500 (`12500`), wiki "Golden Balls 12000x". Chances: rows 1–2 = `luckEvent2`; rows 3–6 not in data.
  - Anniversary #3, Giftmas #0, Giftmas #4, Valenslimes #0, Valenslimes #3 — *not in the game's data*: 1.22 has no branch granting their prizes (Frostyman/Lovely Day/Gingerbread/Sweet Chocolate nametags appear only in the `ban_j` bundle at 14819185). The wheel branch now pays the Cropfall prizes.
- **Proposed repository:** `EventMinigamePrizeRepo`, model `EventMinigamePrize`, category `Events`, key `(minigame, tier)`. Needs an extraction pass over the five tier chains (precedent: `core/extract/companion_odds.py` reading literals off the syntax tree).
- **Columns** (proposed section rows):

  | Pos | Field (snake_case) | Type | Wiki column it fills | Sample (5th Year Ticket, tier 0) |
  |---|---|---|---|---|
  | 0 | `minigame` | str | table caption | `ticket` (`_GenINFO[213]`=1) |
  | 1 | `tier` | Count | row order (`_DN4`, also the highlight row `131+50*tier`) | 0 |
  | 2 | `threshold` | Numeric | — | 5555 (score) |
  | 3 | `event_points` | Count | Prize ("Event Points Nx") | 10 |
  | 4 | `cosmic_balls` | Count | Prize ("Cosmic Balls Nx") | 5 |
  | 5 | `golden_balls` | Count | Prize ("Golden Balls Nx") | 0 |
  | 6 | `arcade_balls` | Count | — | 0 (wheel tier 1: 500) |
  | 7 | `item` | str | Prize (item) | `EquipmentNametag36` |
  | 8 | `item_quantity` | Count | Prize ("1x") | 1 |
  | — | Chance | — | Chance | wiki's own (except `luckEvent2`) |

- **Unlabelled:** `OLA[324]` — the wiki reads it as Cosmic Balls in every row; the code names nothing. `OLA[344]` — plays left to a guaranteed jackpot (display "Jackpot_Guaranteed_in_"+OLA[344]+"_plays!", decremented per play at 11624916); a block at 6388424 sets it to `59`, the wiki prints 50. Ticket tile values `"5 15 25 50 150 5555"` and tile kinds 6 (×5), 7 (×1.5), 9 (×2), 8 (next tile ×5) set the score (11786400).
- **Per event:** the game tells minigames apart only by `_GenINFO[213]` and the trigger letter; there is no event id or date. One reward chain per minigame exists at a time; a new edition of a minigame replaces the old chain.

---

#### 3. Event box loot

- **Wiki tables:**
  - `Events/Anniversary #4 "Dig Locations"` — 42 rows; Item, Chance, Amount (4th Anniversary Box, 2025)
  - `Events/Anniversary #5 "Dig Locations"` — 42 rows (3rd Anniversary Box, 2024)
  - `Events/Easter #0 ""` — 12 rows; Chance, Item (Egg Capsule, 2022)
  - `Events/Easter #4 ""` — 11 rows (Egg Capsule, 2021)
  - `Events/Falloween #0 ""` — 27 rows; Item, Chance, Amount (Falloween Treat, 2023)
  - `Events/Giftmas #2 ""` — 23 rows; Item, Chance, Amount (Giftmas Gift, 2025)
  - `Events/Giftmas #6 "Dig Locations"` — 33 rows (Giftmas Present, 2024)
  - `Events/Giftmas #7 "Dig Locations"` — 17 rows (Golden Gift, 2024)
  - `Events/Giftmas #8 "Dig Locations"` — 6 rows; Chance, Item (2021 Giftmas Box)
  - `Events/Giftmas #10 "Dig Locations"` — 12 rows (Giftmas Box, 2020)
  - `Events/Spring Splendor #0 ""` — 34 rows (Spring Baggie, 2023)
  - `Events/Summer Break #2 ""` — 35 rows (Summer Cooler, 2025)
  - `Events/Summer Break #3 ""` — 19 rows (Golden Oyster, 2025)
  - `Events/Summer Break #5 ""` — 30 rows (Summer Cooler, 2024)
  - `Events/Summer Break #6 ""` — 19 rows (Golden Oyster, 2024)
  - `Events/Summer Break #7 ""` — 29 rows (Summer Cooler, 2023)
  - `Events/Summer Break #9 ""` — 10 rows; Chance, Item (Summer Cooler, 2021)
  - `Events/Summer Break #12 ""` — 4 rows (Beach Oyster pearls, 2021)
  - `Events/Valenslimes Day #5 "Dig Locations"` — 25 rows (Choco Box, 2025)
  - `Events/Valenslimes Day #7 "Dig Locations"` — 11 rows (Choco Box, 2021)
  - `Events/iOS Release #0 ""` — 10 rows (Phone Box, 2022)
- **Source:** code in `scripts.ActorEvents_38`: `_customEvent_OpenEventBox` (8346878), `_customEvent_OpenEventBox2` (8388879), `_customEvent_OpenEventBox3` (8428924), one branch per `_TRIGGERtext`. The item → trigger dispatch is the chain `"Quest85"==""+h.string(a.engine.getGameAttribute("InventoryOrder")[0|this._ItemDragID])` … (offsets ≈8069333 and ≈8160206). A branch draws once (`c.randomFloatBetween(lo,hi)` into `DummyNumber`), walks ascending thresholds, and sets `DummyText2` (item) and `DummyNumber` (quantity); `q._customBlock_DropSomething(e,t,…)` drops it. Branch chance = (upper − lower) / (hi − lo). Status: *computed in code*; no section holds it (`_grants` skips these drops because the item is a variable; `MonsterDrops` `anni5Event1`, `luckEvent1`, `xmasEvent4`, `loveEvent2`, `fallEvent1`, `springEvent2`, `SummerEvent2`, `cropfallEvent1` list only the rare hats/nametags of the boxes and are *already read by `EnemyTableRepo`*).
- **Evidence:**
  - wiki `Events/Giftmas #2`: `|{{ItemDisplay|Statue Coupon}}||{{Chancedisplay|0.3535}}||5-50`
  - game (8431550): `55>a.engine.getGameAttribute("DummyNumber")?(a.engine.gameAttributes.h.DummyText2="GfoodcouponS",e=a.engine,t=c.randomInt(5,50),e.gameAttributes.h.DummyNumber=t)` — previous threshold 20, draw `c.randomFloatBetween(1,100)`: (55−20)/99 = 0.35354.
- **Rows:** per wiki table, what 1.22 holds.

  | Wiki table | Box item | Trigger (function) | 1.22 state |
  |---|---|---|---|
  | Giftmas #2 (2025) | `Quest113` Giftmas Gift | `OpenGiftmasPresent25` (Box3), draw 1–100 | **current; all 23 rows match** (gem 15–20 / 3–4 above 150 opened / 1–3 above 500; 500–799 opened → `EquipmentNametag15` Frostyman). |
  | Spring Splendor #0 | `Quest75` Spring Baggie | `OpenSpringBox` (Box1), 1–100 | **current; matches** (pearls = `"Pearl"+randomInt(1,3)` ×25, golden foods = one 0.1919 branch split over five, cards `CardsY16/17` ×2; 500–599 opened → `EquipmentNametag5`). Wiki chances use /100 (0.2) where the code gives /99 (0.1919). |
  | Falloween #0 (2023) | `Quest79` Falloween Treat | `OpenSummerCooler2` (Box1), 1–100 | **current; matches except** Gold Food Coupon ×5: game (31−25)/99 = 0.0606, wiki 0.02. 500–599 opened → `EquipmentNametag9`. |
  | iOS Release #0 | `Quest70` Phone Box | `iOSbox` (Box1), 1–100 | **current; the ten percentages match** the thresholds 45/62/71/78/82/86/90/91.5/94.5. Game quantities (Gem ×2, Gem Envelope ×2) are not on the wiki. |
  | Easter #0 (2022) | `Quest42` Egg Capsule | `EasterEgg` (Box1), 1–100 | **current; rows 1–11 match**. Row 12 "4%* Bunny Ears": the handler evaluates `(0==…[25]%5&&1e3>…[25]\|\|1==c.randomInt(1,3e3))&&c.randomInt(1,0\|Math.max(500-3*…[25],1))` and discards the value; `EquipmentHats56` is not in the branch. |
  | Giftmas #6 (2024) | `Quest92` Giftmas Present | `OpenGiftmasPresent24` (Box2), 1–100 | **current; differs**: golden foods are `"FoodG"+randomInt(1,4)` (Jam, Kebabs, Meat Pie, Nomwich) with 1-in-6 → `FoodG13` Golden Cake — wiki lists Kebabs, Meat Pie, Nomwich, Ham, Cake; event foods are `"FoodEvent"+randomInt(1,4)` (Giftybread, Chogg Nog, Candy Canes, Mistleberries) — wiki has Critter Numnums for Mistleberries. `.99<c.randomFloat()` → `Quest91` Golden Gift and the 1400-opened Snowflake Nametag rule match. |
  | Giftmas #8 (2021) | `Quest64` 2021 Giftmas Box | `Xmas2021` (Box1), 1–100 | **current; differs**: game cards 0.1616 + 0.0606, Black Pearl 0.2020, Helmet stone 0.1111, Tool stone 0.1111, four event foods ×25 at 0.0606 each (0.2424), Gem ×5 0.1111; wiki 23 / 20 / 10 / 11 / 6 / 11 %. |
  | Giftmas #7 (2024) | `Quest91` Golden Gift | `OpenGiftmasGold24` (Box2), 1–100 | **current; differs**: <18 → 2 EP, <65 → 1 EP (match); 65–73 `Timecandy5` 24 HR (wiki 12 HR), 73–75 `Timecandy6` 72 HR (wiki 24 HR), 75–80 Cosmic ✓, 80–85 Medium ×4 ✓, 85–90 Large ×3 (wiki ×4); 90–100 rings/nametags/Apple Launch Hat are overwritten by `"OpenGiftmasGold24"==this._TRIGGERtext&&(…DummyText2="Timecandy9")` → Cosmic Time Candy. |
  | Summer Break #3, #6 | `Quest88` Golden Oyster | `OpenSummerGoldenOyster` (Box2) | **differs**: the branch always drops 1 `Quest89` Event Point (`2>…\|\|…` has no effect). The wiki's 19 rows are not in 1.22. |
  | Summer Break #2 (2025) | `Quest49` Summer Cooler | `OpenSummerCooler` (Box2), 1–100 | **current; differs**: Gem Envelope 0.0273 (wiki 0.0253); Hat Premiumifier branch `1>D` is unreachable (wiki 0.0020); Summer Shovel Nametag 0.0002 (wiki 0.001); Bloo Creamer ×1 0.0018 (wiki ×2 0.0010); Sun Hat 0.0020 (not on wiki); Gold Food Coupon ×2 0.0606 (wiki ×1 0.0626); cards `"CardsY"+randomInt(11,12)` 0.0303 (wiki 0.0025 each); Summer Tool stone branch (second `98>D`) unreachable (wiki 0.025); Weapon stone 0.0202 (wiki 0.01); no Golden Oyster roll (wiki 0.01 ×2); 500–799 opened → `EquipmentNametag21` (wiki "700th"). |
  | Valenslimes #5 (2025) | `Quest40` Choco Box | `OpenChocoBox` (Box1), draw 1–102 (/101) | **2026 contents** (wiki uses /101 too): Gem 7–11 / 2–4 (wiki 3–6); hats Big Pretty Bow, Lovely Top Hat, Polkadot Beanie, Pop Cat, Dairy Dunk (wiki Pink Beanie, Ice Cream Sundae, Parasite); `Pearl6` Divinity Pearl ×10 0.1287 where the wiki has Lovey Dovey Letter ×10; 500th → `EquipmentNametag32` Sweet Chocolate Nametag (wiki Giant Rose). |
  | Anniversary #4, #5 | `Quest85` Anniversary Box | `3rdYearAnni` (Box2), 1–100 | **5th-anniversary contents** ("Happy_5th_Anniversary_Idleoneer!"; hats 135, 108, 133, 134, 117, 115, 116, 109, 80; 500–599 → `EquipmentNametag35`). Neither wiki edition is in 1.22; the wiki has no table for the 5th edition. |
  | Summer Break #5 (2024), #7 (2023), #9 (2021) | `Quest49` Summer Cooler | — | earlier editions; *not in the game's data* (the 2025 edition replaced them; `OpenSummerCooler2` now serves Falloween Treat). |
  | Easter #4 (2021) | `Quest42` | — | earlier edition (22% Gem, 3.5% cards); *not in the game's data*. |
  | Valenslimes #7 (2021) | `Quest40` | — | earlier edition; *not in the game's data*. |
  | Summer Break #12 (2021) | `Quest50` Beach Oyster | `OpenSummerOyster` | *not in the game's data*: the branch only spawns monsters; no pearl drop. |
  | Giftmas #10 (2020) | `Quest30` Giftmas Box | none | *not in the game's data*: no open branch names `Quest30` (it appears only in `MonsterDrops` and the Giftmas Blobulyte quest rewards). |

- **Proposed repository:** `EventBoxRepo`, model `EventBoxRow`, category `Events`, key `(box, position)`. Needs an extraction pass over the three `OpenEventBox*` functions writing a generated section (for example `_eventboxes`), on the pattern of `core/extract/companion_odds.py` and `core/extract/grants.py`. Group 4 rows go in the same repository.
- **Columns** (proposed section rows):

  | Pos | Field (snake_case) | Type | Wiki column it fills | Sample (Giftmas #2 row 2) |
  |---|---|---|---|---|
  | 0 | `box` | str | caption "[Giftmas Gift] can drop" | `Quest113` |
  | 1 | `trigger` | str | — | `OpenGiftmasPresent25` |
  | 2 | `draw_low` | Numeric | — | 1 |
  | 3 | `draw_high` | Numeric | — | 100 |
  | 4 | `lower` | Numeric | Chance = (upper − lower)/(draw_high − draw_low) | 20 |
  | 5 | `upper` | Numeric | Chance | 55 |
  | 6 | `outcome` | str | Item | `GfoodcouponS` |
  | 7 | `pick_low` | Count | Item (one of a family: `"Pearl"+c.randomInt(1,3)`) | — |
  | 8 | `pick_high` | Count | Item | — |
  | 9 | `quantity_low` | Count | Amount | 5 |
  | 10 | `quantity_high` | Count | Amount | 50 |
  | 11 | `opened_min` | Count | Amount note ("First 150: …") | 0 |
  | 12 | `opened_max` | Count | Amount note | — |
  | 13 | `kind` | str | — | `drop` (`guarantee` for the 500th-box row, `monster` for group 4) |

- **Unlabelled:** the discarded roll after the chain in `EasterEgg` and `iOSbox` (`…&&c.randomInt(1,0|Math.max(400-2*…[25],30))` in `iOSbox`; value unused, no drop). `iOSbox` branch `-10>D` → `Quest50` is unreachable. At the end of the `iOSbox` branch, when `p._customBlock_eventStatus()` is `"On"` (server `EventActive` = `CropFun`) and `OLA[67]<.5`, the game sets `OLA[67]=2` and drops `"CardsY"+c.randomInt(0,9)` ×5. `OLA[67]` is unnamed.
- **Per event:** each box is its own item (`Quest42`, `Quest49`, `Quest64`, `Quest70`, `Quest75`, `Quest79`, `Quest85`, `Quest88`, `Quest91`, `Quest92`, `Quest113`, `Quest117` Edible Coin, `Quest40`); `Quest109` Cropfall Basket has a trigger (`OpenCropfallBasket`) but no wiki table here. There is no edition or date field: a new edition rewrites the branch in place (`3rdYearAnni` holds the 5th anniversary; `OpenSummerCooler2` is opened by the Falloween Treat). `OLA[25]` is one counter shared by every box. The item's `desc_line1` names the edition where one exists ("IdleOn_is_5_years_old!"). The live event is the server variable `EventActive` (values in code: `CropFun`, `ValOn`, `WeeklyDealz`).

---

#### 4. Event item summons

- **Wiki tables:**
  - `Events/Easter #1 ""` — 6 rows; Chance, Enemy (Goldegg Capsule, 2022)
  - `Events/Easter #5 ""` — 5 rows (Goldegg Capsule, 2021)
  - `Events/Summer Break #8 ""` — 3 rows; Enemy, Chance (Beach Oyster, 2023)
- **Source:** `scripts.ActorEvents_38` `_customEvent_OpenEventBox` branches `EasterGoldEgg` (draw `c.randomFloatBetween(0,100)`, thresholds 37/58/70/87/90 → `mushG`, `babayaga`, `babaHour`, `poopBig`, `mini3a`, `babaMummy`), `OpenSummerOyster` (`2==c.randomInt(1,2)` → `crabcakeB` / `shovelY`), `EasterCandyBunny` (`38>c.randomInt(1,100)` → `sheepB` / `snakeY`), `OpenLoveLetter` (`slimeR`). Names from `scripts.MonsterDefinitions` (`Name`), *already read by `MonsterRepo`*. Status: *computed in code*.
- **Evidence:**
  - wiki `Events/Easter #1`: `|37%||{{Enemy|Green Mushroom}}`
  - game (8356815): `37>a.engine.getGameAttribute("DummyNumber")?a.engine.gameAttributes.h.DummyText2="mushG"` with `t=c.randomFloatBetween(0,100)`; `MonsterDefinitions.mushG.Name` = `Green_Mushroom`
- **Rows:** Easter #1 — **current; matches** (37 / 21 / 12 / 17 / 3 / 10 %: Green Mushroom, Baba Yaga, Biggie Hours, Dr Defecaus, Dilapidated Slush, King Doot). Summer Break #8 — **current; matches** (`|{{Enemy|Mr Blueberry}}||50%`; `2==c.randomInt(1,2)?…DummyText="crabcakeB":…DummyText="shovelY"`, Mr_Blueberry / Plasti_Doug). Easter #5 (82 / 8 / 5 / 3.5 / 1.5 %) — earlier edition, *not in the game's data*.
- **Proposed repository:** rows of `EventBoxRepo` (group 3) with `kind = monster` and `outcome` = monster id.
- **Columns:** as group 3; `outcome` is a monster id (str), `quantity_*` empty.
- **Unlabelled:** none.
- **Per event:** by summoning item (`Quest44`, `Quest50`, `Quest43`, `Quest39`); no edition field.

---

#### 5. Other

- **Wiki tables:**
  - `Events/Easter #3 ""` — 1 row; the `{{Quest}}` rows "Egg Shaped Lootboxes!" (2021)
  - `Events/Idle Skilling Crossover #0 ""` — 10 rows; Unlock Requirement, Reward, Days To Wait After Claiming The Previous Reward
  - `Events/Giftmas #9 "Dig Locations"` — 10 rows; date, reward (Giftmas 2021 daily login gifts)
- **Source:**
  - Easter #3 → `scripts.DialogueDefinitions` `Egggulyte` (quest `Egggulyte1`), *already read by `NpcRepo`*; name row `SceneNPCquestInfo` `["Egg_Shaped_Lootboxes!","Egggulyte","2","3"]`, *already read by `QuestNameRepo`*.
  - Idle Skilling Crossover #0 → `scripts.ActorEvents_345`, branch `"GiveIdleSkillingReward"==e` (offset ≈7870805), tiers `U` 0–9; *computed in code*. `CodeGrantRepo` holds only the `Trophy16` / `CardPack3` routes.
  - Giftmas #9 → *not in the game's data* (no code grants these day rewards).
- **Evidence:**
  - Easter #3: wiki `|rewards=5  {{ItemDisplay|Egg Capsule}}, 5  {{ItemDisplay|Gem}}`; game `"Rewards": ["Quest42", 5, "Quest43", 3, "PremiumGem", 5]`
  - Crossover: wiki `|Reach the Bog||{{ItemDisplay|Gem}} x550||4`; game tier 5 drops `q._customBlock_DropSomething("PremiumGem",50,…)` eleven times (`for(var nt=0;11>nt;)`) and tier 4 sets `a.engine.getGameAttribute("OptionsListAccount")[121]=4`.
- **Rows:**
  - Easter #3 — game rewards add 3 `Quest43` Gummy Bunny (the 2022 notes on the page say quests now award Gummy Bunnies); requirement "Open_Egg_Capsule:" 5 vs wiki "Find Egg Capsule: 5".
  - Crossover — game tier rewards: 0: `PremiumGem` 30 ×10 = 300; 1: `CardPack3` ×2; 2: `EquipmentHats76`; 3: `GemP9` Quality Obol Stack + `GemP10` Marvelous Obol Stack; 4: `Timecandy9` ×5 + `Pearl4` ×25; 5: Gem 50 ×11 = 550; 6: `GemP16` 3 ×10 = 30; 7: Gem 70 ×10 = 700; 8: `OLA[74]` +750; 9: `Trophy16`. Wait after claiming tier U: `OLA[121]` = 1 (tiers 0–1), U (tiers 2–7), 14 (tier 8). All match the wiki except tier 4: Cosmic Time Candy ×5 in game, ×2 on the wiki. "Unlock Requirement" (Idle Skilling milestones) is *not in the game's data*.
  - Giftmas #9 — none.
- **Proposed repository:** Easter #3: none (existing `NpcRepo` + `QuestNameRepo`). Crossover: `CrossoverRewardRepo`, model `CrossoverReward`, category `Events`, key `tier`, from an extraction pass over the `GiveIdleSkillingReward` branch. Giftmas #9: none.
- **Columns** (`CrossoverReward`):

  | Pos | Field (snake_case) | Type | Wiki column it fills | Sample (tier 5) |
  |---|---|---|---|---|
  | 0 | `tier` | Count | row order | 5 |
  | 1 | `item` | str | Reward | `PremiumGem` |
  | 2 | `quantity` | Count | Reward ("x550") | 550 (50 × 11 drops) |
  | 3 | `wait_days` | Count | Days To Wait (next row) | 5 |

- **Unlabelled:** `SceneNPCquestInfo` columns 2 and 3 of the Egggulyte row (`"2"`, `"3"`); the wiki prints difficulty 2, the section does not say which column that is. Crossover: `OLA[120]` (next claimable tier; `OLA[120]=Math.round(U+1)`) and `OLA[121]` (days to wait) are named by their dialogue ("wait_another_"+OLA[121]+"_days"); the reward code is matched against `Math.floor(1e6*u.getRandom())` seeded from the player name plus 150×tier.
- **Per event:** the quest is keyed by NPC (`Egggulyte`) and quest name (`Egggulyte1`); the crossover by tier `U`; neither carries a date.
