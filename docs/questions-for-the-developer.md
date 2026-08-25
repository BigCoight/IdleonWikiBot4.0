# Questions about Legends of Idleon's data

Questions about the game's own data, from reading the shipped logic. Where
the data suggests an answer it is offered as a guess -- confirming or
correcting one is quicker than explaining from scratch.

Section and index names are the game's own. All measurements are from build
`1.19`.

---

## 1. What does each numbered save slot hold?

**55** attributes are read at a literal slot number somewhere in the game's own formulas, **52** of them not the name of any table the game ships -- nothing can name their slots but the person who wrote the save format. Listed slots are the ones actually used, not the attribute's full width. **1794** call sites in total.

- `PixelHelperActor` -- 0-9, 11, 21-27
- `OptionsListAccount` -- 120 slots between 26 and 607
- `Holes` -- 0-1, 3, 5, 7-9, 11-19, 21-24, 26, 28, 31
- `UserInfo` -- 0
- `DummyList` -- 1-2
- `Spelunk` -- 0-2, 4-9, 11, 13-18, 44-46
- `Lv0` -- 0-4, 11-20
- `Sailing` -- 1-3
- `GemItemsPurchased` -- 2, 4, 8-11, 40-44, 58, 104, 106, 110, 116, 119-120, 123, 125, 129, 133, 135, 139
- `Ninja` -- 100, 102-103, 105-107
- `AnvilPAstats` -- 1-5
- `Tasks` -- 0, 2-4
- `Sushi` -- 0-5, 7
- `DungUpg` -- 0-2, 4-5
- `GamingSprout` -- 28-29, 32-33
- `Bubba` -- 0-5
- `SailChests` -- 0
- `Gaming` -- 0-3, 7-8, 12
- `NONdummies` -- 8, 14-21, 42, 46, 60, 67-68
- `Compass` -- 0-1, 3-4
- `Rift` -- 0-1
- `CookMaster` -- 0-2
- `CauldronInfo` -- 0-2, 4, 8, 10
- `EquipmentOrder` -- 0, 2
- `FarmRank` -- 0, 2
- `PlayerMoveMaps` -- 0-2
- `Cards` -- 0-1
- `UpgVault` -- 60
- `TotemInfo` -- 0
- `Summon` -- 0-3
- `Dream` -- 2, 6-8, 11, 14
- `Divinity` -- 24-25, 39
- `Lab` -- 0, 14
- `StatueLevels` -- 2, 6, 8-9, 15-16, 29
- `CauldronJobs` -- 0-1
- `PostOfficeInfo` -- 3
- `Meals` -- 0, 2
- `Breeding` -- 0-2
- `KillsLeft2Advance` -- 50, 101, 250
- `FarmUpg` -- 2, 10
- `MapMonstersList` -- 0
- `EquipmentMap` -- 0
- `EquipmentQuantity` -- 2
- `Exp0` -- 11
- `CauldronP2W` -- 4
- `Atoms` -- 5-6
- `OptionsList` -- 22
- `StampLevel` -- 2
- `PetsStored` -- 0
- `Ribbon` -- 92
- `GetPlayersUsernames` -- 0
- `PlayerStuff` -- 1

Three of these also happen to share a name with a table the game ships. Their slots mostly land inside that table's row count, but not always, so the table is not assumed to be the answer -- a slot number and a table row are two different kinds of thing that happen to look alike:

- `DungItems` -- 46; the shipped table has 48 rows, and 1 of 1 slots land inside that count
- `Research` -- 0-2, 4-5, 7-9, 11-12; the shipped table has 40 rows, and 10 of 10 slots land inside that count
- `TowerInfo` -- 2, 6, 62; the shipped table has 27 rows, and 2 of 3 slots land inside that count

## 2. What is at these ragged-section indices?

Each is one entry of a section whose entries have differing widths. `w` is
the number of values in that entry.

