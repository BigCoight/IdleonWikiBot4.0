# Save-slot and ragged-index questions -- internal notes

What the public question list at `reports/questions-for-the-developer.md`
deliberately leaves out: which outstanding repositories an answer would
affect. Computed from the same pass over the deciphered logic, so the two
documents cannot drift apart. Not for the developer -- this names this
project's own repositories.

Build `1.22`. **2** save containers already answered (DNSM=cache, DummyNumbersStatManager=cache).

## Save containers still open

- `PixelHelperActor`: 591 sites, 22 slots
- `OptionsListAccount`: 357 sites, 179 slots
- `Holes`: 239 sites, 25 slots
- `Lv0`: 176 sites, 20 slots
- `UserInfo`: 120 sites, 1 slots
- `DummyList`: 97 sites, 3 slots
- `Spelunk`: 96 sites, 20 slots
- `Tasks`: 64 sites, 6 slots
- `GemItemsPurchased`: 60 sites, 32 slots
- `EquipmentOrder`: 56 sites, 3 slots
- `Sailing`: 43 sites, 3 slots
- `Bubba`: 40 sites, 6 slots
- `NONdummies`: 35 sites, 19 slots
- `Gaming`: 35 sites, 10 slots
- `PostOfficeInfo`: 35 sites, 4 slots
- `OptionsList`: 33 sites, 8 slots
- `GamingSprout`: 33 sites, 5 slots
- `RoyalG`: 32 sites, 7 slots
- `AnvilPAstats`: 32 sites, 5 slots
- `Sushi`: 32 sites, 7 slots
- `Ninja`: 30 sites, 6 slots
- `Cards`: 29 sites, 4 slots
- `SkillLevelsMAX`: 28 sites, 14 slots
- `DummyList3`: 27 sites, 5 slots
- `CauldronInfo`: 26 sites, 7 slots
- `EquipmentQuantity`: 24 sites, 1 slots
- `Breeding`: 23 sites, 4 slots
- `Summon`: 22 sites, 4 slots
- `dummyActor`: 22 sites, 2 slots
- `PlayerStuff`: 21 sites, 2 slots
- `Rift`: 21 sites, 2 slots
- `DungUpg`: 20 sites, 5 slots
- `Compass`: 18 sites, 5 slots
- `Divinity`: 14 sites, 3 slots
- `CauldronP2W`: 14 sites, 5 slots
- `SailChests`: 14 sites, 1 slots
- `Meals`: 13 sites, 2 slots
- `CookMaster`: 13 sites, 3 slots
- `PlayerMoveMaps`: 12 sites, 3 slots
- `FarmRank`: 12 sites, 2 slots
- `Dream`: 11 sites, 9 slots
- `Lab`: 10 sites, 3 slots
- `CauldronJobs`: 10 sites, 2 slots
- `TotemInfo`: 10 sites, 1 slots
- `UpgVault`: 9 sites, 1 slots
- `EquipmentMap`: 8 sites, 2 slots
- `MapMonstersList`: 7 sites, 1 slots
- `KillsLeft2Advance`: 7 sites, 5 slots
- `FurnaceLevels`: 7 sites, 6 slots
- `ExpReq0`: 6 sites, 1 slots
- `BugInfo`: 4 sites, 2 slots
- `FarmUpg`: 4 sites, 2 slots
- `_Queue`: 4 sites, 1 slots
- `Atoms`: 4 sites, 3 slots
- `Exp0`: 3 sites, 2 slots
- `Refinery`: 2 sites, 1 slots
- `DummyListDMGpixel`: 2 sites, 1 slots
- `ObolEquippedOrder`: 2 sites, 1 slots
- `ObolEquippedMap`: 2 sites, 1 slots
- `PetsStored`: 2 sites, 1 slots
- `Tess`: 2 sites, 1 slots
- `SkillLevels`: 1 sites, 1 slots
- `GuildTasks`: 1 sites, 1 slots
- `StampLevel`: 1 sites, 1 slots
- `Ribbon`: 1 sites, 1 slots
- `GetPlayersUsernames`: 1 sites, 1 slots

## Ragged indices still open

- `CosmoUpgrades[0]` -- unblocks CosmoUpgradeRepo
  - w9: `["25", "0", "Monumental_Vibes", "All_of…, ["1", "0", "String_is_Strung", "Adds_{_…, ["30", "0", "Wishy_Washy", "+{%_chance_…, ["35", "0", "Rupies_Everywhere", "Incre…, ["1", "0", "Profoun-tain", "Each_level_…, ["10", "0", "Confused_Bonus", "Who_am_I…, …`
