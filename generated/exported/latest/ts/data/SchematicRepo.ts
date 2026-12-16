import { GameText } from '../model/gameText';
import { SchematicRepoRowModel } from '../model/schematicRepoRowModel';

export class SchematicRepoRowBase { constructor(public index: number, public data: SchematicRepoRowModel) { } }



export const initSchematicRepo = () => {
    return [    
        new SchematicRepoRowBase(0, <SchematicRepoRowModel>{
            "position": 0,
            "name": new GameText("Opal_Dividends"),
            "frame": 0,
            "costResource": 0,
            "flatCost": 6,
            "flatCostApplies": true,
            "description": new GameText("Each_opal_invested_in_a_villager_now_gives_them_125_EXP/hr,_instead_of_100_EXP/hr_@_Also_worry_not,_you_can_reset_your_opals_later_at_Cavern_7"),
            "cost": 6
        }),
        new SchematicRepoRowBase(1, <SchematicRepoRowModel>{
            "position": 1,
            "name": new GameText("Better_Buckets"),
            "frame": 1,
            "costResource": 0,
            "flatCost": 8,
            "flatCostApplies": true,
            "description": new GameText("Increases_the_base_fill_rate_of_all_Well_Buckets_from_10/hr_to_15/hr._IMPORTANT:You_can_click_on_the_buckets_for_more_info!"),
            "cost": 8
        }),
        new SchematicRepoRowBase(2, <SchematicRepoRowModel>{
            "position": 2,
            "name": new GameText("Loadin'_some_'Lode"),
            "frame": 1,
            "costResource": 0,
            "flatCost": 12,
            "flatCostApplies": true,
            "description": new GameText("Gives_+5_Bucket_Fill_Rate_per_Power_of_10_Motherlode_Ore_mined._You_have_mined_#_so_far!_@_Total_Bonus:_+{/hr_Bucket_Fill_Rate"),
            "cost": 12
        }),
        new SchematicRepoRowBase(3, <SchematicRepoRowModel>{
            "position": 3,
            "name": new GameText("Hiring_the_Hounds_from_Beyond"),
            "frame": 1,
            "costResource": 0,
            "flatCost": 30,
            "flatCostApplies": true,
            "description": new GameText("Gives_+10_B.F.R._per_100_hounds_defeated_in_best_runs_of_each_class._尬__Beginner:!,_Warrior:#,_Archer:$,_Mage:%_@_Total_Bonus:_+{/hr_Bucket_Fill_Rate_(B.F.R.)"),
            "cost": 30
        }),
        new SchematicRepoRowBase(4, <SchematicRepoRowModel>{
            "position": 4,
            "name": new GameText("Cavern_'Porting"),
            "frame": 0,
            "costResource": 0,
            "flatCost": 60,
            "flatCostApplies": true,
            "description": new GameText("All_teleports_to_this_map_are_free!_Also,_did_you_know_you_can_double-click_a_map_instead_of_pressing_the_Teleport_button?"),
            "cost": 60
        }),
        new SchematicRepoRowBase(5, <SchematicRepoRowModel>{
            "position": 5,
            "name": new GameText("Bar_Expand-o-rama"),
            "frame": 1,
            "costResource": 0,
            "flatCost": 100,
            "flatCostApplies": true,
            "description": new GameText("Adds_the_'Expand_Full_Bars'_toggle_to_the_Well!_Let_me_explain..._when_a_bar_is_full_of_sediment,_you_lose_half_of_the_sediment,_but_permanently_increase_the_max_by_1.50x!"),
            "cost": 100
        }),
        new SchematicRepoRowBase(6, <SchematicRepoRowModel>{
            "position": 6,
            "name": new GameText("2nd_Bucket!"),
            "frame": 1,
            "costResource": 0,
            "flatCost": 130,
            "flatCostApplies": true,
            "description": new GameText("Adds_another_bucket_at_the_Well!_You'll_need_to_expand_your_Gravel_bar_to_hold_the_130_needed_to_create_this!"),
            "cost": 130
        }),
        new SchematicRepoRowBase(7, <SchematicRepoRowModel>{
            "position": 7,
            "name": new GameText("DNA_Rock_Tumbler"),
            "frame": 0,
            "costResource": 0,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Gives_you_a_+60%_chance_to_get_an_additional_Grey_Gene_when_trashing_a_Mob_for_every_Power_of_10_Gravel_you_have._@_Total_Bonus:_+{%_Chance_for_extra_Gene"),
            "cost": 461
        }),
        new SchematicRepoRowBase(8, <SchematicRepoRowModel>{
            "position": 8,
            "name": new GameText("Motherlode_~_Bucket_Synergy"),
            "frame": 1,
            "costResource": 0,
            "flatCost": 180,
            "flatCostApplies": true,
            "description": new GameText("Gives_all_your_buckets_1.10x_fill_rate_per_Motherlode_Layer_you've_destroyed!_@_Total_Bonus:_{x"),
            "cost": 180
        }),
        new SchematicRepoRowBase(9, <SchematicRepoRowModel>{
            "position": 9,
            "name": new GameText("Green_Amplifier"),
            "frame": 1,
            "costResource": 1,
            "flatCost": 250,
            "flatCostApplies": true,
            "description": new GameText("Adds_a_new_Amplifier_stone_to_interact_with_at_the_Dawg_Den!"),
            "cost": 250
        }),
        new SchematicRepoRowBase(10, <SchematicRepoRowModel>{
            "position": 10,
            "name": new GameText("Expander_Extravaganza"),
            "frame": 1,
            "costResource": 1,
            "flatCost": 350,
            "flatCostApplies": true,
            "description": new GameText("Gives_all_your_buckets_+20%_Fill_Rate_per_bar_expansion_across_all_sediment_types!_This_includes_Uber_expansions_later!_@_Total_Bonus:_+{%"),
            "cost": 350
        }),
        new SchematicRepoRowBase(11, <SchematicRepoRowModel>{
            "position": 11,
            "name": new GameText("Even_Better_Buckets"),
            "frame": 1,
            "costResource": 1,
            "flatCost": 25,
            "flatCostApplies": false,
            "description": new GameText("Increases_the_base_fill_rate_of_all_Well_Buckets_from_15/hr_to_20/hr._Try_changing_your_bucket_to_remove_the_rocks,_once_you_remove_that_layer_you_can_collect_gold_dust!"),
            "cost": 2028
        }),
        new SchematicRepoRowBase(12, <SchematicRepoRowModel>{
            "position": 12,
            "name": new GameText("The_Story_Changes_Over_Time..."),
            "frame": 1,
            "costResource": 1,
            "flatCost": 600,
            "flatCostApplies": true,
            "description": new GameText("Bravery_Swords_get_+1_minimum_DMG_and_+10_maximum_DMG_per_6_HR_of_AFK_time_at_the_Bravery_Monument!"),
            "cost": 600
        }),
        new SchematicRepoRowBase(13, <SchematicRepoRowModel>{
            "position": 13,
            "name": new GameText("3rd_Bucket!"),
            "frame": 1,
            "costResource": 1,
            "flatCost": 850,
            "flatCostApplies": true,
            "description": new GameText("Adds_another_bucket_at_the_Well!_Remember,_click_a_bucket_to_change_what_sediment_it_collects!_That's_how_you_get_this_gold_resource!"),
            "cost": 850
        }),
        new SchematicRepoRowBase(14, <SchematicRepoRowModel>{
            "position": 14,
            "name": new GameText("True_Golden_Edge"),
            "frame": 0,
            "costResource": 1,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Gives_all_your_players_+20%_Damage_for_every_Power_of_10_Golddust_you_have._@_Total_Bonus:_+{%_Damage"),
            "cost": 5445
        }),
        new SchematicRepoRowBase(15, <SchematicRepoRowModel>{
            "position": 15,
            "name": new GameText("Double_Dinger_Ringer"),
            "frame": 1,
            "costResource": 3,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Ringing_the_Bell_now_has_a_+30%_chance_of_giving_+2_LV_to_a_bonus,_instead_of_just_+1_LV"),
            "cost": 6969
        }),
        new SchematicRepoRowBase(16, <SchematicRepoRowModel>{
            "position": 16,
            "name": new GameText("Pink_Amplifier"),
            "frame": 1,
            "costResource": 2,
            "flatCost": 3250,
            "flatCostApplies": true,
            "description": new GameText("Adds_a_new_Amplifier_stone_to_interact_with_at_the_Dawg_Den!"),
            "cost": 3250
        }),
        new SchematicRepoRowBase(17, <SchematicRepoRowModel>{
            "position": 17,
            "name": new GameText("Heavy_Redstone_Seasoning"),
            "frame": 0,
            "costResource": 2,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Gives_you_a_multiplicative_1.30x_Cooking_Speed_bonus_for_every_Power_of_10_Redstone_you_have._@_Total_Bonus:_{x_Cooking_Speed"),
            "cost": 14615
        }),
        new SchematicRepoRowBase(18, <SchematicRepoRowModel>{
            "position": 18,
            "name": new GameText("Motherlode_Trickledown"),
            "frame": 0,
            "costResource": 3,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("+15%_All_Skill_Efficiency,_and_+10%_All_Skill_EXP_gain_per_Motherlode_Layer_you've_destroyed!"),
            "cost": 18707
        }),
        new SchematicRepoRowBase(19, <SchematicRepoRowModel>{
            "position": 19,
            "name": new GameText("Loaded_Harp"),
            "frame": 2,
            "costResource": 10,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Adds_+1_more_string_to_the_Harp,_ready_to_be_strummed_until_the_end_of_(the)_time_(signature)!"),
            "cost": 183
        }),
        new SchematicRepoRowBase(20, <SchematicRepoRowModel>{
            "position": 20,
            "name": new GameText("Eee_String"),
            "frame": 2,
            "costResource": 10,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Permanently_unlocks_a_new_String_Type_for_the_Harp!_You_can_level_it_up_by_plucking_it,_getting_+1_EXP_per_100%_Harp_Power!"),
            "cost": 260
        }),
        new SchematicRepoRowBase(21, <SchematicRepoRowModel>{
            "position": 21,
            "name": new GameText("UBER_Bar_Expand-o-rama-hala"),
            "frame": 1,
            "costResource": 0,
            "flatCost": 28000,
            "flatCostApplies": true,
            "description": new GameText("Allow_for_UBER_Full_Bar_Expansion,_which_means_you_can_expand_Well_Bars_beyond_the_previous_limit_of_14_times."),
            "cost": 28000
        }),
        new SchematicRepoRowBase(22, <SchematicRepoRowModel>{
            "position": 22,
            "name": new GameText("4th_Bucket!"),
            "frame": 1,
            "costResource": 2,
            "flatCost": 3000,
            "flatCostApplies": false,
            "description": new GameText("Adds_yet_another_bucket_at_the_Well!"),
            "cost": 82275
        }),
        new SchematicRepoRowBase(23, <SchematicRepoRowModel>{
            "position": 23,
            "name": new GameText("Yellow_Amplifier"),
            "frame": 1,
            "costResource": 0,
            "flatCost": 10000,
            "flatCostApplies": false,
            "description": new GameText("Adds_a_new_Amplifier_stone_to_interact_with_at_the_Dawg_Den!"),
            "cost": 105312
        }),
        new SchematicRepoRowBase(24, <SchematicRepoRowModel>{
            "position": 24,
            "name": new GameText("Tune_of_Artifaction"),
            "frame": 0,
            "costResource": 11,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Gives_you_+10%_Artifact_Find_Chance_for_every_Power_of_10_Natural_Notes_you_have._@_Total_Bonus:_+{%_Artifact_Find_Chance"),
            "cost": 1351
        }),
        new SchematicRepoRowBase(25, <SchematicRepoRowModel>{
            "position": 25,
            "name": new GameText("Improvement_Stackin'"),
            "frame": 1,
            "costResource": 12,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("For_every_25_LVs_across_all_Improvement_Methods_upgrades_at_the_Bell,_all_your_Improvement_Method_bonuses_are_1.10x_higher!_@_Total_bonus:_}x"),
            "cost": 2455
        }),
        new SchematicRepoRowBase(26, <SchematicRepoRowModel>{
            "position": 26,
            "name": new GameText("RNG_Oxidizing_Layer"),
            "frame": 1,
            "costResource": 4,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("When_you_Clean_the_Bell_and_FAIL_to_get_a_new_Improvement_Method,_the_success_chance_for_next_time_goes_up_by_1.25x._This_happens_every_fail,_and_resets_when_you_finally_succeed!"),
            "cost": 282696
        }),
        new SchematicRepoRowBase(27, <SchematicRepoRowModel>{
            "position": 27,
            "name": new GameText("Stringy_Effect"),
            "frame": 2,
            "costResource": 3,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Strings_give_+15%_more._@_More_what,_you_ask?_More_everything!_They_give_more_String_EXP,_more_notes,_higher_chance_for_opal..._so_yea,_MORE!"),
            "cost": 463168
        }),
        new SchematicRepoRowBase(28, <SchematicRepoRowModel>{
            "position": 28,
            "name": new GameText("Packed_Harp"),
            "frame": 2,
            "costResource": 11,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Adds_+1_more_string_to_the_Harp,_you'll_find_it_right_next_to_all_your_other_strings!"),
            "cost": 8990
        }),
        new SchematicRepoRowBase(29, <SchematicRepoRowModel>{
            "position": 29,
            "name": new GameText("Domino_Effect"),
            "frame": 2,
            "costResource": 4,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Strings_give_+20%_more_per_string_plucked_during_a_strum..._let_me_explain._Imagine_you_have_5_strings,_this_would_mean_the_final_string_you_pluck_would_be_worth_DOUBLE!"),
            "cost": 758855
        }),
        new SchematicRepoRowBase(30, <SchematicRepoRowModel>{
            "position": 30,
            "name": new GameText("Fractalfly_~_Harp_Synergy"),
            "frame": 2,
            "costResource": 13,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Boosts_your_Harp_Note_production_by_1.10x_per_Undying_Hive_Layer_you've_destroyed!_@_Total_Bonus:_{x"),
            "cost": 23190
        }),
        new SchematicRepoRowBase(31, <SchematicRepoRowModel>{
            "position": 31,
            "name": new GameText("Five_Nights_at_Bucket"),
            "frame": 1,
            "costResource": 2,
            "flatCost": 12500,
            "flatCostApplies": false,
            "description": new GameText("Adds_one_more_bucket_at_the_Well!_Five_buckets!!!_WOW!_That's_worth_writing_home_about!"),
            "cost": 1591434
        }),
        new SchematicRepoRowBase(32, <SchematicRepoRowModel>{
            "position": 32,
            "name": new GameText("Eff_String"),
            "frame": 2,
            "costResource": 12,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Permanently_unlocks_a_new_String_Type_for_the_Harp!_You_can_level_it_up_by_plucking_it,_getting_+1_EXP_per_100%_Harp_Power!"),
            "cost": 46733
        }),
        new SchematicRepoRowBase(33, <SchematicRepoRowModel>{
            "position": 33,
            "name": new GameText("Cyan_Amplifier"),
            "frame": 1,
            "costResource": 3,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Adds_a_new_Amplifier_stone_to_interact_with_at_the_Dawg_Den!"),
            "cost": 3337480
        }),
        new SchematicRepoRowBase(34, <SchematicRepoRowModel>{
            "position": 34,
            "name": new GameText("Triple_Tap_Tinkle"),
            "frame": 1,
            "costResource": 6,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Ringing_the_Bell_now_has_another_+30%_chance_of_giving_+2_LV_to_a_bonus_instead_of_just_+1_LV._Also,_there's_a_new_+20%_chance_of_giving_+3_LV_instead_of_+2_or_+1!"),
            "cost": 4271974
        }),
        new SchematicRepoRowBase(35, <SchematicRepoRowModel>{
            "position": 35,
            "name": new GameText("First_Try,_I_swear!"),
            "frame": 1,
            "costResource": 0,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("If_you_throw_the_LAST_bravery_sword_first,_and_it_kills_the_monster,_you_get_a_+10%_Sword_Max_DMG_bonus_for_the_rest_of_the_story._If_it_doesn't_kill,_this_bonus_resets_back_to_0%"),
            "cost": 5468127
        }),
        new SchematicRepoRowBase(36, <SchematicRepoRowModel>{
            "position": 36,
            "name": new GameText("Amplifier_Stackin'"),
            "frame": 1,
            "costResource": 2,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("You_now_get_an_additional_+0.50x_Multiplier_at_the_Dawg_Den_for_every_10_total_charge_across_all_amplifiers!"),
            "cost": 8958979
        }),
        new SchematicRepoRowBase(37, <SchematicRepoRowModel>{
            "position": 37,
            "name": new GameText("Geez_String"),
            "frame": 2,
            "costResource": 14,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Permanently_unlocks_a_new_String_Type_for_the_Harp!_You_can_level_it_up_just_like_any_other_string,_getting_+1_EXP_per_100%_Harp_Power!"),
            "cost": 441421
        }),
        new SchematicRepoRowBase(38, <SchematicRepoRowModel>{
            "position": 38,
            "name": new GameText("Final_Ballad_of_the_Snail"),
            "frame": 0,
            "costResource": 13,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Gives_you_a_1.04x_higher_success_chance_when_leveling_up_Snail_for_every_Power_of_10_Trebel_Notes_you_have._@_Total_Bonus:_{x_Snail_success_chance"),
            "cost": 802094
        }),
        new SchematicRepoRowBase(39, <SchematicRepoRowModel>{
            "position": 39,
            "name": new GameText("Fractalfly_Trickledown"),
            "frame": 0,
            "costResource": 15,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("+15%_All_Skill_Efficiency,_and_+10%_All_Skill_EXP_gain_per_Undying_Hive_Layer_you've_destroyed!"),
            "cost": 1138644
        }),
        new SchematicRepoRowBase(40, <SchematicRepoRowModel>{
            "position": 40,
            "name": new GameText("Hefty_Harp"),
            "frame": 2,
            "costResource": 13,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Adds_+1_more_string_to_the_Harp,_it_even_makes_sound_when_strummed!_The_other_ones_do_too,_but_like,_this_one_does_too!_Just_incase_you_were_worried_it_wouldn't."),
            "cost": 1616406
        }),
        new SchematicRepoRowBase(41, <SchematicRepoRowModel>{
            "position": 41,
            "name": new GameText("Reroll_Keeper"),
            "frame": 1,
            "costResource": 5,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Each_unused_reroll_you_have_in_a_Bravery_Story_gives_+10%_Sword_Max_DMG._So_don't_be_all_loosey_goosey_with_those_rerolls!"),
            "cost": 50434568
        }),
        new SchematicRepoRowBase(42, <SchematicRepoRowModel>{
            "position": 42,
            "name": new GameText("6th_Bucket!"),
            "frame": 1,
            "costResource": 3,
            "flatCost": 75000,
            "flatCostApplies": false,
            "description": new GameText("Adds_another_bucket_at_the_Well!_I_guess_5_wasn't_enough_for_a_go_getter_like_yourself!"),
            "cost": 64556247
        }),
        new SchematicRepoRowBase(43, <SchematicRepoRowModel>{
            "position": 43,
            "name": new GameText("Purple_Amplifier"),
            "frame": 1,
            "costResource": 13,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Adds_a_new_Amplifier_stone_to_interact_with_at_the_Dawg_Den!"),
            "cost": 7576313
        }),
        new SchematicRepoRowBase(44, <SchematicRepoRowModel>{
            "position": 44,
            "name": new GameText("Gloomie_Lootie"),
            "frame": 0,
            "costResource": 6,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("+5%_Drop_Rate_for_each_Colony_of_Gloomie_Mushrooms_defeated!_Drop_rate_here_as_in_like,_the_one_for_stuff_outside_of_the_Caverns._@_Total_Bonus:_+{%"),
            "cost": 135384262
        }),
        new SchematicRepoRowBase(45, <SchematicRepoRowModel>{
            "position": 45,
            "name": new GameText("Variety_Effect"),
            "frame": 2,
            "costResource": 6,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Strings_give_+30%_more_for_each_unique_string_type_on_your_harp..._I_see_you_currently_have_$_different_strings_on_your_harp,_so_your_strings_are_all_worth_#%_more!"),
            "cost": 173291856
        }),
        new SchematicRepoRowBase(46, <SchematicRepoRowModel>{
            "position": 46,
            "name": new GameText("Gloomie_Expie"),
            "frame": 0,
            "costResource": 15,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("+25%_Class_EXP_gain_for_each_Colony_of_Gloomie_Mushrooms_defeated!_@_Total_Bonus:_+{%"),
            "cost": 22555389
        }),
        new SchematicRepoRowBase(47, <SchematicRepoRowModel>{
            "position": 47,
            "name": new GameText("Gloomie_Opie"),
            "frame": 0,
            "costResource": 16,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("+10%_Villager_EXP_gain_for_each_Colony_of_Gloomie_Mushrooms_successfully_romanced..._or_defeated,_whichever_is_higher._@_Total_Bonus:_+{%"),
            "cost": 28870898
        }),
        new SchematicRepoRowBase(48, <SchematicRepoRowModel>{
            "position": 48,
            "name": new GameText("Noise_Reduction_Therapy"),
            "frame": 0,
            "costResource": 15,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Gives_you_a_multiplicative_1.20x_Stealth_bonus_for_all_ninjas_for_every_Power_of_10_Quaver_Notes_you_have._@_Total_Bonus:_{x_Stealth"),
            "cost": 36954749
        }),
        new SchematicRepoRowBase(49, <SchematicRepoRowModel>{
            "position": 49,
            "name": new GameText("Gloomie_Mulch"),
            "frame": 0,
            "costResource": 14,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Gloomie_mushrooms_respawn_+10%_faster!_In_fact,_ALL_monsters_across_all_the_worlds_of_IdleOn_respawn_+10%_faster!"),
            "cost": 60546661
        }),
        new SchematicRepoRowBase(50, <SchematicRepoRowModel>{
            "position": 50,
            "name": new GameText("Compound_Interest"),
            "frame": 2,
            "costResource": 12,
            "flatCost": 600,
            "flatCostApplies": false,
            "description": new GameText("You_start_with_+1_more_Court_Coins_every_Power_of_2_HRs_of_AFK_time_at_the_Justice_Monument!_So_2Hrs_you_get_+1_coin,_4Hrs_you_get_+2_coins,_8Hrs_you_get_+3_coins,_and_so_on!"),
            "cost": 77499726
        }),
        new SchematicRepoRowBase(51, <SchematicRepoRowModel>{
            "position": 51,
            "name": new GameText("Multitudinal_Harp"),
            "frame": 2,
            "costResource": 15,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Adds_+9999_more_strings_to_the_Harp!_Haha_nah_just_+1_string,_figured_I'd_keep_you_on_your_toes!_If_I_tricked_you,_you_must_go_pluck_the_F_string."),
            "cost": 99199650
        }),
        new SchematicRepoRowBase(52, <SchematicRepoRowModel>{
            "position": 52,
            "name": new GameText("7rth_Barckot?!"),
            "frame": 1,
            "costResource": 4,
            "flatCost": 1,
            "flatCostApplies": false,
            "description": new GameText("Adds_another_bucket_at_the_Well!_You_DO_want_more_buckets,_right?"),
            "cost": 2045869130
        }),
        new SchematicRepoRowBase(53, <SchematicRepoRowModel>{
            "position": 53,
            "name": new GameText("White_Amplifier"),
            "frame": 1,
            "costResource": 6,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Adds_a_new_Amplifier_stone_to_interact_with_at_the_Dawg_Den!"),
            "cost": 2618712486
        }),
        new SchematicRepoRowBase(54, <SchematicRepoRowModel>{
            "position": 54,
            "name": new GameText("Aye_String"),
            "frame": 2,
            "costResource": 16,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Permanently_unlocks_a_new_String_Type_for_the_Harp!_You_can_level_it_up_just_like_any_other_string!"),
            "cost": 340847401
        }),
        new SchematicRepoRowBase(55, <SchematicRepoRowModel>{
            "position": 55,
            "name": new GameText("Last_Bucket!"),
            "frame": 1,
            "costResource": 5,
            "flatCost": 1,
            "flatCostApplies": false,
            "description": new GameText("Adds_another_bucket_at_the_Well!_And_it's_the_last_one_too,_I_hope_your_bucket_lust_is_satiated!"),
            "cost": 5491838128
        }),
        new SchematicRepoRowBase(56, <SchematicRepoRowModel>{
            "position": 56,
            "name": new GameText("Big_Jar_Mach_II"),
            "frame": 3,
            "costResource": 20,
            "flatCost": 10,
            "flatCostApplies": true,
            "description": new GameText("Upgrades_the_main_jar,_doubling_the_base_value_of_every_rupie_you_find._So_if_you_see_2_red_rupies,_you_actually_got_4!"),
            "cost": 10
        }),
        new SchematicRepoRowBase(57, <SchematicRepoRowModel>{
            "position": 57,
            "name": new GameText("Supergiant_Jars"),
            "frame": 3,
            "costResource": 20,
            "flatCost": 25,
            "flatCostApplies": true,
            "description": new GameText("Jars_now_COMBINE_to_save_space!_10_Jars_becomes_1_large_jar,_which_gives_10x_rewards._10_large_jars_become_1_giant_jar,_which_gives_100x_rewards._This_continues_forever!"),
            "cost": 25
        }),
        new SchematicRepoRowBase(58, <SchematicRepoRowModel>{
            "position": 58,
            "name": new GameText("Evertree_~_Rupie_Synergy"),
            "frame": 3,
            "costResource": 20,
            "flatCost": 100,
            "flatCostApplies": true,
            "description": new GameText("Boosts_overall_Rupie_value_by_1.10x_per_Evertree_Trunk_you've_whittled!_@_Total_Bonus:_{x"),
            "cost": 100
        }),
        new SchematicRepoRowBase(59, <SchematicRepoRowModel>{
            "position": 59,
            "name": new GameText("Break_All_Button"),
            "frame": 3,
            "costResource": 21,
            "flatCost": 200,
            "flatCostApplies": true,
            "description": new GameText("Adds_a_new_button_to_the_top_left_of_the_Jar,_allowing_you_to_break_all_jars_at_once!"),
            "cost": 200
        }),
        new SchematicRepoRowBase(60, <SchematicRepoRowModel>{
            "position": 60,
            "name": new GameText("Evertree_Trickledown"),
            "frame": 3,
            "costResource": 20,
            "flatCost": 400,
            "flatCostApplies": true,
            "description": new GameText("+15%_All_Skill_Efficiency,_and_+10%_All_Skill_EXP_gain_per_Evertree_Trunk_you've_whittled!"),
            "cost": 400
        }),
        new SchematicRepoRowBase(61, <SchematicRepoRowModel>{
            "position": 61,
            "name": new GameText("Big_Jar_Mach_III"),
            "frame": 3,
            "costResource": 21,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Upgrades_the_main_jar,_allowing_you_to_produce_2_jar_types_at_once!"),
            "cost": 1251
        }),
        new SchematicRepoRowBase(62, <SchematicRepoRowModel>{
            "position": 62,
            "name": new GameText("Peer_Reviewed_Books"),
            "frame": 3,
            "costResource": 21,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Bolaia_now_get_+7%_Study_Rate_per_LV,_instead_of_the_previous_+5%_per_LV!"),
            "cost": 1882
        }),
        new SchematicRepoRowBase(63, <SchematicRepoRowModel>{
            "position": 63,
            "name": new GameText("Jar_Production_Line"),
            "frame": 3,
            "costResource": 22,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("The_requirement_to_make_a_jar_is_5%_lower_per_POW_10_jars_made_of_the_previous_type._For_example,_making_100_Simple_Jars_would_mean_Tall_jars_are_10%_quicker_to_make!"),
            "cost": 3793
        }),
        new SchematicRepoRowBase(64, <SchematicRepoRowModel>{
            "position": 64,
            "name": new GameText("Rock_Smart"),
            "frame": 3,
            "costResource": 23,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("After_much_thought,_this_schematic_has_decided_to_give_+20%_Monument_AFK_gain,_and_+2_Starting_Attempts_for_the_Wisdom_Story_per_POW_10_Wisdom_Monument_Hours."),
            "cost": 5705
        }),
        new SchematicRepoRowBase(65, <SchematicRepoRowModel>{
            "position": 65,
            "name": new GameText("Sumptuous_Harp"),
            "frame": 2,
            "costResource": 17,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Adds_+1_more_string_to_the_Harp..._all_these_strings_really_remind_me_of_string_cheese,_I_used_to_love_it!"),
            "cost": 13826413179
        }),
        new SchematicRepoRowBase(66, <SchematicRepoRowModel>{
            "position": 66,
            "name": new GameText("Horsey_Gambit"),
            "frame": 3,
            "costResource": 22,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Unlocks_the_Horsey_challenge_in_the_Gambit_cavern."),
            "cost": 17297
        }),
        new SchematicRepoRowBase(67, <SchematicRepoRowModel>{
            "position": 67,
            "name": new GameText("Big_Jar_Mach_IV"),
            "frame": 3,
            "costResource": 22,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Upgrades_the_main_jar,_increasing_the_chance_for_multiple_rupies_in_a_jar_by_+50%"),
            "cost": 26017
        }),
        new SchematicRepoRowBase(68, <SchematicRepoRowModel>{
            "position": 68,
            "name": new GameText("Bishop_Gambit"),
            "frame": 3,
            "costResource": 24,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Unlocks_the_Bishop_challenge_in_the_Gambit_cavern."),
            "cost": 52438
        }),
        new SchematicRepoRowBase(69, <SchematicRepoRowModel>{
            "position": 69,
            "name": new GameText("Collect_'Em_All"),
            "frame": 3,
            "costResource": 23,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Gives_a_1.02x_chance_to_find_a_new_collectible_for_every_digit_of_all_the_rupies_you_own._@_Total_Bonus:_{x_Collectible_Chance"),
            "cost": 78874
        }),
        new SchematicRepoRowBase(70, <SchematicRepoRowModel>{
            "position": 70,
            "name": new GameText("Max_Monument_Rewards"),
            "frame": 1,
            "costResource": 24,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Monument_Reward_Multi_now_increases_at_the_normal_rate_of_+100%_daily_for_4_full_days!_Before_this_upgrade,_it_was_only_2_days..."),
            "cost": 118638
        }),
        new SchematicRepoRowBase(71, <SchematicRepoRowModel>{
            "position": 71,
            "name": new GameText("Cutting_Edge_Research"),
            "frame": 3,
            "costResource": 24,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Bolaia_now_get_a_massive_+10%_Study_Rate_per_LV,_instead_of_the_previous_+7%_per_LV!"),
            "cost": 239122
        }),
        new SchematicRepoRowBase(72, <SchematicRepoRowModel>{
            "position": 72,
            "name": new GameText("Queen_Gambit"),
            "frame": 3,
            "costResource": 20,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Unlocks_the_Queen_challenge_in_the_Gambit_cavern."),
            "cost": 359675
        }),
        new SchematicRepoRowBase(73, <SchematicRepoRowModel>{
            "position": 73,
            "name": new GameText("Big_Jar_Mach_V"),
            "frame": 3,
            "costResource": 24,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Upgrades_the_main_jar,_doubling_the_base_value_of_every_rupie_you_find_AGAIN!_If_2_red_rupies_gave_you_4_before,_now_it's_8!!!"),
            "cost": 724945
        }),
        new SchematicRepoRowBase(74, <SchematicRepoRowModel>{
            "position": 74,
            "name": new GameText("The_Sicilian"),
            "frame": 3,
            "costResource": 25,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("+10%_Total_Gambit_Score"),
            "cost": 1090423
        }),
        new SchematicRepoRowBase(75, <SchematicRepoRowModel>{
            "position": 75,
            "name": new GameText("Light_Speed"),
            "frame": 3,
            "costResource": 25,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Every_POW_10_white_rupies_you_own_increases_the_production_rate_of_jars_by_+10%_@_Total_Bonus:_+{%_Jar_Producton_Rate"),
            "cost": 1640156
        }),
        new SchematicRepoRowBase(76, <SchematicRepoRowModel>{
            "position": 76,
            "name": new GameText("All_This_Ringing_in_my_Ears"),
            "frame": 3,
            "costResource": 25,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("When_Ringing_the_Bell,_there_is_now_a_25%_chance_to_get_2x_more_LVs_than_you_otherwise_would_have_gotten!"),
            "cost": 3305826
        }),
        new SchematicRepoRowBase(77, <SchematicRepoRowModel>{
            "position": 77,
            "name": new GameText("Big_Jar_Mach_VI"),
            "frame": 3,
            "costResource": 25,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Upgrades_the_main_jar,_allowing_you_to_produce_3_jar_types_at_once!"),
            "cost": 4972445
        }),
        new SchematicRepoRowBase(78, <SchematicRepoRowModel>{
            "position": 78,
            "name": new GameText("Castle_Gambit"),
            "frame": 3,
            "costResource": 21,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Unlocks_the_Castle_challenge_in_the_Gambit_cavern."),
            "cost": 7479285
        }),
        new SchematicRepoRowBase(79, <SchematicRepoRowModel>{
            "position": 79,
            "name": new GameText("Dark_Amplifier"),
            "frame": 1,
            "costResource": 18,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Adds_a_new_Amplifier_stone_to_interact_with_at_the_Dawg_Den!"),
            "cost": 1505563072816
        }),
        new SchematicRepoRowBase(80, <SchematicRepoRowModel>{
            "position": 80,
            "name": new GameText("Dark_Luck"),
            "frame": 3,
            "costResource": 27,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Every_POW_10_dark_rupies_you_own_increases_the_chance_of_enchanting_collectibles_from_the_Enchanted_Jar_by_1.10x_@_Total_Bonus:_{x_Enchantment"),
            "cost": 22674881
        }),
        new SchematicRepoRowBase(81, <SchematicRepoRowModel>{
            "position": 81,
            "name": new GameText("Sanctum_of_LOOT"),
            "frame": 3,
            "costResource": 27,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("+20%_Drop_Rate_for_each_Sanctum_of_Ancient_Golems_you've_cleared!_@_Total_Bonus:_+{%"),
            "cost": 45702493
        }),
        new SchematicRepoRowBase(82, <SchematicRepoRowModel>{
            "position": 82,
            "name": new GameText("Big_Jar_Mach_VII"),
            "frame": 3,
            "costResource": 27,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Upgrades_the_main_jar,_reducing_the_production_amount_required_to_make_jars_by_30%_so_you_can_make_them_faster!"),
            "cost": 68743234
        }),
        new SchematicRepoRowBase(83, <SchematicRepoRowModel>{
            "position": 83,
            "name": new GameText("9th_Bucket!"),
            "frame": 1,
            "costResource": 6,
            "flatCost": 1,
            "flatCostApplies": false,
            "description": new GameText("Adds_another_bucket_at_the_Well!_Yea_apparently_there_were_a_few_more_of_these_left!"),
            "cost": 65117328446092
        }),
        new SchematicRepoRowBase(84, <SchematicRepoRowModel>{
            "position": 84,
            "name": new GameText("Advanced_Collection"),
            "frame": 3,
            "costResource": 28,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("You_can_now_find_new_collectible_types_from_jars,_found_in_the_new_2nd_page_of_your_collection!_Go_collect_'em_all!"),
            "cost": 165403371
        }),
        new SchematicRepoRowBase(85, <SchematicRepoRowModel>{
            "position": 85,
            "name": new GameText("Roaring_Flame"),
            "frame": 3,
            "costResource": 26,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("+25%_chance_to_get_DOUBLE_the_Torches_from_Ancient_Golems_when_picking_them_up!"),
            "cost": 221640517
        }),
        new SchematicRepoRowBase(86, <SchematicRepoRowModel>{
            "position": 86,
            "name": new GameText("Sanctum_of_EXP"),
            "frame": 3,
            "costResource": 28,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("+40%_Class_EXP_for_each_Sanctum_of_Ancient_Golems_you've_cleared!_@_Total_Bonus:_+{%"),
            "cost": 296998293
        }),
        new SchematicRepoRowBase(87, <SchematicRepoRowModel>{
            "position": 87,
            "name": new GameText("Noob_Gambit"),
            "frame": 3,
            "costResource": 27,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Unlocks_the_Noob_challenge_in_the_Gambit_cavern."),
            "cost": 533290134
        }),
        new SchematicRepoRowBase(88, <SchematicRepoRowModel>{
            "position": 88,
            "name": new GameText("Bucket_Finale!"),
            "frame": 1,
            "costResource": 7,
            "flatCost": 1,
            "flatCostApplies": false,
            "description": new GameText("Adds_another_bucket_at_the_Well!_And_yea_this_one_is_actually_the_last_one,_I_don't_think_an_11th_would_fit_on_screen!"),
            "cost": 366577970156480
        }),
        new SchematicRepoRowBase(89, <SchematicRepoRowModel>{
            "position": 89,
            "name": new GameText("Big_Jar_Mach_VIII"),
            "frame": 3,
            "costResource": 29,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Upgrades_the_main_jar,_doubling_the_base_value_of_every_rupie_you_find!_This_does_not_stack_with_the_other_ones..._just_kidding_it_totally_does!_ANOTHER_2x_RUPIES!!!"),
            "cost": 957575765
        }),
        new SchematicRepoRowBase(90, <SchematicRepoRowModel>{
            "position": 90,
            "name": new GameText("Billion_Dollar_Grant"),
            "frame": 3,
            "costResource": 29,
            "flatCost": 1000000000,
            "flatCostApplies": true,
            "description": new GameText("Bolaia_now_get_a_sumptuous_+15%_Study_Rate_per_LV,_instead_of_the_previous_+10%_per_LV!"),
            "cost": 1000000000
        }),
        new SchematicRepoRowBase(91, <SchematicRepoRowModel>{
            "position": 91,
            "name": new GameText("Sanctum_of_DMG"),
            "frame": 3,
            "costResource": 29,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("+100%_Total_Damage_for_each_Sanctum_of_Ancient_Golems_you've_cleared!_@_Total_Bonus:_+{%"),
            "cost": 2304026879
        }),
        new SchematicRepoRowBase(92, <SchematicRepoRowModel>{
            "position": 92,
            "name": new GameText("Triple_Decker_Extender"),
            "frame": 4,
            "costResource": 30,
            "flatCost": 150,
            "flatCostApplies": true,
            "description": new GameText("All_coinstacks_at_The_Fountain_can_stack_+3_coins_higher_than_before!"),
            "cost": 150
        }),
        new SchematicRepoRowBase(93, <SchematicRepoRowModel>{
            "position": 93,
            "name": new GameText("Trench_~_Coin_Synergy"),
            "frame": 4,
            "costResource": 31,
            "flatCost": 500,
            "flatCostApplies": true,
            "description": new GameText("Boosts_the_value_of_all_coin_types,_also_called_Currencies,_by_1.10x_per_Trench_Depth_you've_cast!_@_Total_Bonus:_{x"),
            "cost": 500
        }),
        new SchematicRepoRowBase(94, <SchematicRepoRowModel>{
            "position": 94,
            "name": new GameText("Trench_Trickledown"),
            "frame": 4,
            "costResource": 31,
            "flatCost": 2500,
            "flatCostApplies": true,
            "description": new GameText("+15%_All_Skill_Efficiency,_and_+10%_All_Skill_EXP_gain_per_Bottomless_Trench_Depth_you've_cast_down_to!"),
            "cost": 2500
        }),
        new SchematicRepoRowBase(95, <SchematicRepoRowModel>{
            "position": 95,
            "name": new GameText("Size_DOES_Matter"),
            "frame": 4,
            "costResource": 32,
            "flatCost": 7500,
            "flatCostApplies": true,
            "description": new GameText("When_collecting_a_coinstack_at_The_Fountain,_you_get_+10%_MULTI_per_stack_height._Example:If_a_stack_was_5_coins_high,_they'd_all_be_worth_1.50x_more!!!"),
            "cost": 7500
        }),
        new SchematicRepoRowBase(96, <SchematicRepoRowModel>{
            "position": 96,
            "name": new GameText("Monument_Mogmaxing"),
            "frame": 1,
            "costResource": 34,
            "flatCost": 25000,
            "flatCostApplies": true,
            "description": new GameText("Monument_Reward_Multi_now_increases_at_the_normal_rate_of_+100%_daily_for_6_full_days!_Before_this_upgrade,_it_was_only_4_days..."),
            "cost": 25000
        }),
        new SchematicRepoRowBase(97, <SchematicRepoRowModel>{
            "position": 97,
            "name": new GameText("2nd_Billion_Dollar_Grant"),
            "frame": 3,
            "costResource": 33,
            "flatCost": 1000000000,
            "flatCostApplies": true,
            "description": new GameText("Bolaia_now_get_a_brilliant_+20%_Study_Rate_per_LV,_instead_of_the_previous_+15%_per_LV!"),
            "cost": 1000000000
        }),
        new SchematicRepoRowBase(98, <SchematicRepoRowModel>{
            "position": 98,
            "name": new GameText("Glunko_Conglomeration"),
            "frame": 4,
            "costResource": 34,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Crystal_Glunko_monsters_in_Cavern_18_now_respawn_25%_faster!"),
            "cost": 43006641120
        }),
        new SchematicRepoRowBase(99, <SchematicRepoRowModel>{
            "position": 99,
            "name": new GameText("More_Goo"),
            "frame": 4,
            "costResource": 35,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Whenever_you_pick_up_shapes_dropped_by_Crystal_Glunko_monsters,_there's_a_10%_chance_to_get_DOUBLE_the_amount!"),
            "cost": 57628899101
        }),
        new SchematicRepoRowBase(100, <SchematicRepoRowModel>{
            "position": 100,
            "name": new GameText("Justin_Opal"),
            "frame": 0,
            "costResource": 36,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Its_'just_an'_Opal._A_single_opal."),
            "cost": 103478451226
        }),
        new SchematicRepoRowBase(101, <SchematicRepoRowModel>{
            "position": 101,
            "name": new GameText("Even_More_Goo"),
            "frame": 4,
            "costResource": 36,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Boosts_your_Double_Shape_chance_from_10%_up_to_20%"),
            "cost": 138661124643
        }),
        new SchematicRepoRowBase(102, <SchematicRepoRowModel>{
            "position": 102,
            "name": new GameText("Anotha_One"),
            "frame": 1,
            "costResource": 37,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Gives_you_a_2nd_Golden_Bucket,_which_fills_faster_as_described_by_the_'Golden_Bucket_Boost'_upgrade_at_Cavern_16's_Fountain"),
            "cost": 185805907021
        }),
        new SchematicRepoRowBase(103, <SchematicRepoRowModel>{
            "position": 103,
            "name": new GameText("Increasingly_More_Goo"),
            "frame": 4,
            "costResource": 37,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Boosts_your_Double_Shape_chance_from_20%_up_to_30%"),
            "cost": 333633086647
        }),
        new SchematicRepoRowBase(104, <SchematicRepoRowModel>{
            "position": 104,
            "name": new GameText("Rift_Guy"),
            "frame": 4,
            "costResource": 0,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Hey_bet_you_weren't_expecting_to_see_me_here,_huh?_Well,_that's_just_how_it_goes_with_me,_it's_in_my_blood._It's_how_I_roll._Go_ahead,_create_me._Or_don't,_I'll_keep_being_me."),
            "cost": 8.37116099364274e+16
        }),
        new SchematicRepoRowBase(105, <SchematicRepoRowModel>{
            "position": 105,
            "name": new GameText("Bee_String"),
            "frame": 2,
            "costResource": 18,
            "flatCost": 10,
            "flatCostApplies": false,
            "description": new GameText("Permanently_unlocks_a_new_String_Type_for_the_Harp!_You_can_level_it_up_just_like_any_other_string!"),
            "cost": 8512319027340114
        })    
]
}
