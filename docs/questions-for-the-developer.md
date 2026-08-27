# Questions about Legends of Idleon's data

Questions about the game's own data, from reading the shipped logic. Where
the data suggests an answer it is offered as a guess -- confirming or
correcting one is quicker than explaining from scratch.

Section and index names are the game's own. All measurements are from build
`1.20a`.

---

## 1. What does each numbered save slot hold?

**56** attributes are read at a literal slot number somewhere in the game's own formulas, **53** of them not the name of any table the game ships -- nothing can name their slots but the person who wrote the save format. Listed slots are the ones actually used, not the attribute's full width. **1819** call sites in total.

- `PixelHelperActor` -- 0-9, 11, 21-27
- `OptionsListAccount` -- 120 slots between 26 and 607
- `Holes` -- 0-1, 3, 5, 7-9, 11-19, 21-24, 26, 28, 31
- `DummyList` -- 1-2
- `UserInfo` -- 0
- `Spelunk` -- 0-2, 4-9, 11, 13-18, 44-47
- `Lv0` -- 0-4, 11-20
- `Sailing` -- 1-3
- `GemItemsPurchased` -- 2, 4, 8-11, 40-44, 58, 104, 106, 110, 116, 119-120, 123, 125, 129, 133, 135, 139
- `Ninja` -- 100, 102-103, 105-107
- `AnvilPAstats` -- 1-5
- `Tasks` -- 0, 2-4
- `Sushi` -- 0-5, 7
- `RoyalG` -- 0-3, 5, 22-23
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
- `Research` -- 0-2, 4-5, 7-9, 11-12; the shipped table has 44 rows, and 10 of 10 slots land inside that count
- `TowerInfo` -- 2, 6, 62; the shipped table has 27 rows, and 2 of 3 slots land inside that count

## 2. What is at these ragged-section indices?

Each is one entry of a section whose entries have differing widths. `w` is
the number of values in that entry.