- `EmperorBon[0]` -- unblocks EmperorBonusRepo
  - w12: `}x_Ninja_Stealth, }x_Deathbringer_Extra_Bones, $%_cheaper_Farming_Upgrades, +{_Opals, }x_Windwalker_Extra_Dust, +{%_Equinox_Bar_Fill_Rate, …`
- `HolesInfo[28]` -- unblocks AmplifierStoneRepo, BellActionRepo, BellBonusRepo, BellImprovementRepo, CourtCaseRepo, GambitBonusRepo, HarpNotesRepo, HarpStringsRepo, HoleJarBonusRepo, HoleJarRepo, MeasurementRepo, MonumentRepo, SedimentRepo, StudyRepo
  - w16: `BIGGER_BITE, Hounds_now_have_a_base_attack_value_of_{, ELUSIVE_INSTINCT, Hounds_now_require_{_Accuracy_for_100%_…, CANINE_RECOVERY, All_hounds_now_heal_{%_HP_every_3s, …`
- `HolesInfo[30]` -- unblocks AmplifierStoneRepo, BellActionRepo, BellBonusRepo, BellImprovementRepo, CourtCaseRepo, GambitBonusRepo, HarpNotesRepo, HarpStringsRepo, HoleJarBonusRepo, HoleJarRepo, MeasurementRepo, MonumentRepo, SedimentRepo, StudyRepo
  - w8: `1, 80, 300, 750, 2000, 5000, …`
- `HolesInfo[31]` -- unblocks AmplifierStoneRepo, BellActionRepo, BellBonusRepo, BellImprovementRepo, CourtCaseRepo, GambitBonusRepo, HarpNotesRepo, HarpStringsRepo, HoleJarBonusRepo, HoleJarRepo, MeasurementRepo, MonumentRepo, SedimentRepo, StudyRepo
  - w46: `Swords_deal_{~}_damage, +2_additional_Sword, You_can_Re-Throw_5_swords_per_story, +1_additional_Sword, You_get_1_Retelling_per_story, +1_additional_Sword, …`
- `HolesInfo[32]` -- unblocks AmplifierStoneRepo, BellActionRepo, BellBonusRepo, BellImprovementRepo, CourtCaseRepo, GambitBonusRepo, HarpNotesRepo, HarpStringsRepo, HoleJarBonusRepo, HoleJarRepo, MeasurementRepo, MonumentRepo, SedimentRepo, StudyRepo
  - w58: `+{%|Mining|Efficiency, }x_Bucket|Fill_Rate, }x|Cooking_Speed, +{%_EXP|Gain_for|Villagers, }x|Gaming_Bits|Gain, +{%_Chance|for_Bravery|Opals, …`
- `HolesInfo[45]` -- unblocks AmplifierStoneRepo, BellActionRepo, BellBonusRepo, BellImprovementRepo, CourtCaseRepo, GambitBonusRepo, HarpNotesRepo, HarpStringsRepo, HoleJarBonusRepo, HoleJarRepo, MeasurementRepo, MonumentRepo, SedimentRepo, StudyRepo
  - w7: `Creates_{_of_the_note_you're_tuned_to!_…, Has_a_{%_chance_of_finding_an_opal!_@_L…, Doesn't_do_anything..._but_its_LV_bonus…, Creates_{_of_the_tune,_and_notes_next_t…, Gives_{_EXP_to_all_string_types!_@_LV_b…, Creates_{_of_every_note_you_know!_@_LV_…, …`
- `HolesInfo[54]` -- unblocks AmplifierStoneRepo, BellActionRepo, BellBonusRepo, BellImprovementRepo, CourtCaseRepo, GambitBonusRepo, HarpNotesRepo, HarpStringsRepo, HoleJarBonusRepo, HoleJarRepo, MeasurementRepo, MonumentRepo, SedimentRepo, StudyRepo
  - w17: `+{%_VILLAGER|EXP_GAIN, +{%_BRAVERY|SWORD_MAX_DMG, +{%_BELL_RING|访_PING_RATE, +{%_HARP|NOTE_GAIN, +{%_DAILY|LAMP_WISHES, +{%_BUCKET|FILL_RATE, …`
