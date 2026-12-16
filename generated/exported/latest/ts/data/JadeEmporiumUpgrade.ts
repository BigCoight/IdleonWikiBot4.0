import { GameText } from '../model/gameText';
import { JadeEmporiumUpgradeRowModel } from '../model/jadeEmporiumUpgradeRowModel';

export class JadeEmporiumUpgradeRowBase { constructor(public index: number, public data: JadeEmporiumUpgradeRowModel) { } }



export const initJadeEmporiumUpgrade = () => {
    return [    
        new JadeEmporiumUpgradeRowBase(0, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Quick_Ref_Access"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 0,
            "bonus": new GameText("Adds_the_Sneaking_skill_to_your_QuickRef_menu!_Manage_your_Ninja_Twins_from_anywhere!"),
            "position": 0,
            "price": 300
        }),
        new JadeEmporiumUpgradeRowBase(1, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Gold_Food_Beanstalk"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 1,
            "bonus": new GameText("Grows_a_giant_beanstalk_behind_the_ninja_castle!_Drop_a_stack_of_10,000_Gold_Food_to_add_it_with_the_beanstalk_and_permanently_gain_its_bonus!"),
            "position": 7,
            "price": 2673737.2017572057
        }),
        new JadeEmporiumUpgradeRowBase(2, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Supersized_Gold_Beanstacking"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 2,
            "bonus": new GameText("You_can_now_drop_a_stack_of_100,000_Gold_Food_to_supersize_it!_This_will_obviously_give_a_bigger_bonus,_and_will_even_enlargen_the_food_on_the_stalk!"),
            "position": 21,
            "price": 5392174451133.548
        }),
        new JadeEmporiumUpgradeRowBase(3, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Charmed,_I'm_Sure"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 3,
            "bonus": new GameText("All_your_Ninja_Twins_can_now_equip_two_of_the_same_charm_at_once!"),
            "position": 22,
            "price": 14866435423496.701
        }),
        new JadeEmporiumUpgradeRowBase(4, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Mob_Cosplay_Craze"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 4,
            "bonus": new GameText("Certain_monsters_in_World_6_will_now_have_a_rare_chance_to_drop_Ninja_Hats,_but_only_the_ones_you've_found_already_from_the_Ninja_Castle!"),
            "position": 35,
            "price": 1.7458114628156054e+22
        }),
        new JadeEmporiumUpgradeRowBase(5, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Level_Exemption"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 5,
            "bonus": new GameText("Completely_and_utterly_removes_the_UNDER-LEVELED_bonus_reduction_of_all_stamps_in_your_collection,_now_and_forever._Amen."),
            "position": 2,
            "price": 8306.3232
        }),
        new JadeEmporiumUpgradeRowBase(6, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Gaming_to_the_MAX"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 6,
            "bonus": new GameText("All_plant_types_in_Gaming_have_+1_Max_Evolution,_but_this_one_is_50,000x_rarer_than_normal_and_will_make_you_wonder_if_evolution_is_even_real_(it_is)"),
            "position": 26,
            "price": 843402905041792
        }),
        new JadeEmporiumUpgradeRowBase(7, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Revenge_of_the_Pickle"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 7,
            "bonus": new GameText("Adds_a_new_boss_page_to_the_left_of_World_1_in_Deathnote._Each_BoneJoePickle_in_your_inventory_counts_as_+1_Boss_Deathnote_Kill!"),
            "position": 15,
            "price": 11728855708.922926
        }),
        new JadeEmporiumUpgradeRowBase(8, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("The_Artifact_Matrix"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 8,
            "bonus": new GameText("Extends_the_Laboratory_Event_Horizon,_adding_another_bonus_to_connect_to!_In_particular,_a_boost_to_Artifact_Find_Chance!"),
            "position": 3,
            "price": 29237.495616000004
        }),
        new JadeEmporiumUpgradeRowBase(9, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("The_Slab_Matrix"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 9,
            "bonus": new GameText("Further_extends_the_Laboratory_Event_Horizon,_adding_another_bonus_to_connect_to!_In_particular,_a_boost_to_all_bonuses_from_the_Slab!"),
            "position": 16,
            "price": 32786134794.351467
        }),
        new JadeEmporiumUpgradeRowBase(10, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("The_Spirit_Matrix"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 10,
            "bonus": new GameText("Even_further_extends_the_Laboratory_Event_Horizon,_adding_another_bonus_to_connect_to!_In_particular,_a_boost_to_W6_Skill_exp_gain!"),
            "position": 24,
            "price": 112370588116246.05
        }),
        new JadeEmporiumUpgradeRowBase(11, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("The_Crop_Matrix"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 11,
            "bonus": new GameText("Yet_again_even_further_extends_the_Laboratory_Event_Horizon,_adding_another_bonus_to_connect_to!_In_particular,_a_boost_to_Crop_Depot!"),
            "position": 25,
            "price": 308115816772118.4
        }),
        new JadeEmporiumUpgradeRowBase(12, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("MSA_Expander_I"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 12,
            "bonus": new GameText("Adds_a_new_bonus_type_to_the_Miniature_Soul_Apparatus_in_World_3,_specifically_Farming_EXP!"),
            "position": 1,
            "price": 2018.52
        }),
        new JadeEmporiumUpgradeRowBase(13, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("MSA_Expander_II"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 13,
            "bonus": new GameText("Adds_a_new_bonus_type_to_the_Miniature_Soul_Apparatus_in_World_3,_specifically_Jade_Coin_Gain!"),
            "position": 12,
            "price": 526518764.08774996
        }),
        new JadeEmporiumUpgradeRowBase(14, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("MSA_Expander_III"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 14,
            "bonus": new GameText("Adds_a_new_bonus_type_to_the_Miniature_Soul_Apparatus_in_World_3,_specifically_All_Essence_Gain!"),
            "position": 18,
            "price": 254159335694.03723
        }),
        new JadeEmporiumUpgradeRowBase(15, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Deal_Sweetening"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 15,
            "bonus": new GameText("Earn_+25%_more_Magic_Beans_from_the_mysterious_Legumulyte_bean_merchant_found_in_the_Troll_Broodnest_map."),
            "position": 23,
            "price": 40909682961694.125
        }),
        new JadeEmporiumUpgradeRowBase(16, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("No_Meal_Left_Behind"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 16,
            "bonus": new GameText("Every_24_hours,_your_lowest_level_Meal_gets_+1_Lv._This_only_works_on_Meals_Lv_2_or_higher,_and_doesn't_trigger_on_days_you_don't_play."),
            "position": 13,
            "price": 1486978710.470063
        }),
        new JadeEmporiumUpgradeRowBase(17, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Jade_Coin_Magnetism"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 17,
            "bonus": new GameText("Adds_a_new_bonus_of_+5%_Jade_Coin_Gain_per_10_items_found_after_1000_items,_as_shown_at_The_Slab_in_World_5."),
            "position": 8,
            "price": 7825821.628152618
        }),
        new JadeEmporiumUpgradeRowBase(18, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Essence_Confetti"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 18,
            "bonus": new GameText("Adds_a_new_bonus_of_+3%_All_Essence_Gain_per_10_items_found_after_1000_items,_as_shown_at_The_Slab_in_World_5."),
            "position": 6,
            "price": 900434.4679089931
        }),
        new JadeEmporiumUpgradeRowBase(19, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Shrine_Collective_Bargaining_Agreement"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 19,
            "bonus": new GameText("Shrines_no_longer_lose_EXP_when_moved_around,_so_you_can_finally_bring_those_baddies_out_of_retirement!"),
            "position": 10,
            "price": 65064778.74163517
        }),
        new JadeEmporiumUpgradeRowBase(20, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Papa_Blob's_Quality_Guarantee"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 20,
            "bonus": new GameText("Increases_the_Max_Level_of_all_cooking_meals_by_+10._Better_meals,_better_levels,_Papa_Blob's."),
            "position": 19,
            "price": 705113781442.2388
        }),
        new JadeEmporiumUpgradeRowBase(21, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Chef_Geustloaf's_Cutting_Edge_Philosophy"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 21,
            "bonus": new GameText("Increases_the_Max_Level_of_all_cooking_meals_by_+10_again!_But_oh_hoho,_you_sir_are_no_Chef_Geustloaf!_Good_luck_cooking_to_these_LVs!"),
            "position": 27,
            "price": 2304830349241355
        }),
        new JadeEmporiumUpgradeRowBase(22, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Crop_Depot_Scientist"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 22,
            "bonus": new GameText("Employs_a_friendly_scientist_blobulyte_to_keep_a_Data_Sheet_of_all_the_crops_you've_ever_found!"),
            "position": 4,
            "price": 95334.39949824
        }),
        new JadeEmporiumUpgradeRowBase(23, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Science_Environmentally_Sourced_Pencil"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 23,
            "bonus": new GameText("Adds_a_new_bonus_type_to_your_crop_scientist's_Data_Sheet!_Specifically_'+15%_Cash_from_Mobs'_per_crop_found!"),
            "position": 17,
            "price": 91399047387.54865
        }),
        new JadeEmporiumUpgradeRowBase(24, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Science_Pen"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 24,
            "bonus": new GameText("Adds_a_new_bonus_type_to_your_crop_scientist's_Data_Sheet!_Specifically_'1.02x_Plant_Evolution_Chance_in_Gaming_(multiplicative)'_per_Crop!"),
            "position": 9,
            "price": 22659559.187610283
        }),
        new JadeEmporiumUpgradeRowBase(25, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Science_Marker"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 25,
            "bonus": new GameText("Adds_a_new_bonus_type_to_your_crop_scientist's_Data_Sheet!_Specifically_'+8%_Jade_Coin_Gain'_per_Crop!"),
            "position": 11,
            "price": 185590774.88264015
        }),
        new JadeEmporiumUpgradeRowBase(26, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Science_Featherpen"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 26,
            "bonus": new GameText("Adds_a_new_bonus_type_to_your_crop_scientist's_Data_Sheet!_Specifically_'1.10x_Cooking_Speed_(multiplicative)'_per_Crop!"),
            "position": 14,
            "price": 4183254385.157553
        }),
        new JadeEmporiumUpgradeRowBase(27, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Reinforced_Science_Pencil"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 27,
            "bonus": new GameText("Adds_a_new_bonus_type_to_your_crop_scientist's_Data_Sheet!_Specifically_'+20%_Total_Damage'_per_Crop!"),
            "position": 5,
            "price": 297254.59335936
        }),
        new JadeEmporiumUpgradeRowBase(28, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Science_Crayon"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 28,
            "bonus": new GameText("Adds_a_new_bonus_type_to_your_crop_scientist's_Data_Sheet!_Specifically_'+7%_Shiny_Mob_Lv_Up_Rate_and_Mob_Breeding_Rate'_per_Crop!"),
            "position": 20,
            "price": 1951919511674.787
        }),
        new JadeEmporiumUpgradeRowBase(29, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Science_Paintbrush"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 29,
            "bonus": new GameText("Adds_a_new_bonus_type_to_your_crop_scientist's_Data_Sheet!_Specifically_'+0.1_Base_Critter_caught_in_Trapping'_per_Crop!"),
            "position": 32,
            "price": 3.0490824168117137e+19
        }),
        new JadeEmporiumUpgradeRowBase(30, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("New_Critter"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 30,
            "bonus": new GameText("Unlocks_a_new_critter_type_to_capture!_These_have_their_own_very_special_vial_in_Alchemy."),
            "position": 29,
            "price": 5.259182476889438e+16
        }),
        new JadeEmporiumUpgradeRowBase(31, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Ionized_Sigils"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 31,
            "bonus": new GameText("Sigils_can_now_be_upgraded_a_3rd_time._Push_past_lame_ol'_yellow,_and_further_increasing_those_sigil_boosts!"),
            "position": 33,
            "price": 2.5352754092714095e+20
        }),
        new JadeEmporiumUpgradeRowBase(32, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("The_Endercaptain"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 32,
            "bonus": new GameText("Adds_the_Endercaptain_to_Recruitment_pool._They're_very_rare,_and_have_a_hidden_account-wide_+25%_Loot_Multi_and_Artifact_Find."),
            "position": 34,
            "price": 2.1052116356572583e+21
        }),
        new JadeEmporiumUpgradeRowBase(33, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("True_Godly_Blessings"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 33,
            "bonus": new GameText("All_Divinity_Gods_give_1.05x_higher_Blessing_bonus_per_God_Rank._Whats_a_Blessing_bonus?_Select_a_god,_it's_the_one_on_the_bottom,_go_look."),
            "position": 37,
            "price": 1.1960694503439421e+24
        }),
        new JadeEmporiumUpgradeRowBase(34, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Brighter_Lighthouse_Bulb"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 34,
            "bonus": new GameText("You_can_now_find_3_additional_Artifacts_from_The_Edge_island."),
            "position": 30,
            "price": 4.391706838630675e+17
        }),
        new JadeEmporiumUpgradeRowBase(35, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Sovereign_Artifacts"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 35,
            "bonus": new GameText("You_can_now_find_Sovereign_Artifacts_from_sailing,_but_only_if_you've_found_the_Eldritch_form_first."),
            "position": 28,
            "price": 6288500694327210
        }),
        new JadeEmporiumUpgradeRowBase(36, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("New_Bribes"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 36,
            "bonus": new GameText("Mr._Pigibank_is_up_to_no_good_once_again,_and_he's_looking_to_get_some_funding_from_his_favorite_patron..._you._Well,_your_wallet_specifically."),
            "position": 36,
            "price": 1.4459249279686715e+23
        }),
        new JadeEmporiumUpgradeRowBase(37, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Laboratory_Bling"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 37,
            "bonus": new GameText("Adds_3_new_Jewels_to_unlock_at_the_Jewel_Spinner_in_W4_Town._Or,_get_one_for_free_every_700_total_Lab_LV_as_shown_in_Rift_Skill_Mastery."),
            "position": 31,
            "price": 3.661938184047181e+18
        }),
        new JadeEmporiumUpgradeRowBase(38, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Science_Highlighter"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 38,
            "bonus": new GameText("Adds_a_new_bonus_type_to_your_crop_scientist!_Specifically_'+1%_Drop_Rate'_per_Crop_after_100!_So_having_105_crops_would_only_give_+5%"),
            "position": 38,
            "price": 9.881987361367759e+24
        }),
        new JadeEmporiumUpgradeRowBase(39, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Emperor_Season_Pass"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 39,
            "bonus": new GameText("There_is_now_a_50%_chance_to_get_+2_visits_to_the_Emperor_every_day,_and_your_maximum_visits_goes_up_from_6_to_11"),
            "position": 39,
            "price": 1.304800134738075e+28
        }),
        new JadeEmporiumUpgradeRowBase(40, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Science_Fancy_Pen"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 40,
            "bonus": new GameText("Adds_the_'Spelunky'_bonus_to_your_scientist,_which_boosts_both_POW_and_Amber_gain_by_5%_per_Crop_after_200!_So_having_210_crops_only_gives_+50%"),
            "position": 40,
            "price": 1.7208763928144255e+31
        }),
        new JadeEmporiumUpgradeRowBase(41, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Palette_Slot"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 41,
            "bonus": new GameText("Unlocks_+1_Palette_Slot_in_Gaming!_This_would_be_kinda_pointless_on_it's_own..._so_it_comes_with_+100%_Palette_Luck!"),
            "position": 41,
            "price": 2.267123124073602e+34
        }),
        new JadeEmporiumUpgradeRowBase(42, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Another_Gallery_Podium"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 42,
            "bonus": new GameText("Pardon_my_interruption_sir,_but_I_must_urge_you_to_buy_this_upgrade..._another_podium_slot_for_your_Gallery_would_be_most_becoming_indeed!"),
            "position": 42,
            "price": 2.983552217387991e+37
        }),
        new JadeEmporiumUpgradeRowBase(43, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Coral_Conservationism"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 43,
            "bonus": new GameText("Boosts_daily_coral_gain_at_the_Coral_Reef_in_World_7_in_Shimmerfin_Deep_Town_in_the_game_IdleOn_on_the_Left_side_of_the_map_by_+20%"),
            "position": 43,
            "price": 3.9222769329821743e+40
        }),
        new JadeEmporiumUpgradeRowBase(44, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Science_Chalk"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 44,
            "bonus": new GameText("Adds_a_new_bonus_type_to_your_crop_scientist!_Specifically_'+1%_Research_EXP'_per_10_Crops_after_200!_So_240_crops_would_only_give_+4%"),
            "position": 44,
            "price": 5.151118232007698e+43
        }),
        new JadeEmporiumUpgradeRowBase(45, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Depth_Charge_Disposal"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 45,
            "bonus": new GameText("All_Minehead_opponents_in_Mr._Minehead's_Depth_Charge_game_have_1_less_Depth_Charge_to_deploy!_Less_mines_means_less_booms!"),
            "position": 45,
            "price": 2.0274814473328748e+49
        }),
        new JadeEmporiumUpgradeRowBase(46, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Optimal_Optometry"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 46,
            "bonus": new GameText("Your_Optical_Monocles_give_1.35x_more_Insight_EXP/hr,_and_your_Kaleidoscopes_have_a_1.06x_larger_boost_to_adjacent_magnifiers!"),
            "position": 46,
            "price": 7.972507451525067e+54
        }),
        new JadeEmporiumUpgradeRowBase(47, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("Menagerie_Maxxing"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 47,
            "bonus": new GameText("You_get_+1_extra_mission_in_the_Luminous_Menagerie,_as_well_as_a_small_but_noble_1.10x_hourly_Lumi_gains_multiplier!"),
            "position": 47,
            "price": 3.132038616904392e+60
        }),
        new JadeEmporiumUpgradeRowBase(48, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("UNDER_CONSTRUCTION"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 48,
            "bonus": new GameText("This_bonus_isn't_out_yet,_so_you_cant_buy_it!_Please_come_back_in_a_few_updates,_I_made_myself_clear_before!"),
            "position": undefined,
            "price": undefined
        }),
        new JadeEmporiumUpgradeRowBase(49, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("UNDER_CONSTRUCTION"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 49,
            "bonus": new GameText("This_bonus_isn't_out_yet._'nuff_said."),
            "position": undefined,
            "price": undefined
        }),
        new JadeEmporiumUpgradeRowBase(50, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("UNDER_CONSTRUCTION"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 49,
            "bonus": new GameText("This_bonus_isn't_out_yet._'nuff_said."),
            "position": undefined,
            "price": undefined
        }),
        new JadeEmporiumUpgradeRowBase(51, <JadeEmporiumUpgradeRowModel>{
            "name": new GameText("UNDER_CONSTRUCTION"),
            "cost": 500,
            "costMultiplier": 1,
            "imageId": 49,
            "bonus": new GameText("This_bonus_isn't_out_yet._'nuff_said."),
            "position": undefined,
            "price": undefined
        })    
]
}