- `CosmoUpgrades[0]` w9 -- `["25", "0", "Monumental_Vibes", "All_of…, ["1", "0", "String_is_Strung", "Adds_{_…, ["30", "0", "Wishy_Washy", "+{%_chance_…, ["35", "0", "Rupies_Everywhere", "Incre…, ["1", "0", "Profoun-tain", "Each_level_…, ["10", "0", "Confused_Bonus", "Who_am_I…, …`
- `EmperorBon[0]` w12 -- `}x_Ninja_Stealth, }x_Deathbringer_Extra_Bones, $%_cheaper_Farming_Upgrades, +{_Opals, }x_Windwalker_Extra_Dust, +{%_Equinox_Bar_Fill_Rate, …`. Same width (w12) as `[1 = EmperorBon]` -- the same kind of table?
- `HolesInfo[28]` w16 -- `BIGGER_BITE, Hounds_now_have_a_base_attack_value_of_{, ELUSIVE_INSTINCT, Hounds_now_require_{_Accuracy_for_100%_…, CANINE_RECOVERY, All_hounds_now_heal_{%_HP_every_3s, …`
- `HolesInfo[30]` w8 -- `1, 80, 300, 750, 2000, 5000, …`
- `HolesInfo[31]` w46 -- `Swords_deal_{~}_damage, +2_additional_Sword, You_can_Re-Throw_5_swords_per_story, +1_additional_Sword, You_get_1_Retelling_per_story, +1_additional_Sword, …`
- `HolesInfo[32]` w58 -- `+{%|Mining|Efficiency, }x_Bucket|Fill_Rate, }x|Cooking_Speed, +{%_EXP|Gain_for|Villagers, }x|Gaming_Bits|Gain, +{%_Chance|for_Bravery|Opals, …`
- `HolesInfo[45]` w7 -- `Creates_{_of_the_note_you're_tuned_to!_…, Has_a_{%_chance_of_finding_an_opal!_@_L…, Doesn't_do_anything..._but_its_LV_bonus…, Creates_{_of_the_tune,_and_notes_next_t…, Gives_{_EXP_to_all_string_types!_@_LV_b…, Creates_{_of_every_note_you_know!_@_LV_…, …`. Same width (w7) as `[47 = HarpStringLVbonus]` -- the same kind of table?
- `HolesInfo[54]` w17 -- `+{%_VILLAGER|EXP_GAIN, +{%_BRAVERY|SWORD_MAX_DMG, +{%_BELL_RING|访_PING_RATE, +{%_HARP|NOTE_GAIN, +{%_DAILY|LAMP_WISHES, +{%_BUCKET|FILL_RATE, …`. Same width (w17) as `[50 = CanWeAffordMeasurement]` -- the same kind of table?
- `HolesInfo[60]` w6 -- `+{%_Bell_Ring/hr, +{%_Bell_Clean/hr, +{%_Bell_Ring/hr, +{%_Bell_Ping/hr, +{%_Bell_Ring/hr, +{%_Bell_Ring/hr`. Same width (w6) as `[61 = BellMethodsQTY]` -- the same kind of table?
- `HolesInfo[68]` w20 -- `THE_WELL, MOTHERLODE, THE_DEN, BRAVERY, THE_BELL, THE_HARP, …`. Same width (w20) as `[70 = StudyBolaiaBonuses]` -- the same kind of table?
- `HolesInfo[69]` w18 -- `You_only_lose_25%_sediment_when_bar_exp…, Every_layer_destroyed_lowers_the_resour…, Defeating_the_Golden_Hound_gives_a_}x_s…, Minimum_DMG_is_at_least_{%_of_Max,_and_…, Every_20th_Bell_Ring_gives_a_random_bon…, All_strings_give_2x_EXP,_and_have_a_1%_…, …`
- `NinjaInfo[37]` w20 -- `1, 5, 20, 30, 60, 80, …`. Same width (w20) as `[36 = LankRankUpgBonus]` -- the same kind of table?
- `NinjaInfo[39]` w102 -- `Golden_Tome_@_Adds_a_new_DMG_Multi_bonu…, 35, Stamp_Stack_@_Get_+3_Stamp_LVs_every_da…, 30, Bubble_Broth_@_Get_+5_LVs_for_a_random_…, 20, …`
- `PlayerCapacities[0]` w40 -- `["0", "1", "InvBag1"], ["1", "1", "InvBag2"], ["2", "1", "InvBag3"], ["3", "1", "InvBag4"], ["4", "1", "InvBag5"], ["5", "1", "InvBag6"], …`
- `PlayerCapacities[1]` w50 -- `["0", "1", "InvStorage1"], ["1", "1", "InvStorage2"], ["2", "1", "InvStorage3"], ["3", "1", "InvStorage4"], ["4", "1", "InvStorage5"], ["5", "1", "InvStorage6"], …`
- `Spelunky[16]` w12 -- `For_the_current_player,_{%_of_all_stami…, Highlights_an_area_on_the_floor._@_The_…, Gives_the_current_player_a_50%_chance_t…, Boosts_your_amber_gain_by_+{%_per_10_st…, Boosts_POW_to_5x_your_normal_amount._@_…, For_the_next_2_depths,_whenever_an_obje…, …`. Same width (w12) as `[17 = ElixirEffectQTY]` -- the same kind of table?
- `Spelunky[23]` w9 -- `+{%_Daily_Reef_Coral, +{%_Spelunking_POW, +{%_Spelunking_Amber_gain, }x_Class_EXP_gain, +{%_Research_EXP, +{%_who_knows, …`. Same width (w9) as `[22 = DancingCoralCOST]` -- the same kind of table?
- `Spelunky[27]` w9 -- `Pearls_you_find_are_worth_$_instead_of_…, Increases_the_total_number_of_clams_on_…, Pearls_have_a_$%_chance_to_be_worth_10x…, Boosts_pearl_value_based_on_your_Multik…, All_upgrades_are_$%_cheaper, Clams_now_drop_pure_pearls!_These_are_w…, …`. Same width (w9) as `[22 = DancingCoralCOST]` -- the same kind of table?
- `Spelunky[35]` w6 -- `}x____, -$%_Costs, }x_Happiness, +{%_Dice_luk, +{%_2x_LVs, +{%_Coins`. Same width (w6) as `[37 = CharismaBonus]` -- the same kind of table?
- `Spelunky[36]` w6 -- `Hustle, Rizz, Joy, Courage, Mindful, Savvy`. Same width (w6) as `[37 = CharismaBonus]` -- the same kind of table?
- `Spelunky[38]` w12 -- `+1%_Meat_Slices_produced_per_total_upgr…, Bubba's_IdleOn_Bonuses_are_all_1.20x_hi…, You_can_now_select_2_Gifts_at_the_start…, Bubba's_IdleOn_Bonuses_are_now_all_1.40…, +1_Dice_rolled,_+5_max_sides_per_Dice,_…, Double_tap_a_Charisma_Attribute_to_emul…, …`. Same width (w12) as `[17 = ElixirEffectQTY]` -- the same kind of table?
- `Spelunky[39]` w6 -- `Beeg_Slice, Beach_Ball, Numbahs, Red_Die, Slabcakes, Surprise_Box`. Same width (w6) as `[37 = CharismaBonus]` -- the same kind of table?
- `Spelunky[40]` w6 -- `}x_extra_Meat_Slice_production_@_貴貯_@_G…, +{%_extra_happiness_for_Bubba_from_all_…, }x_faster_Charisma_attribute_level_up_r…, +{%_Dice_Luck,_making_low_rolls_more_ra…, {%_chance_for_10x_smoked_meat_@_貴貯_@_Sm…, +{%_chance_for_+1_LV_when_upgrading_whi…`. Same width (w6) as `[37 = CharismaBonus]` -- the same kind of table?
- `SummonEnemies[1]` w133 -- `26, 27, 20, 21, 26, 20, …`. Same width (w133) as `[5 = WinBonus]` -- the same kind of table?
- `SummonEnemies[2]` w133 -- `41, 18, 21, 17, 19, 17, …`. Same width (w133) as `[5 = WinBonus]` -- the same kind of table?
- `SummonEnemies[3]` w133 -- `8, 9, 10, 11, 11, 10, …`. Same width (w133) as `[5 = WinBonus]` -- the same kind of table?
- `SummonEnemies[4]` w133 -- `Jonesy_and_his_Lil_Mushies, Lex_and_her_Hoppy_Frogs, _, _, TP_Pete_Jr_and_his_Battle_Poops, _, …`. Same width (w133) as `[5 = WinBonus]` -- the same kind of table?
- `SummonEnemies[6]` w32 -- `<x_Total_DMG, <x_Jade_Gain, <x_Farming_SPD, <x_Artifact_Find, +{_Lab_Con_Range, <x_All_Essence, …`
- `WeeklySHOP[0]` w12 -- `["Galaxy_UI", "50", "UImain_a", "filler…, ["Hardwood_UI", "15", "UImain_b", "fill…, ["Deadwood_UI", "15", "UImain_c", "fill…, ["Corkboard_UI", "25", "UImain_d", "fil…, ["Catacomb_UI", "40", "UImain_e", "fill…, ["Rift_UI", "35", "UImain_f", "filler",…, …`