- `CosmoUpgrades[0]` w9 -- `["25", "0", "Monumental_Vibes", "All_of…, ["1", "0", "String_is_Strung", "Adds_{_…, ["30", "0", "Wishy_Washy", "+{%_chance_…, ["35", "0", "Rupies_Everywhere", "Incre…, ["1", "0", "Profoun-tain", "Each_level_…, ["10", "0", "Confused_Bonus", "Who_am_I…, …`
- `EmperorBon[0]` w12 -- `}x_Ninja_Stealth, }x_Deathbringer_Extra_Bones, $%_cheaper_Farming_Upgrades, +{_Opals, }x_Windwalker_Extra_Dust, +{%_Equinox_Bar_Fill_Rate, …`. Same width (w12) as `[1 = EmperorBon]` -- the same kind of table?
- `HolesInfo[54]` w17 -- `+{%_VILLAGER|EXP_GAIN, +{%_BRAVERY|SWORD_MAX_DMG, +{%_BELL_RING|访_PING_RATE, +{%_HARP|NOTE_GAIN, +{%_DAILY|LAMP_WISHES, +{%_BUCKET|FILL_RATE, …`. Same width (w17) as `[50 = CanWeAffordMeasurement]` -- the same kind of table?
- `NinjaInfo[37]` w20 -- `1, 5, 20, 30, 60, 80, …`. Same width (w20) as `[36 = LankRankUpgBonus]` -- the same kind of table?
- `NinjaInfo[39]` w102 -- `Golden_Tome_@_Adds_a_new_DMG_Multi_bonu…, 35, Stamp_Stack_@_Get_+3_Stamp_LVs_every_da…, 30, Bubble_Broth_@_Get_+5_LVs_for_a_random_…, 20, …`
- `PlayerCapacities[0]` w40 -- `["0", "1", "InvBag1"], ["1", "1", "InvBag2"], ["2", "1", "InvBag3"], ["3", "1", "InvBag4"], ["4", "1", "InvBag5"], ["5", "1", "InvBag6"], …`
- `PlayerCapacities[1]` w50 -- `["0", "1", "InvStorage1"], ["1", "1", "InvStorage2"], ["2", "1", "InvStorage3"], ["3", "1", "InvStorage4"], ["4", "1", "InvStorage5"], ["5", "1", "InvStorage6"], …`
- `Spelunky[6]` w15 -- `Pebble_Cove, Sedimeadow, Rustbelt_03, Blushpit, Chucklemire, Lunarheim, …`. Same width (w15) as `[0 = PlayerSelectSlots]` -- the same kind of table?
- `Spelunky[7]` w15 -- `6, 10, 19, 29, 39, 49, …`. Same width (w15) as `[0 = PlayerSelectSlots]` -- the same kind of table?
- `Spelunky[14]` w15 -- `World's_End_island_&_Omnipotent_Artifac…, Superbits_in_Gaming_now_has_a_2nd_page_…, Cards_can_now_be_upgraded_to_6-Star_Maj…, Unlocks_the_Exotic_Market_tab_&_Medal_s…, Teal_Summoning_is_now_available,_with_n…, +30_Max_LV_for_Cooking_Meals!_@_+1_Supe…, …`. Same width (w15) as `[0 = PlayerSelectSlots]` -- the same kind of table?
- `Spelunky[16]` w12 -- `For_the_current_player,_{%_of_all_stami…, Highlights_an_area_on_the_floor._@_The_…, Gives_the_current_player_a_50%_chance_t…, Boosts_your_amber_gain_by_+{%_per_10_st…, Boosts_POW_to_5x_your_normal_amount._@_…, For_the_next_2_depths,_whenever_an_obje…, …`. Same width (w12) as `[17 = ElixirEffectQTY]` -- the same kind of table?
- `Spelunky[23]` w9 -- `+{%_Daily_Reef_Coral, +{%_Spelunking_POW, +{%_Spelunking_Amber_gain, }x_Class_EXP_gain, +{%_Research_EXP, +{%_who_knows, …`. Same width (w9) as `[22 = DancingCoralCOST]` -- the same kind of table?
- `Spelunky[27]` w9 -- `Pearls_you_find_are_worth_$_instead_of_…, Increases_the_total_number_of_clams_on_…, Pearls_have_a_$%_chance_to_be_worth_10x…, Boosts_pearl_value_based_on_your_Multik…, All_upgrades_are_$%_cheaper, Clams_now_drop_pure_pearls!_These_are_w…, …`. Same width (w9) as `[22 = DancingCoralCOST]` -- the same kind of table?
- `Spelunky[35]` w6 -- `}x____, -$%_Costs, }x_Happiness, +{%_Dice_luk, +{%_2x_LVs, +{%_Coins`. Same width (w6) as `[18 = BigFishCost]` -- the same kind of table?
- `Spelunky[36]` w6 -- `Hustle, Rizz, Joy, Courage, Mindful, Savvy`. Same width (w6) as `[18 = BigFishCost]` -- the same kind of table?
- `Spelunky[38]` w12 -- `+1%_Meat_Slices_produced_per_total_upgr…, Bubba's_IdleOn_Bonuses_are_all_1.20x_hi…, You_can_now_select_2_Gifts_at_the_start…, Bubba's_IdleOn_Bonuses_are_now_all_1.40…, +1_Dice_rolled,_+5_max_sides_per_Dice,_…, Double_tap_a_Charisma_Attribute_to_emul…, …`. Same width (w12) as `[17 = ElixirEffectQTY]` -- the same kind of table?
- `Spelunky[39]` w6 -- `Beeg_Slice, Beach_Ball, Numbahs, Red_Die, Slabcakes, Surprise_Box`. Same width (w6) as `[18 = BigFishCost]` -- the same kind of table?
- `Spelunky[40]` w6 -- `}x_extra_Meat_Slice_production_@_貴貯_@_G…, +{%_extra_happiness_for_Bubba_from_all_…, }x_faster_Charisma_attribute_level_up_r…, +{%_Dice_Luck,_making_low_rolls_more_ra…, {%_chance_for_10x_smoked_meat_@_貴貯_@_Sm…, +{%_chance_for_+1_LV_when_upgrading_whi…`. Same width (w6) as `[18 = BigFishCost]` -- the same kind of table?
- `SummonEnemies[1]` w133 -- `26, 27, 20, 21, 26, 20, …`. Same width (w133) as `[5 = WinBonus]` -- the same kind of table?
- `SummonEnemies[2]` w133 -- `41, 18, 21, 17, 19, 17, …`. Same width (w133) as `[5 = WinBonus]` -- the same kind of table?
- `SummonEnemies[3]` w133 -- `8, 9, 10, 11, 11, 10, …`. Same width (w133) as `[5 = WinBonus]` -- the same kind of table?
- `SummonEnemies[4]` w133 -- `Jonesy_and_his_Lil_Mushies, Lex_and_her_Hoppy_Frogs, _, _, TP_Pete_Jr_and_his_Battle_Poops, _, …`. Same width (w133) as `[5 = WinBonus]` -- the same kind of table?
- `SummonEnemies[6]` w32 -- `<x_Total_DMG, <x_Jade_Gain, <x_Farming_SPD, <x_Artifact_Find, +{_Lab_Con_Range, <x_All_Essence, …`
- `WeeklySHOP[0]` w12 -- `["Galaxy_UI", "50", "UImain_a", "filler…, ["Hardwood_UI", "15", "UImain_b", "fill…, ["Deadwood_UI", "15", "UImain_c", "fill…, ["Corkboard_UI", "25", "UImain_d", "fil…, ["Catacomb_UI", "40", "UImain_e", "fill…, ["Rift_UI", "35", "UImain_f", "filler",…, …`