- `HolesInfo[60]` -- unblocks AmplifierStoneRepo, BellActionRepo, BellBonusRepo, BellImprovementRepo, CourtCaseRepo, GambitBonusRepo, HarpNotesRepo, HarpStringsRepo, HoleJarBonusRepo, HoleJarRepo, MeasurementRepo, MonumentRepo, SedimentRepo, StudyRepo
  - w6: `+{%_Bell_Ring/hr, +{%_Bell_Clean/hr, +{%_Bell_Ring/hr, +{%_Bell_Ping/hr, +{%_Bell_Ring/hr, +{%_Bell_Ring/hr`
- `HolesInfo[68]` -- unblocks AmplifierStoneRepo, BellActionRepo, BellBonusRepo, BellImprovementRepo, CourtCaseRepo, GambitBonusRepo, HarpNotesRepo, HarpStringsRepo, HoleJarBonusRepo, HoleJarRepo, MeasurementRepo, MonumentRepo, SedimentRepo, StudyRepo
  - w20: `THE_WELL, MOTHERLODE, THE_DEN, BRAVERY, THE_BELL, THE_HARP, …`
- `HolesInfo[69]` -- unblocks AmplifierStoneRepo, BellActionRepo, BellBonusRepo, BellImprovementRepo, CourtCaseRepo, GambitBonusRepo, HarpNotesRepo, HarpStringsRepo, HoleJarBonusRepo, HoleJarRepo, MeasurementRepo, MonumentRepo, SedimentRepo, StudyRepo
  - w18: `You_only_lose_25%_sediment_when_bar_exp…, Every_layer_destroyed_lowers_the_resour…, Defeating_the_Golden_Hound_gives_a_}x_s…, Minimum_DMG_is_at_least_{%_of_Max,_and_…, Every_20th_Bell_Ring_gives_a_random_bon…, All_strings_give_2x_EXP,_and_have_a_1%_…, …`
- `NinjaInfo[33]` -- unblocks EventShopBonusRepo, MeritocratyBonusRepo, VoteBonusRepo
  - w6: `+{%_DMG, +{%_Skill_Eff, +{%_Drop_Rate, +{%_STR, +{%_AGI, +{%_WIS`
- `NinjaInfo[37]` -- unblocks EventShopBonusRepo, MeritocratyBonusRepo, VoteBonusRepo
  - w20: `1, 5, 20, 30, 60, 80, …`
- `NinjaInfo[39]` -- unblocks EventShopBonusRepo, MeritocratyBonusRepo, VoteBonusRepo
  - w112: `Golden_Tome_@_Adds_a_new_DMG_Multi_bonu…, 35, Stamp_Stack_@_Get_+3_Stamp_LVs_every_da…, 30, Bubble_Broth_@_Get_+5_LVs_for_a_random_…, 20, …`
- `PlayerCapacities[0]` -- unblocks StorageOrderRepo
  - w40: `["0", "1", "InvBag1"], ["1", "1", "InvBag2"], ["2", "1", "InvBag3"], ["3", "1", "InvBag4"], ["4", "1", "InvBag5"], ["5", "1", "InvBag6"], …`
- `PlayerCapacities[1]` -- unblocks StorageOrderRepo
  - w50: `["0", "1", "InvStorage1"], ["1", "1", "InvStorage2"], ["2", "1", "InvStorage3"], ["3", "1", "InvStorage4"], ["4", "1", "InvStorage5"], ["5", "1", "InvStorage6"], …`
- `Research[15]` -- unblocks SushiRepo
  - w32: `first, second, third, fourth, fifth, sixth, …`
- `Research[16]` -- unblocks SushiRepo
  - w32: `the_honorable, the_honorable, the_honorable, the_honorable, the_honorable, the_honorable, …`
- `Research[19]` -- unblocks SushiRepo
  - w32: `}x_Total_Damage_and_}x_Drop_Rate!_@_(NO…, +{%_AFK_gains_for_Research!_This_affect…, +{_new_Research_Magnifier_to_study_your…, Increases_the_Max_LV_of_'Blooming_Axe'_…, +{%_Damage_per_Weapon_POW._Based_on_you…, All_of_Bubba_the_Seal's_upgrades_are_}x…, …`