## 3. What do these columns hold?

**182** columns across **51** tables are read without anything naming them, so whatever reads them has to call them by their position. Every other column of these tables is understood; these are the leftovers. Sampled values are the first few rows, exactly as the table holds them.

(188 readers, 182 distinct columns -- some of these tables are read in more than one place, and the same column is not a different question for each.)

### `AccountWideQuests`

The table could not be read to sample it.

- column 1
- column 2

### `AlchemyDescription` -- 244 rows

First row: 0=`ROID_RAGIN`  1=`1`  2=`0`  3=`addDECAY`  4=`0`  5=`Copper`  6=`Liquid1`  7=`Blank`  8=`Blank`  9=`+{_Total_STR_for_all_players,_a…`  10=`0`  11=`1`  12=`2`  13=`0`  14=`0`  15=`TotalSTR`

- column 1 -- `1`, `2`, `50`, `23.5`, `100`, `4`
- column 2 -- `0`, `50`, `100`, `1.5`, `80`, `0`

### `ArcadeShopInfo` -- 72 rows, 7 values each

First row: 0=`+{_Base_Damage`  1=`1`  2=`0`  3=`add`  4=`_`  5=`+{_Dmg`  6=`-1`

- column 1 -- `1`, `0.2`, `60`, `60`, `60`, `4`
- column 2 -- `0`, `0`, `100`, `100`, `100`, `100`

### `ArcaneUpg` -- 63 rows, 10 values each

First row: 0=`Arcanist_Damage_製_(Tap_for_more…`  1=`8`  2=`1.08`  3=`0`  4=`999999`  5=`1`  6=`0`  7=`0`  8=`0`  9=`+{_Base_Damage_in_Arcanist_Form`

- column 3 -- `0`, `0`, `0`, `0`, `0`, `0`
- column 7 -- `0`, `0`, `0`, `0`, `0`, `0`
- column 8 -- `0`, `0`, `0`, `0`, `0`, `0`

### `ArmoryUpg` -- 83 rows, 10 values each

First row: 0=`Resource_Grades_製`  1=`1`  2=`1.00`  3=`0`  4=`1`  5=`1`  6=`0`  7=`0`  8=`0`  9=`Whenever_an_'Empty'_resource_ge…`

- column 3 -- `0`, `0`, `0`, `0`, `0`, `0`
- column 7 -- `0`, `0`, `0`, `0`, `0`, `0`
- column 8 -- `0`, `0`, `0`, `0`, `0`, `0`

### `BubbaUpg` -- 28 rows, 8 values each

First row: 0=`1st_Slice`  1=`1`  2=`1.07`  3=`1`  4=`999`  5=`0`  6=`0`  7=`Produce_+{_Meat_Slices_per_seco…`

- column 1 -- `1`, `1`, `.6`, `1`, `1`, `1.3`
- column 5 -- `0`, `0`, `0`, `0`, `0`, `0`
- column 6 -- `0`, `0`, `0`, `0`, `0`, `0`

### `ButtonTasks` -- 57 rows, 5 values each

First row: 0=`Have_a_total_of_{_STR_or_more`  1=`1000`  2=`exponent`  3=`1.045`  4=`0`

- column 4 -- `0`, `0`, `0`, `0`, `0`, `0`

### `CardStuff` -- 312 rows, 5 values each

First row: 0=`mushG`  1=`A0`  2=`5`  3=`+{_Base_HP`  4=`12`

- column 2 -- `5`, `10`, `6`, `7`, `8`, `9`
- column 4 -- `12`, `3`, `10`, `7`, `2`, `1`

### `ClassFamilyBonuses` -- 42 rows, 7 values each

First row: 0=`NO_FAMILY_BONUS`  1=`_`  2=`_`  3=`txt`  4=`_`  5=`_`  6=`txt`

- column 1 -- `_`, `0`, `1`, `6`, `5`, `1`
- column 2 -- `_`, `0`, `5`, `100`, `250`, `0`
- column 4 -- `_`, `_`, `_`, `_`, `_`, `_`
- column 5 -- `_`, `_`, `_`, `_`, `_`, `_`
- column 6 -- `txt`, `txt`, `txt`, `txt`, `txt`, `txt`