- `Research[46]` -- unblocks SushiRepo
  - w72: `}x_multiplier_to_Research_EXP_gain_@_Al…, All_Rank_EXP_gain_is_}x_higher_for_all_…, All_forms_of_Clearing_Mobs_in_order_to_…, All_Royal_Guardian_Outposts_in_World_1_…, +{_Research_Point, +{_Yellow_PTS_for_Cooking_Mastery, …`
- `RiftStuff[0]`
  - w16: `DEFEAT_500_MONSTERS_WITHIN_5_MIN._@_YOU…, KILL_200000_MONSTERS_WHILE_AFK._YOU'VE_…, COLLECT_3_RIFT_TEAR_DROPS_FROM_MOBS_WIT…, DEFEAT_THE_MEGA_MONSTER,_WHO_CAN_SELF_H…, DEFEAT_ALL_MOBS_BEFORE_THEY_RESPAWN_ON_…, KILL_A_LAVA_SKULL_MONSTER_ON_2_CHARS._S…, …`
- `RiftStuff[1]`
  - w65: `336, 421, Trap_Box_Vacuum, Filler, Filler, 505, …`
- `Spelunky[16]` -- unblocks BigFishBonusRepo, BubbaCharismaBonusRepo, BubbaGiftRepo, BubbaMegafleshRepo, ClamworksBonusRepo, DancingCoralBonusRepo, ElixirRepo, TomeEpilogueBonusRepo, TunnelRepo
  - w12: `For_the_current_player,_{%_of_all_stami…, Highlights_an_area_on_the_floor._@_The_…, Gives_the_current_player_a_50%_chance_t…, Boosts_your_amber_gain_by_+{%_per_10_st…, Boosts_POW_to_5x_your_normal_amount._@_…, For_the_next_2_depths,_whenever_an_obje…, …`
- `Spelunky[23]` -- unblocks BigFishBonusRepo, BubbaCharismaBonusRepo, BubbaGiftRepo, BubbaMegafleshRepo, ClamworksBonusRepo, DancingCoralBonusRepo, ElixirRepo, TomeEpilogueBonusRepo, TunnelRepo
  - w9: `+{%_Daily_Reef_Coral, +{%_Spelunking_POW, +{%_Spelunking_Amber_gain, }x_Class_EXP_gain, +{%_Research_EXP, +{%_Minehead_DMG潤Money, …`
- `Spelunky[27]` -- unblocks BigFishBonusRepo, BubbaCharismaBonusRepo, BubbaGiftRepo, BubbaMegafleshRepo, ClamworksBonusRepo, DancingCoralBonusRepo, ElixirRepo, TomeEpilogueBonusRepo, TunnelRepo
  - w9: `Pearls_you_find_are_worth_$_instead_of_…, Increases_the_total_number_of_clams_on_…, Pearls_have_a_$%_chance_to_be_worth_10x…, Boosts_pearl_value_based_on_your_Multik…, All_upgrades_are_$%_cheaper, Clams_now_drop_pure_pearls!_These_are_w…, …`
- `Spelunky[35]` -- unblocks BigFishBonusRepo, BubbaCharismaBonusRepo, BubbaGiftRepo, BubbaMegafleshRepo, ClamworksBonusRepo, DancingCoralBonusRepo, ElixirRepo, TomeEpilogueBonusRepo, TunnelRepo
  - w6: `}x____, -$%_Costs, }x_Happiness, +{%_Dice_luk, +{%_2x_LVs, +{%_Coins`
- `Spelunky[36]` -- unblocks BigFishBonusRepo, BubbaCharismaBonusRepo, BubbaGiftRepo, BubbaMegafleshRepo, ClamworksBonusRepo, DancingCoralBonusRepo, ElixirRepo, TomeEpilogueBonusRepo, TunnelRepo
  - w6: `Hustle, Rizz, Joy, Courage, Mindful, Savvy`
- `Spelunky[38]` -- unblocks BigFishBonusRepo, BubbaCharismaBonusRepo, BubbaGiftRepo, BubbaMegafleshRepo, ClamworksBonusRepo, DancingCoralBonusRepo, ElixirRepo, TomeEpilogueBonusRepo, TunnelRepo
  - w12: `+1%_Meat_Slices_produced_per_total_upgr…, Bubba's_IdleOn_Bonuses_are_all_1.20x_hi…, You_can_now_select_2_Gifts_at_the_start…, Bubba's_IdleOn_Bonuses_are_now_all_1.40…, +1_Dice_rolled,_+5_max_sides_per_Dice,_…, Double_tap_a_Charisma_Attribute_to_emul…, …`
- `Spelunky[39]` -- unblocks BigFishBonusRepo, BubbaCharismaBonusRepo, BubbaGiftRepo, BubbaMegafleshRepo, ClamworksBonusRepo, DancingCoralBonusRepo, ElixirRepo, TomeEpilogueBonusRepo, TunnelRepo
  - w6: `Beeg_Slice, Beach_Ball, Numbahs, Red_Die, Slabcakes, Surprise_Box`
- `Spelunky[40]` -- unblocks BigFishBonusRepo, BubbaCharismaBonusRepo, BubbaGiftRepo, BubbaMegafleshRepo, ClamworksBonusRepo, DancingCoralBonusRepo, ElixirRepo, TomeEpilogueBonusRepo, TunnelRepo
  - w6: `}x_extra_Meat_Slice_production_@_貴貯_@_G…, +{%_extra_happiness_for_Bubba_from_all_…, }x_faster_Charisma_attribute_level_up_r…, +{%_Dice_Luck,_making_low_rolls_more_ra…, {%_chance_for_10x_smoked_meat_@_貴貯_@_Sm…, +{%_chance_for_+1_LV_when_upgrading_whi…`
- `SummonEnemies[1]` -- unblocks SummonEnemyBonusRepo, SummonEnemyRepo
  - w133: `26, 27, 20, 21, 26, 20, …`
- `SummonEnemies[2]` -- unblocks SummonEnemyBonusRepo, SummonEnemyRepo
  - w133: `41, 18, 21, 17, 19, 17, …`
- `SummonEnemies[3]` -- unblocks SummonEnemyBonusRepo, SummonEnemyRepo
  - w133: `8, 9, 10, 11, 11, 10, …`
- `SummonEnemies[4]` -- unblocks SummonEnemyBonusRepo, SummonEnemyRepo
  - w133: `Jonesy_and_his_Lil_Mushies, Lex_and_her_Hoppy_Frogs, _, _, TP_Pete_Jr_and_his_Battle_Poops, _, …`
- `SummonEnemies[6]` -- unblocks SummonEnemyBonusRepo, SummonEnemyRepo
  - w32: `<x_Total_DMG, <x_Jade_Gain, <x_Farming_SPD, <x_Artifact_Find, +{_Lab_Con_Range, <x_All_Essence, …`
- `TournyStuff[13]`
  - w8: `Bronze, Silver, Gold, Diamond, Master, _, …`
- `TournyStuff[17]`
  - w8: `200, 200, 180, 170, 160, 200, …`
- `TournyStuff[41]`
  - w8: `Blunder_Hills_Meadow, Smolderin'_Plateau_Ridge, Mysterious_Unknown_Land, Mysterious_Unknown_Land, Mysterious_Unknown_Land, Mysterious_Unknown_Land, …`
- `TournyStuff[42]`
  - w9: `6, 24, 6, 6, 6, 6, …`
- `WeeklySHOP[0]` -- unblocks WeeklyShopRepo
  - w12: `["Galaxy_UI", "50", "UImain_a", "filler…, ["Hardwood_UI", "15", "UImain_b", "fill…, ["Deadwood_UI", "15", "UImain_c", "fill…, ["Corkboard_UI", "25", "UImain_d", "fil…, ["Catacomb_UI", "40", "UImain_e", "fill…, ["Rift_UI", "35", "UImain_f", "filler",…, …`

## Unnamed columns still open

**27** placeholder fields across **16** repositories, on **27** distinct columns of **16** sections. Asked per column, because a column two models both read is one question and not two.

The sampled values live here rather than in the public document. The person that one is written for wrote the tables, so naming a table and pointing at a position is the whole question; the person reading this one is trying to work out what the column is, and needs to see it.

### `BubbaUpg`