### `ColosseumInfo` -- 6 rows, 15 values each

First row: 0=`2`  1=`14`  2=`36`  3=`1`  4=`1071`  5=`53`  6=`10000`  7=`10000`  8=`50000`  9=`0`  10=`1`  11=`2`  12=`665`  13=`475`  14=`168`

- column 0 -- `2`, `52`, `103`, `152`, `202`, `252`
- column 1 -- `14`, `11`, `9`, `13`, `10`, `9`
- column 2 -- `36`, `68`, `115`, `164`, `215`, `265`
- column 3 -- `1`, `2`, `3`, `6`, `10`, `30`
- column 4 -- `1071`, `632`, `584`, `662`, `103`, `139`
- column 5 -- `53`, `86`, `355`, `380`, `10`, `536`
- column 9 -- `0`, `0`, `0`, `0`, `1`, `0`
- column 10 -- `1`, `0`, `0`, `0`, `1`, `1`
- column 11 -- `2`, `3`, `1`, `0`, `2`, `2`
- column 12 -- `665`, `475`, `50`, `300`, `900`, `590`
- column 13 -- `475`, `256`, `375`, `700`, `1020`, `470`
- column 14 -- `168`, `190`, `708`, `950`, `400`, `400`

### `CompanionDB` -- 174 rows, 12 values each

First row: 0=`babaMummy`  1=`All_Divinities_from_World_5_cou…`  2=`1`  3=`-66`  4=`-22`  5=`-14`  6=`2000`  7=`165`  8=`3000`  9=`240`  10=`All_Divinities_count_as_Active,…`  11=`1`

- column 3 -- `-66`, `-31`, `-26`, `-19`, `-6`, `0`
- column 4 -- `-22`, `6`, `16`, `20`, `0`, `0`
- column 5 -- `-14`, `-14`, `-19`, `-8`, `-11`, `-5`
- column 6 -- `2000`, `450`, `150`, `150`, `10`, `10`
- column 7 -- `165`, `125`, `120`, `110`, `80`, `70`

### `CompassUpg` -- 173 rows, 12 values each

First row: 0=`Pathfinder`  1=`2`  2=`1.10`  3=`0`  4=`1`  5=`1`  6=`0`  7=`693`  8=`540`  9=`0`  10=`0`  11=`You_can_open_portals_using_dust…`

- column 6 -- `0`, `0`, `0`, `0`, `0`, `0`
- column 7 -- `693`, `581`, `525`, `443`, `406`, `297`
- column 8 -- `540`, `470`, `377`, `444`, `347`, `385`
- column 9 -- `0`, `0`, `0`, `0`, `0`, `0`
- column 10 -- `0`, `0`, `0`, `0`, `0`, `0`

### `CoralReef` -- 6 rows, 14 values each

First row: 0=`Every_day_you_play,_your_Grind_…`  1=`15`  2=`10`  3=`1.25`  4=`243`  5=`0`  6=`274`  7=`22`  8=`324`  9=`19`  10=`31`  11=`171`  12=`389`  13=`_`

- column 1 -- `15`, `1`, `10`, `12`, `10`, `1`
- column 2 -- `10`, `10`, `15`, `10`, `40`, `10`
- column 3 -- `1.25`, `1.5`, `1.75`, `1.65`, `1.6`, `1.5`
- column 4 -- `243`, `300`, `236`, `263`, `290`, `300`
- column 5 -- `0`, `332`, `328`, `611`, `0`, `615`
- column 6 -- `274`, `63`, `248`, `270`, `13`, `52`
- column 7 -- `22`, `400`, `350`, `647`, `24`, `400`
- column 8 -- `324`, `300`, `309`, `325`, `95`, `300`
- column 9 -- `19`, `20`, `25`, `24`, `28`, `20`
- column 10 -- `31`, `0`, `0`, `0`, `13`, `0`
- column 11 -- `171`, `400`, `479`, `789`, `164`, `400`
- column 12 -- `389`, `400`, `381`, `384`, `189`, `400`

### `DreamUpg` -- 14 rows, 4 values each

First row: 0=`Equinox_Dreams`  1=`Unlocks_a_Dream_cloud_through_w…`  2=`5`  3=`0`

- column 2 -- `5`, `4`, `3`, `4`, `8`, `5`
- column 3 -- `0`, `0`, `0`, `9`, `10`, `1`

### `GamingPalette` -- 37 rows, 11 values each

First row: 0=`128`  1=`150`  2=`0`  3=`Olive_Green`  4=`10`  5=`0`  6=`5000`  7=`1.35`  8=`2100000`  9=`9`  10=`Nothing_yet...`

- column 9 -- `9`, `9`, `9`, `9`, `9`, `9`

### `GamingUpg` -- 72 rows, 4 values each

First row: 0=`x1.03₣_per_Achievement_you've_u…`  1=`1`  2=`9`  3=`Bits_Per|Achievement`

- column 1 -- `1`, `3`, `2`, `5`, `1`, `3`
- column 2 -- `9`, `10`, `12`, `16`, `22`, `44`

### `GamingUpgrades` -- 3 rows, 6 values each