- `BubbaUpg` column 5 -- BubbaUpgrade.unread_column_5 (BubbaUpgradeRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`
- `BubbaUpg` column 6 -- BubbaUpgrade.unread_column_6 (BubbaUpgradeRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`

### `CompassUpg`

- `CompassUpg` column 6 -- CompassUpgrade.unread_column_6 (CompassUpgradeRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`

### `Dungeon3Jobs`

- `Dungeon3Jobs` column 2 -- DungeonJob.unread_column_2 (DungeonJobRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`

### `GamingUpgrades`

- `GamingUpgrades` column 1 -- GamingUpgrade.unread_column_1 (GamingUpgradeRepo)
  - `1`, `1`, `1`
- `GamingUpgrades` column 2 -- GamingUpgrade.unread_column_2 (GamingUpgradeRepo)
  - `1`, `1`, `1`
- `GamingUpgrades` column 3 -- GamingUpgrade.unread_column_3 (GamingUpgradeRepo)
  - `1`, `1`, `1`
- `GamingUpgrades` column 4 -- GamingUpgrade.unread_column_4 (GamingUpgradeRepo)
  - `1`, `1`, `1`

### `GrimoireUpg`

- `GrimoireUpg` column 7 -- GrimoireUpgrade.unread_column_7 (GrimoireUpgradeRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`
- `GrimoireUpg` column 8 -- GrimoireUpgrade.unread_column_8 (GrimoireUpgradeRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`

### `HolesInfo`

- `HolesInfo[67]`, `|`-separated, value 2 -- JarCollectible.unread_value_2 (JarCollectibleRepo)
  - `Filler`, `Filler`, `Filler`, `Filler`, `Filler`, `Filler`

### `LampWishes`

- `LampWishes` column 3 -- LampWish.unread_column_3 (LampWishRepo)
  - `1`, `0`, `1`, `0`, `1`, `1`

### `LegendTalents`

- `LegendTalents` column 3 -- LegendTalent.unread_column_3 (LegendTalentRepo)
  - `filler`, `filler`, `filler`, `filler`, `filler`, `filler`

### `MainQuests`

- `MainQuests` column 2 -- MainQuestLine.blue_marker_from (MainQuestRepo)

### `MarketExoticInfo`

- `MarketExoticInfo` column 5 -- ExoticMarketUpgrade.unread_column_5 (ExoticMarketUpgradeRepo)
  - `2`, `2`, `2`, `2`, `2`, `2`

### `NjEQ`

- `NjEQ` column 4 -- SneakingHandItem.equipped_value (SneakingItemRepo)
- `NjEQ` column 5 -- SneakingSymbol.unread_column_5 (SneakingItemRepo)

### `ResGridSquares`

- `ResGridSquares` column 3 -- ResearchGridBonus.unread_column_3 (ResearchGridBonusRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`
- `ResGridSquares` column 4 -- ResearchGridBonus.unread_column_4 (ResearchGridBonusRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`

### `SpelunkUpg`

- `SpelunkUpg` column 5 -- SpelunkingUpgrade.unread_column_5 (SpelunkingUpgradeRepo)
  - `1`, `1`, `1`, `1`, `1`, `1`
- `SpelunkUpg` column 9 -- SpelunkingUpgrade.max_level_unrounded (SpelunkingUpgradeRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`

### `TerritoryINF`

- `TerritoryINF` column 20 -- BreedingInfiniteTerritory.unread_column_20 (BreedingInfiniteTerritoryRepo)
  - `0`, `0`, `0`, `0`, `0`, `0`

### `Titans`

- `Titans` column 5 -- CompassTitan.unused_resistance_1 (CompassTitanRepo)
  - `1`, `1`, `1`, `1`, `1`, `1`
- `Titans` column 6 -- CompassTitan.unused_resistance_2 (CompassTitanRepo)
  - `1`, `1`, `1`, `1`, `1`, `1`
- `Titans` column 7 -- CompassTitan.unused_resistance_3 (CompassTitanRepo)
  - `1`, `1`, `1`, `1`, `1`, `1`
- `Titans` column 8 -- CompassTitan.unused_resistance_4 (CompassTitanRepo)
  - `1`, `1`, `1`, `1`, `1`, `1`

### `TrappingInfo`

- `TrappingInfo` column 3 -- TrappingCritter.unread_column_3 (TrappingCritterRepo)
  - `8`, `8`, `7`, `10`, `9`, `8`

### Not asked about

**3** more placeholder fields sit on **2** model(s) no repository declares as its own, and none of them is one column of a section's rows -- `StampData` unpacks a comma-packed description line, and `PostOfficeUpgrade` is one slot of a group that repeats three times along its row. Counted here rather than made into a question that would have to invent an address:

- `Scaling`: x1, x2
- `SpelunkingChapterBonus`: unread_column_7