First row: 0=`Sprout_Value`  1=`1`  2=`1`  3=`1`  4=`1`  5=`Sprouts_give_{_when_collected._…`

- column 1 -- `1`, `1`, `1`
- column 2 -- `1`, `1`, `1`
- column 3 -- `1`, `1`, `1`
- column 4 -- `1`, `1`, `1`

### `GrimoireUpg` -- 55 rows, 10 values each

First row: 0=`Wraith_Damage_製_(Tap_for_more_i…`  1=`8`  2=`1.10`  3=`0`  4=`999999`  5=`1`  6=`0`  7=`0`  8=`0`  9=`+{_Base_Damage_in_Wraith_Form`

- column 3 -- `0`, `0`, `0`, `0`, `0`, `0`
- column 7 -- `0`, `0`, `0`, `0`, `0`, `0`
- column 8 -- `0`, `0`, `0`, `0`, `0`, `0`

### `GuildBonuses` -- 18 rows, 12 values each

First row: 0=`Guild_Gifts`  1=`194`  2=`401`  3=`+{%_chance_for_an_extra_Guild_G…`  4=`700`  5=`100`  6=`decay`  7=`100`  8=`0`  9=`0`  10=`10`  11=`40`

- column 4 -- `700`, `40`, `70`, `10`, `10`, `30`
- column 5 -- `100`, `50`, `50`, `50`, `50`, `50`

### `HolesBuildings` -- 107 rows, 6 values each

First row: 0=`Opal_Dividends`  1=`0`  2=`0`  3=`6`  4=`1`  5=`Each_opal_invested_in_a_village…`

- column 1 -- `0`, `1`, `0`, `1`, `1`, `1`
- column 2 -- `0`, `0`, `0`, `0`, `1`, `2`
- column 4 -- `1`, `1`, `1`, `1`, `1`, `f`

### `IslandInfo` -- 17 rows, 9 values each

First row: 0=`Sahara`  1=`25`  2=`0`  3=`-1`  4=`-1`  5=`10`  6=`1.2`  7=`0,0`  8=`2`

- column 6 -- `1.2`, `3.5`, `4.6.3`, `5`, `1`, `7`

### `LampWishes` -- 12 rows, 5 values each

First row: 0=`More_Wishes`  1=`1`  2=`3`  3=`1`  4=`Your_wish_is_my_command..._wait…`

- column 1 -- `1`, `6`, `2`, `2`, `1`, `2`
- column 2 -- `3`, `0`, `2`, `0`, `.2`, `.5`
- column 3 -- `1`, `0`, `1`, `0`, `1`, `1`

### `LegendTalents` -- 50 rows, 6 values each

First row: 0=`Coral_Restoration`  1=`2`  2=`30`  3=`filler`  4=`+{%_Daily_Coral_gain`  5=`+{%_more_Daily_Coral_gained_eac…`

- column 3 -- `filler`, `filler`, `filler`, `filler`, `filler`, `filler`

### `MTXinfo` -- 144 rows, 8 values each

First row: 0=`Quest90`  1=`2_HOUR_LANTERN`  2=`Gives_you_a_Lantern_usable_item…`  3=`160`  4=`0`  5=`8`  6=`1`  7=`0`

- column 4 -- `0`, `1`, `2`, `3`, `4`, `5`

### `MainQuests`

The table could not be read to sample it.

- column 0
- column 1
- column 2

### `MarketExoticInfo` -- 80 rows, 6 values each

First row: 0=`SPROUTLUCK_I`  1=`}x_crop_evolution_chance`  2=`3`  3=`500`  4=`1`  5=`2`

- column 2 -- `3`, `5`, `6`, `7`, `9`, `11`
- column 3 -- `500`, `600`, `700`, `800`, `6`, `12`
- column 4 -- `1`, `1`, `1`, `1`, `1`, `1`
- column 5 -- `2`, `2`, `2`, `2`, `2`, `2`

### `MineheadUPG` -- 30 rows, 6 values each

First row: 0=`Base_Damage_I`  1=`9999`  2=`1.10`  3=`1`  4=`0`  5=`Boosts_your_base_damage_in_the_…`

- column 4 -- `0`, `0`, `0`, `0`, `0`, `0`

### `Occurrences` -- 80 rows, 8 values each

First row: 0=`Bored_Tree`  1=`1`  2=`14`  3=`553`  4=`484`  5=`1`  6=`1`  7=`Found_in_World_1,_where_boredom…`

- column 1 -- `1`, `3`, `5`, `6`, `8`, `10`
- column 2 -- `14`, `300`, `51`, `24`, `301`, `27`
- column 3 -- `553`, `1462`, `658`, `1173`, `993`, `551`
- column 4 -- `484`, `795`, `342`, `355`, `708`, `337`
- column 5 -- `1`, `2`, `3`, `4`, `5`, `6`
- column 6 -- `1`, `30`, `50`, `60`, `70`, `75`

### `OrbletMarket` -- 10 rows, 7 values each

First row: 0=`EMULSION`  1=`2`  2=`50`  3=`5`  4=`1`  5=`1`  6=`{%_chance_to_get_1M_statues_wor…`

- column 1 -- `2`, `3`, `5`, `10`, `25`, `20`
- column 2 -- `50`, `1.08`, `1.120`, `1.250`, `1.250`, `1.125`
- column 3 -- `5`, `200`, `100`, `50`, `50`, `100`
- column 4 -- `1`, `5`, `1`, `1`, `4`, `1`
- column 5 -- `1`, `1`, `1`, `4`, `1`, `1`

### `Owlz` -- 29 rows, 7 values each

First row: 0=`Feather|Generation`  1=`5`  2=`1.1`  3=`100`  4=`{/sec`  5=`Generates_}_feather_per_second`  6=`0`

- column 1 -- `5`, `350`, `500`, `3000`, `1000000.0`, `2000000.0`
- column 2 -- `1.1`, `25`, `1.11`, `1.16`, `14`, `1.12`
- column 3 -- `100`, `1000`, `2500`, `30000`, `750000`, `10000000.0`
- column 6 -- `0`, `0`, `0`, `0`, `0`, `0`

### `PetGenes` -- 36 rows, 7 values each

First row: 0=`Fighter`  1=`0`  2=`5`  3=`a`  4=`A`  5=`Throws_a_Rusty_Sword,_which_dea…`  6=`When_in_combat,_all_Mobs_on_tea…`

- column 2 -- `5`, `10`, `12`, `13`, `17`, `15`

### `PetStats` -- 102 rows

First row: 0=`mushG`  1=`0`  2=`2`  3=`10`  4=`3`  5=`1`

- column 1 -- `0`, `_`, `1`, `2`, `3`, `4`
- column 2 -- `2`, `2`, `2`, `2`, `2`, `2`
- column 3 -- `10`, `10`, `10`, `10`, `10`, `10`
- column 4 -- `3`, `3`, `3`, `3`, `3`, `3`

### `PrayerInfo` -- 25 rows, 10 values each

First row: 0=`Big_Brain_Time`  1=`+{%_Class_EXP`  2=`+{%_Max_HP_for_all_monsters`  3=`30`  4=`250`  5=`1`  6=`100`  7=`10`  8=`0`  9=`50`

- column 3 -- `30`, `30`, `25`, `20`, `5`, `10`
- column 4 -- `250`, `20`, `10`, `15`, `12`, `10`

### `ResGridSquares` -- 240 rows, 6 values each

First row: 0=`Name`  1=`1`  2=`1`  3=`0`  4=`0`  5=`desc`

- column 2 -- `1`, `1`, `1`, `1`, `1`, `1`
- column 3 -- `0`, `0`, `0`, `0`, `0`, `0`
- column 4 -- `0`, `0`, `0`, `0`, `0`, `0`
- column 5 -- `desc`, `desc`, `desc`, `desc`, `desc`, `desc`

### `RoyalResources` -- 80 rows, 4 values each

First row: 0=`93`  1=`361`  2=`1000000`  3=`5`

- column 0 -- `93`, `197`, `327`, `343`, `467`, `395`
- column 1 -- `361`, `151`, `115`, `281`, `403`, `198`
- column 2 -- `1000000`, `15000`, `1500`, `50000`, `50000`, `30000`
- column 3 -- `5`, `3`, `3`, `3`, `5`, `0`

### `SigilDesc` -- 24 rows, 13 values each

First row: 0=`BIG_MUSCLE`  1=`2`  2=`100`  3=`10`  4=`20`  5=`filler`  6=`Boosts_base_STR_by_+{`  7=`50000`  8=`40`  9=`250000`  10=`100`  11=`10000000`  12=`200`

- column 7 -- `50000`, `60000`, `70000`, `90000`, `100000`, `130000`
- column 8 -- `40`, `40`, `40`, `40`, `1000`, `30`
- column 9 -- `250000`, `300000`, `400000`, `500000`, `600000`, `700000`
- column 10 -- `100`, `100`, `100`, `100`, `5000`, `50`
- column 11 -- `10000000`, `20000000`, `30000000`, `50000000`, `60000000`, `100000000`
- column 12 -- `200`, `200`, `200`, `200`, `10000`, `60`

### `SpelunkRocks` -- 115 rows, 8 values each

First row: 0=`Smol_Pebbles`  1=`.01`  2=`1`  3=`1.0`  4=`0`  5=`1`  6=`0`  7=`1`

- column 2 -- `1`, `1`, `2`, `2`, `3`, `4`
- column 4 -- `0`, `0`, `0`, `0`, `0`, `1`
- column 5 -- `1`, `1`, `1`, `1`, `1`, `1.2`
- column 6 -- `0`, `2`, `6`, `11`, `16`, `20`
- column 7 -- `1`, `f`, `f`, `f`, `f`, `f`

### `SpelunkUpg` -- 68 rows, 14 values each

First row: 0=`Learning_the_POW`  1=`0.07`  2=`1.50`  3=`99999`  4=`1`  5=`1`  6=`0`  7=`0`  8=`0`  9=`0`  10=`_`  11=`_`  12=`+{_POW_per_total_Spelunking_LV_…`  13=`_`

- column 5 -- `1`, `1`, `1`, `1`, `1`, `1`
- column 8 -- `0`, `1`, `2`, `3`, `0`, `1`
- column 9 -- `0`, `0`, `0`, `0`, `0`, `0`

### `Spelunky[18]`, comma-separated -- 7 rows, 5 values each

First row: 0=`Advice_on_Life_and_Death`  1=`Well_uhh_dying_is_bad._@_+{%_fa…`  2=`10`  3=`26`  4=`filler`

- value 2 -- `10`, `8`, `20`, `10`, `25`, `10`
- value 3 -- `26`, `29`, `31`, `33`, `35`, `38`

### `StarQuests` -- 64 rows

First row: 0=`0`  1=`908`  2=`21`  3=`30`  4=`99`  5=`4`  6=`3`  7=`Reach_Lv_30_on_four_players_@_P…`  8=`1`

- column 1 -- `908`, `827`, `575`, `387`, `296`, `653`
- column 4 -- `99`, `99`, `99`, `99`, `99`, `30`
- column 5 -- `4`, `1`, `4`, `3`, `3`, `1`

### `SteamAchieves` -- 61 rows, 4 values each

First row: 0=`1`  1=`10`  2=`0`  3=`0`

- column 0 -- `1`, `1`, `1`, `20`, `40`, `60`
- column 1 -- `10`, `18`, `25`, `8`, `12`, `16`
- column 2 -- `0`, `0`, `0`, `0`, `0`, `0`
- column 3 -- `0`, `0`, `0`, `0`, `0`, `0`

### `SushiUPG` -- 45 rows, 6 values each

First row: 0=`Sushi_Slot`  1=`50`  2=`3.50`  3=`1`  4=`0`  5=`Adds_a_new_slot_for_your_Sushi_…`

- column 4 -- `0`, `0`, `0`, `0`, `0`, `0`

### `TDtraits` -- 9 rows, 6 values each

First row: 0=`+{%_chance_to_multi_hit`  1=`25`  2=`3`  3=`Hits_push_back_Non_Gigao_enemie…`  4=`5`  5=`5`

- column 1 -- `25`, `15`, `50`, `15`, `200`, `25`
- column 2 -- `3`, `4`, `4`, `4`, `4`, `0`
- column 4 -- `5`, `25`, `2`, `2`, `20`, `15`
- column 5 -- `5`, `5`, `5`, `5`, `1`, `9`

### `TaskDescriptions` -- 116 rows

First row: 0=`Faceless_Deathmachine`  1=`Defeat_a_total_of_{_monsters._T…`  2=`broken_homes|more_widows|sad_ch…`  3=`5`  4=`1|0|Was_it_worth_it?_All_that_b…`  5=`2000`  6=`10000`  7=`20000`  8=`100000`  9=`500000`  10=`2000000`  11=`6000000`  12=`12000000`  13=`25000000`  14=`50000000`

- column 2 -- `broken_homes|more_widows|sad_ch…`, `Blank420q`, `Blank420q`, `Bored_Bean|Slime|Carrotman|Giga…`, `Blank420q`, `Blank420q`
- column 3 -- `5`, `5`, `5`, `5`, `5`, `5`

### `TaskShopDesc` -- 48 rows, 12 values each

First row: 0=`Inventory_Bag_}_is_applied_to_e…`  1=`but_only_if_your_1st_character_…`  2=`0`  3=`0`  4=`0`  5=`5`  6=`1`  7=`bonusGiven`  8=`BonusPerLv`  9=`B|C|E|F|H|BCEFH`  10=`TaskSa1`  11=`0`

- column 2 -- `0`, `0`, `0`, `0`, `0`, `1`
- column 3 -- `0`, `0`, `0`, `0`, `0`, `6`
- column 4 -- `0`, `0`, `0`, `0`, `0`, `2`
- column 5 -- `5`, `10`, `12`, `10`, `10`, `5`
- column 6 -- `1`, `1`, `1`, `2`, `1`, `2`
- column 9 -- `B|C|E|F|H|BCEFH`, `Blank420q`, `Blank420q`, `Blank420q`, `Blank420q`, `Shoes|Pants|Torso|Helmet|Pendan…`
- column 11 -- `0`, `2`, `4`, `5`, `7`, `0`

### `Titans` -- 35 rows, 13 values each

First row: 0=`Mushgloom`  1=`100`  2=`1`  3=`3`  4=`600`  5=`1`  6=`1`  7=`1`  8=`1`  9=`0`  10=`10`  11=`9`  12=`17`

- column 1 -- `100`, `100`, `100`, `100`, `100`, `100`
- column 2 -- `1`, `14`, `24`, `28`, `30`, `15`
- column 3 -- `3`, `3`, `1`, `2`, `3`, `7`
- column 4 -- `600`, `520`, `600`, `420`, `480`, `520`
- column 5 -- `1`, `1`, `1`, `1`, `1`, `1`
- column 6 -- `1`, `1`, `1`, `1`, `1`, `1`
- column 7 -- `1`, `1`, `1`, `1`, `1`, `1`
- column 8 -- `1`, `1`, `1`, `1`, `1`, `1`
- column 9 -- `0`, `0`, `0`, `0`, `0`, `0`
- column 10 -- `10`, `15`, `20`, `25`, `10`, `500`
- column 11 -- `9`, `13`, `25`, `31`, `82`, `10`
- column 12 -- `17`, `0`, `11`, `1`, `54`, `7`

### `TrappingInfo` -- 11 rows, 7 values each

First row: 0=`16`  1=`1`  2=`Critter1`  3=`8`  4=`35`  5=`2`  6=`5`

- column 1 -- `1`, `2`, `6`, `8`, `8`, `1`
- column 3 -- `8`, `8`, `7`, `10`, `9`, `8`

### `UpgradeVault` -- 90 rows, 11 values each

First row: 0=`Bigger_Damage`  1=`8`  2=`1.025`  3=`0`  4=`500`  5=`1`  6=`0`  7=`0`  8=`0`  9=`+{_Damage._Monsters_hate_this_u…`  10=`_`

- column 3 -- `0`, `0`, `0`, `0`, `0`, `0`
- column 7 -- `0`, `0`, `0`, `0`, `0`, `0`
- column 8 -- `0`, `0`, `0`, `0`, `0`, `0`

### `WeeklySHOP` -- 21 rows, 5 values each

First row: 0=`Galaxy_UI`  1=`50`  2=`UImain_a`  3=`filler`  4=`0`

- column 4 -- `0`, `0`, `0`, `0`, `0`, `0`

### `WorshipBASEinfos` -- 8 rows, 9 values each

First row: 0=`3`  1=`130`  2=`goblinG`  3=`0`  4=`170`  5=`570`  6=`25`  7=`60`  8=`1`

- column 0 -- `3`, `5`, `9`, `15`, `30`, `55`
- column 1 -- `130`, `70`, `40`, `190`, `300`, `45`
- column 3 -- `0`, `21`, `38`, `56`, `74`, `91`
- column 4 -- `170`, `42`, `655`, `42`, `2`, `158`
- column 5 -- `570`, `357`, `200`, `357`, `493`, `362`
- column 6 -- `25`, `40`, `60`, `90`, `120`, `250`
- column 7 -- `60`, `250`, `1000`, `3000`, `8000`, `20000`
- column 8 -- `1`, `10`, `30`, `40`, `50`, `60`

### `ZenithMarket` -- 11 rows, 7 values each

First row: 0=`TRUE_ZEN`  1=`1`  2=`1.140`  3=`250`  4=`2`  5=`1`  6=`}x_higher_bonuses_from_Zenith_S…`

- column 5 -- `1`, `1`, `1`, `1`, `1`, `1`


## 4. What are these called?

**66** internal ids are used by the game's tables but have no display name in the item or monster definitions, so nothing in the data says what a player sees for them. Some are certainly unused slots; the ones that are not are the question.

### Used as an item -- 49 id(s)

- `Fishing Twine` -- in `FishToolkitInfo`
- `Fly` -- in `FishToolkitInfo`
- `GemP17`
- `GemP2`
- `GemP26`
- `GemP27`
- `GemP28`
- `GemP29`
- `GemP3`
- `GemP31`
- `GemP32`
- `GemP39`
- `GemP4`
- `GemP40`
- `GemP41`
- `GemP42`
- `GemP43`
- `GemP48`
- `GemP49`
- `GemP5`
- `GemP50`
- `GemP51`
- `GemP52`
- `GemP53`
- `GemP54`
- `GemP55`
- `GemP56`
- `GemP57`
- `GemP6`
- `GemP7`
- `GemP8`
- `GemQ18`
- `GemQ19`
- `InvBag10` -- in `PlayerCapacities`
- `InvBag11` -- in `PlayerCapacities`
- `InvBag12` -- in `PlayerCapacities`
- `InvBag13` -- in `PlayerCapacities`
- `InvBag14` -- in `PlayerCapacities`
- `InvBag15` -- in `PlayerCapacities`
- `InvBag16` -- in `PlayerCapacities`
- `InvBag17` -- in `PlayerCapacities`
- `InvBag18` -- in `PlayerCapacities`
- `ObolGold`
- `Pdaily0`
- `Pdaily1`
- `Quest116`
- `Quest2`
- `RibbonBig16`
- `Timecandy#`

### Used as a monster -- 17 id(s)

- `BirchTree2` -- in `MonsterDrops`
- `BirchTree3` -- in `MonsterDrops`
- `Boss6` -- in `MonsterDrops`
- `Fillerzz3` -- in `DungMobs`
- `GiantMobzz69` -- in `MonsterDrops`
- `GrasslandsBoss` -- in `MonsterDrops`
- `frogFiller1` -- in `MonsterDrops`
- `frogFiller1b` -- in `MonsterDrops`
- `frogFiller1d` -- in `MonsterDrops`
- `frogFiller3de` -- in `MonsterDrops`
- `frogFiller3drt` -- in `MonsterDrops`
- `frogFiller3ed` -- in `MonsterDrops`
- `frogFiller3fd` -- in `MonsterDrops`
- `shovel` -- in `CompanionDB`
- `slimmer` -- in `CompanionDB`
- `w7b8zzz` -- in `CompanionDB`
- `w7b9zzz` -- in `CompanionDB`
