import { GameText } from '../model/gameText';
import { HoleBuildingModel } from '../model/holeBuildingModel';

export class HoleBuildingBase { constructor(public index: number, public data: HoleBuildingModel) { } }



export const initHoleBuildingRepo = () => {
    return [    
        new HoleBuildingBase(0, <HoleBuildingModel>{
            "name": new GameText("Opal_Dividends"),
            "x1": 0,
            "x2": 0,
            "maxLevel": 6,
            "x3": 1,
            "description": new GameText("Each_opal_invested_in_a_villager_now_gives_them_125_EXP/hr,_instead_of_100_EXP/hr_@_Also_worry_not,_you_can_reset_your_opals_later_at_Cavern_7"),
            "displayOrder": 0
        }),
        new HoleBuildingBase(1, <HoleBuildingModel>{
            "name": new GameText("Better_Buckets"),
            "x1": 1,
            "x2": 0,
            "maxLevel": 8,
            "x3": 1,
            "description": new GameText("Increases_the_base_fill_rate_of_all_Well_Buckets_from_10/hr_to_15/hr._IMPORTANT:You_can_click_on_the_buckets_for_more_info!"),
            "displayOrder": 1
        }),
        new HoleBuildingBase(2, <HoleBuildingModel>{
            "name": new GameText("Cavern_'Porting"),
            "x1": 0,
            "x2": 0,
            "maxLevel": 60,
            "x3": 1,
            "description": new GameText("All_teleports_to_this_map_are_free!_Also,_did_you_know_you_can_double-click_a_map_instead_of_pressing_the_Teleport_button?"),
            "displayOrder": 58
        }),
        new HoleBuildingBase(3, <HoleBuildingModel>{
            "name": new GameText("2nd_Bucket!"),
            "x1": 1,
            "x2": 0,
            "maxLevel": 130,
            "x3": 1,
            "description": new GameText("Adds_another_bucket_at_the_Well!_You'll_need_to_expand_your_Gravel_bar_to_hold_the_130_needed_to_create_this!"),
            "displayOrder": 59
        }),
        new HoleBuildingBase(4, <HoleBuildingModel>{
            "name": new GameText("3rd_Bucket!"),
            "x1": 1,
            "x2": 1,
            "maxLevel": 850,
            "x3": 1,
            "description": new GameText("Adds_another_bucket_at_the_Well!_Remember,_click_a_bucket_to_change_what_sediment_it_collects!_That's_how_you_get_this_gold_resource!"),
            "displayOrder": 2
        }),
        new HoleBuildingBase(5, <HoleBuildingModel>{
            "name": new GameText("4th_Bucket!"),
            "x1": 1,
            "x2": 2,
            "maxLevel": 3000,
            "x3": undefined,
            "description": new GameText("Adds_yet_another_bucket_at_the_Well!"),
            "displayOrder": 12
        }),
        new HoleBuildingBase(6, <HoleBuildingModel>{
            "name": new GameText("Five_Nights_at_Bucket"),
            "x1": 1,
            "x2": 2,
            "maxLevel": 12500,
            "x3": undefined,
            "description": new GameText("Adds_one_more_bucket_at_the_Well!_Five_buckets!!!_WOW!_That's_worth_writing_home_about!"),
            "displayOrder": 3
        }),
        new HoleBuildingBase(7, <HoleBuildingModel>{
            "name": new GameText("6th_Bucket!"),
            "x1": 1,
            "x2": 3,
            "maxLevel": 75000,
            "x3": undefined,
            "description": new GameText("Adds_another_bucket_at_the_Well!_I_guess_5_wasn't_enough_for_a_go_getter_like_yourself!"),
            "displayOrder": 52
        }),
        new HoleBuildingBase(8, <HoleBuildingModel>{
            "name": new GameText("7rth_Barckot?!"),
            "x1": 1,
            "x2": 4,
            "maxLevel": 1,
            "x3": undefined,
            "description": new GameText("Adds_another_bucket_at_the_Well!_You_DO_want_more_buckets,_right?"),
            "displayOrder": 15
        }),
        new HoleBuildingBase(9, <HoleBuildingModel>{
            "name": new GameText("Last_Bucket!"),
            "x1": 1,
            "x2": 5,
            "maxLevel": 1,
            "x3": undefined,
            "description": new GameText("Adds_another_bucket_at_the_Well!_And_it's_the_last_one_too,_I_hope_your_bucket_lust_is_satiated!"),
            "displayOrder": 16
        }),
        new HoleBuildingBase(10, <HoleBuildingModel>{
            "name": new GameText("9th_Bucket!"),
            "x1": 1,
            "x2": 6,
            "maxLevel": 1,
            "x3": undefined,
            "description": new GameText("Adds_another_bucket_at_the_Well!_Yea_apparently_there_were_a_few_more_of_these_left!"),
            "displayOrder": 14
        }),
        new HoleBuildingBase(11, <HoleBuildingModel>{
            "name": new GameText("Bucket_Finale!"),
            "x1": 1,
            "x2": 7,
            "maxLevel": 1,
            "x3": undefined,
            "description": new GameText("Adds_another_bucket_at_the_Well!_And_yea_this_one_is_actually_the_last_one,_I_don't_think_an_11th_would_fit_on_screen!"),
            "displayOrder": 26
        }),
        new HoleBuildingBase(12, <HoleBuildingModel>{
            "name": new GameText("Bar_Expand-o-rama"),
            "x1": 1,
            "x2": 0,
            "maxLevel": 100,
            "x3": 1,
            "description": new GameText("Adds_the_'Expand_Full_Bars'_toggle_to_the_Well!_Let_me_explain..._when_a_bar_is_full_of_sediment,_you_lose_half_of_the_sediment,_but_permanently_increase_the_max_by_1.50x!"),
            "displayOrder": 24
        }),
        new HoleBuildingBase(13, <HoleBuildingModel>{
            "name": new GameText("UBER_Bar_Expand-o-rama-hala"),
            "x1": 1,
            "x2": 0,
            "maxLevel": 28000,
            "x3": 1,
            "description": new GameText("Allow_for_UBER_Full_Bar_Expansion,_which_means_you_can_expand_Well_Bars_beyond_the_previous_limit_of_14_times."),
            "displayOrder": 4
        }),
        new HoleBuildingBase(14, <HoleBuildingModel>{
            "name": new GameText("Expander_Extravaganza"),
            "x1": 1,
            "x2": 1,
            "maxLevel": 350,
            "x3": 1,
            "description": new GameText("Gives_all_your_buckets_+20%_Fill_Rate_per_bar_expansion_across_all_sediment_types!_This_includes_Uber_expansions_later!_@_Total_Bonus:_+{%"),
            "displayOrder": 57
        }),
        new HoleBuildingBase(15, <HoleBuildingModel>{
            "name": new GameText("Motherlode_~_Bucket_Synergy"),
            "x1": 1,
            "x2": 0,
            "maxLevel": 180,
            "x3": 1,
            "description": new GameText("Gives_all_your_buckets_1.10x_fill_rate_per_Motherlode_Layer_you've_destroyed!_@_Total_Bonus:_{x"),
            "displayOrder": 42
        }),
        new HoleBuildingBase(16, <HoleBuildingModel>{
            "name": new GameText("Green_Amplifier"),
            "x1": 1,
            "x2": 1,
            "maxLevel": 250,
            "x3": 1,
            "description": new GameText("Adds_a_new_Amplifier_stone_to_interact_with_at_the_Dawg_Den!"),
            "displayOrder": 17
        }),
        new HoleBuildingBase(17, <HoleBuildingModel>{
            "name": new GameText("Pink_Amplifier"),
            "x1": 1,
            "x2": 2,
            "maxLevel": 3250,
            "x3": 1,
            "description": new GameText("Adds_a_new_Amplifier_stone_to_interact_with_at_the_Dawg_Den!"),
            "displayOrder": 56
        }),
        new HoleBuildingBase(18, <HoleBuildingModel>{
            "name": new GameText("Yellow_Amplifier"),
            "x1": 1,
            "x2": 0,
            "maxLevel": 10000,
            "x3": undefined,
            "description": new GameText("Adds_a_new_Amplifier_stone_to_interact_with_at_the_Dawg_Den!"),
            "displayOrder": 49
        }),
        new HoleBuildingBase(19, <HoleBuildingModel>{
            "name": new GameText("Cyan_Amplifier"),
            "x1": 1,
            "x2": 3,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Adds_a_new_Amplifier_stone_to_interact_with_at_the_Dawg_Den!"),
            "displayOrder": 32
        }),
        new HoleBuildingBase(20, <HoleBuildingModel>{
            "name": new GameText("Purple_Amplifier"),
            "x1": 1,
            "x2": 13,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Adds_a_new_Amplifier_stone_to_interact_with_at_the_Dawg_Den!"),
            "displayOrder": 27
        }),
        new HoleBuildingBase(21, <HoleBuildingModel>{
            "name": new GameText("White_Amplifier"),
            "x1": 1,
            "x2": 6,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Adds_a_new_Amplifier_stone_to_interact_with_at_the_Dawg_Den!"),
            "displayOrder": 13
        }),
        new HoleBuildingBase(22, <HoleBuildingModel>{
            "name": new GameText("Dark_Amplifier"),
            "x1": 1,
            "x2": 18,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Adds_a_new_Amplifier_stone_to_interact_with_at_the_Dawg_Den!"),
            "displayOrder": 5
        }),
        new HoleBuildingBase(23, <HoleBuildingModel>{
            "name": new GameText("Amplifier_Stackin'"),
            "x1": 1,
            "x2": 2,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("You_now_get_an_additional_+0.50x_Multiplier_at_the_Dawg_Den_for_every_10_total_charge_across_all_amplifiers!"),
            "displayOrder": 18
        }),
        new HoleBuildingBase(24, <HoleBuildingModel>{
            "name": new GameText("The_Story_Changes_Over_Time..."),
            "x1": 1,
            "x2": 1,
            "maxLevel": 600,
            "x3": 1,
            "description": new GameText("Bravery_Swords_get_+1_minimum_DMG_and_+10_maximum_DMG_per_6_HR_of_AFK_time_at_the_Bravery_Monument!"),
            "displayOrder": 55
        }),
        new HoleBuildingBase(25, <HoleBuildingModel>{
            "name": new GameText("First_Try,_I_swear!"),
            "x1": 1,
            "x2": 0,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("If_you_throw_the_LAST_bravery_sword_first,_and_it_kills_the_monster,_you_get_a_+10%_Sword_Max_DMG_bonus_for_the_rest_of_the_story._If_it_doesn't_kill,_this_bonus_resets_back_to_0%"),
            "displayOrder": 45
        }),
        new HoleBuildingBase(26, <HoleBuildingModel>{
            "name": new GameText("Even_Better_Buckets"),
            "x1": 1,
            "x2": 1,
            "maxLevel": 25,
            "x3": undefined,
            "description": new GameText("Increases_the_base_fill_rate_of_all_Well_Buckets_from_15/hr_to_20/hr._Try_changing_your_bucket_to_remove_the_rocks,_once_you_remove_that_layer_you_can_collect_gold_dust!"),
            "displayOrder": 43
        }),
        new HoleBuildingBase(27, <HoleBuildingModel>{
            "name": new GameText("Eee_String"),
            "x1": 2,
            "x2": 10,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Permanently_unlocks_a_new_String_Type_for_the_Harp!_You_can_level_it_up_by_plucking_it,_getting_+1_EXP_per_100%_Harp_Power!"),
            "displayOrder": 39
        }),
        new HoleBuildingBase(28, <HoleBuildingModel>{
            "name": new GameText("Eff_String"),
            "x1": 2,
            "x2": 12,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Permanently_unlocks_a_new_String_Type_for_the_Harp!_You_can_level_it_up_by_plucking_it,_getting_+1_EXP_per_100%_Harp_Power!"),
            "displayOrder": 33
        }),
        new HoleBuildingBase(29, <HoleBuildingModel>{
            "name": new GameText("Geez_String"),
            "x1": 2,
            "x2": 14,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Permanently_unlocks_a_new_String_Type_for_the_Harp!_You_can_level_it_up_just_like_any_other_string,_getting_+1_EXP_per_100%_Harp_Power!"),
            "displayOrder": 37
        }),
        new HoleBuildingBase(30, <HoleBuildingModel>{
            "name": new GameText("Aye_String"),
            "x1": 2,
            "x2": 16,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Permanently_unlocks_a_new_String_Type_for_the_Harp!_You_can_level_it_up_just_like_any_other_string!"),
            "displayOrder": 41
        }),
        new HoleBuildingBase(31, <HoleBuildingModel>{
            "name": new GameText("Bee_String"),
            "x1": 2,
            "x2": 18,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Permanently_unlocks_a_new_String_Type_for_the_Harp!_You_can_level_it_up_just_like_any_other_string!"),
            "displayOrder": 6
        }),
        new HoleBuildingBase(32, <HoleBuildingModel>{
            "name": new GameText("Loaded_Harp"),
            "x1": 2,
            "x2": 10,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Adds_+1_more_string_to_the_Harp,_ready_to_be_strummed_until_the_end_of_(the)_time_(signature)!"),
            "displayOrder": 28
        }),
        new HoleBuildingBase(33, <HoleBuildingModel>{
            "name": new GameText("Packed_Harp"),
            "x1": 2,
            "x2": 11,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Adds_+1_more_string_to_the_Harp,_you'll_find_it_right_next_to_all_your_other_strings!"),
            "displayOrder": 19
        }),
        new HoleBuildingBase(34, <HoleBuildingModel>{
            "name": new GameText("Hefty_Harp"),
            "x1": 2,
            "x2": 13,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Adds_+1_more_string_to_the_Harp,_it_even_makes_sound_when_strummed!_The_other_ones_do_too,_but_like,_this_one_does_too!_Just_incase_you_were_worried_it_wouldn't."),
            "displayOrder": 60
        }),
        new HoleBuildingBase(35, <HoleBuildingModel>{
            "name": new GameText("Multitudinal_Harp"),
            "x1": 2,
            "x2": 15,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Adds_+9999_more_strings_to_the_Harp!_Haha_nah_just_+1_string,_figured_I'd_keep_you_on_your_toes!_If_I_tricked_you,_you_must_go_pluck_the_F_string."),
            "displayOrder": 25
        }),
        new HoleBuildingBase(36, <HoleBuildingModel>{
            "name": new GameText("Sumptuous_Harp"),
            "x1": 2,
            "x2": 17,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Adds_+1_more_string_to_the_Harp..._all_these_strings_really_remind_me_of_string_cheese,_I_used_to_love_it!"),
            "displayOrder": 23
        }),
        new HoleBuildingBase(37, <HoleBuildingModel>{
            "name": new GameText("Domino_Effect"),
            "x1": 2,
            "x2": 4,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Strings_give_+20%_more_per_string_plucked_during_a_strum..._let_me_explain._Imagine_you_have_5_strings,_this_would_mean_the_final_string_you_pluck_would_be_worth_DOUBLE!"),
            "displayOrder": 29
        }),
        new HoleBuildingBase(38, <HoleBuildingModel>{
            "name": new GameText("Variety_Effect"),
            "x1": 2,
            "x2": 6,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Strings_give_+30%_more_for_each_unique_string_type_on_your_harp..._I_see_you_currently_have_$_different_strings_on_your_harp,_so_your_strings_are_all_worth_#%_more!"),
            "displayOrder": 53
        }),
        new HoleBuildingBase(39, <HoleBuildingModel>{
            "name": new GameText("Stringy_Effect"),
            "x1": 2,
            "x2": 3,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Strings_give_+15%_more._@_More_what,_you_ask?_More_everything!_They_give_more_String_EXP,_more_notes,_higher_chance_for_opal..._so_yea,_MORE!"),
            "displayOrder": 50
        }),
        new HoleBuildingBase(40, <HoleBuildingModel>{
            "name": new GameText("Reroll_Keeper"),
            "x1": 1,
            "x2": 5,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Each_unused_reroll_you_have_in_a_Bravery_Story_gives_+10%_Sword_Max_DMG._So_don't_be_all_loosey_goosey_with_those_rerolls!"),
            "displayOrder": 34
        }),
        new HoleBuildingBase(41, <HoleBuildingModel>{
            "name": new GameText("Fractalfly_~_Harp_Synergy"),
            "x1": 2,
            "x2": 13,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Boosts_your_Harp_Note_production_by_1.10x_per_Undying_Hive_Layer_you've_destroyed!_@_Total_Bonus:_{x"),
            "displayOrder": 40
        }),
        new HoleBuildingBase(42, <HoleBuildingModel>{
            "name": new GameText("Double_Dinger_Ringer"),
            "x1": 1,
            "x2": 3,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Ringing_the_Bell_now_has_a_+30%_chance_of_giving_+2_LV_to_a_bonus,_instead_of_just_+1_LV"),
            "displayOrder": 7
        }),
        new HoleBuildingBase(43, <HoleBuildingModel>{
            "name": new GameText("RNG_Oxidizing_Layer"),
            "x1": 1,
            "x2": 4,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("When_you_Clean_the_Bell_and_FAIL_to_get_a_new_Improvement_Method,_the_success_chance_for_next_time_goes_up_by_1.25x._This_happens_every_fail,_and_resets_when_you_finally_succeed!"),
            "displayOrder": 20
        }),
        new HoleBuildingBase(44, <HoleBuildingModel>{
            "name": new GameText("Gloomie_Mulch"),
            "x1": 0,
            "x2": 14,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Gloomie_mushrooms_respawn_+10%_faster!_In_fact,_ALL_monsters_across_all_the_worlds_of_IdleOn_respawn_+10%_faster!"),
            "displayOrder": 46
        }),
        new HoleBuildingBase(45, <HoleBuildingModel>{
            "name": new GameText("Improvement_Stackin'"),
            "x1": 1,
            "x2": 12,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("For_every_25_LVs_across_all_Improvement_Methods_upgrades_at_the_Bell,_all_your_Improvement_Method_bonuses_are_1.10x_higher!_@_Total_bonus:_}x"),
            "displayOrder": 38
        }),
        new HoleBuildingBase(46, <HoleBuildingModel>{
            "name": new GameText("Gloomie_Lootie"),
            "x1": 0,
            "x2": 6,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("+5%_Drop_Rate_for_each_Colony_of_Gloomie_Mushrooms_defeated!_Drop_rate_here_as_in_like,_the_one_for_stuff_outside_of_the_Caverns._@_Total_Bonus:_+{%"),
            "displayOrder": 47
        }),
        new HoleBuildingBase(47, <HoleBuildingModel>{
            "name": new GameText("Gloomie_Expie"),
            "x1": 0,
            "x2": 15,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("+25%_Class_EXP_gain_for_each_Colony_of_Gloomie_Mushrooms_defeated!_@_Total_Bonus:_+{%"),
            "displayOrder": 48
        }),
        new HoleBuildingBase(48, <HoleBuildingModel>{
            "name": new GameText("Gloomie_Opie"),
            "x1": 0,
            "x2": 16,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("+10%_Villager_EXP_gain_for_each_Colony_of_Gloomie_Mushrooms_successfully_romanced..._or_defeated,_whichever_is_higher._@_Total_Bonus:_+{%"),
            "displayOrder": 54
        }),
        new HoleBuildingBase(49, <HoleBuildingModel>{
            "name": new GameText("Motherlode_Trickledown"),
            "x1": 0,
            "x2": 3,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("+15%_All_Skill_Efficiency,_and_+10%_All_Skill_EXP_gain_per_Motherlode_Layer_you've_destroyed!"),
            "displayOrder": 44
        }),
        new HoleBuildingBase(50, <HoleBuildingModel>{
            "name": new GameText("Fractalfly_Trickledown"),
            "x1": 0,
            "x2": 15,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("+15%_All_Skill_Efficiency,_and_+10%_All_Skill_EXP_gain_per_Undying_Hive_Layer_you've_destroyed!"),
            "displayOrder": 61
        }),
        new HoleBuildingBase(51, <HoleBuildingModel>{
            "name": new GameText("Rift_Guy"),
            "x1": 4,
            "x2": 0,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Hey_bet_you_weren't_expecting_to_see_me_here,_huh?_Well,_that's_just_how_it_goes_with_me,_it's_in_my_blood._It's_how_I_roll._Go_ahead,_create_me._Or_don't,_I'll_keep_being_me."),
            "displayOrder": 35
        }),
        new HoleBuildingBase(52, <HoleBuildingModel>{
            "name": new GameText("DNA_Rock_Tumbler"),
            "x1": 0,
            "x2": 0,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Gives_you_a_+60%_chance_to_get_an_additional_Grey_Gene_when_trashing_a_Mob_for_every_Power_of_10_Gravel_you_have._@_Total_Bonus:_+{%_Chance_for_extra_Gene"),
            "displayOrder": 8
        }),
        new HoleBuildingBase(53, <HoleBuildingModel>{
            "name": new GameText("Final_Ballad_of_the_Snail"),
            "x1": 0,
            "x2": 13,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Gives_you_a_1.04x_higher_success_chance_when_leveling_up_Snail_for_every_Power_of_10_Trebel_Notes_you_have._@_Total_Bonus:_{x_Snail_success_chance"),
            "displayOrder": 21
        }),
        new HoleBuildingBase(54, <HoleBuildingModel>{
            "name": new GameText("Noise_Reduction_Therapy"),
            "x1": 0,
            "x2": 15,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Gives_you_a_multiplicative_1.20x_Stealth_bonus_for_all_ninjas_for_every_Power_of_10_Quaver_Notes_you_have._@_Total_Bonus:_{x_Stealth"),
            "displayOrder": 30
        }),
        new HoleBuildingBase(55, <HoleBuildingModel>{
            "name": new GameText("Tune_of_Artifaction"),
            "x1": 0,
            "x2": 11,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Gives_you_+10%_Artifact_Find_Chance_for_every_Power_of_10_Natural_Notes_you_have._@_Total_Bonus:_+{%_Artifact_Find_Chance"),
            "displayOrder": 9
        }),
        new HoleBuildingBase(56, <HoleBuildingModel>{
            "name": new GameText("Heavy_Redstone_Seasoning"),
            "x1": 0,
            "x2": 2,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Gives_you_a_multiplicative_1.30x_Cooking_Speed_bonus_for_every_Power_of_10_Redstone_you_have._@_Total_Bonus:_{x_Cooking_Speed"),
            "displayOrder": 62
        }),
        new HoleBuildingBase(57, <HoleBuildingModel>{
            "name": new GameText("True_Golden_Edge"),
            "x1": 0,
            "x2": 1,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Gives_all_your_players_+20%_Damage_for_every_Power_of_10_Golddust_you_have._@_Total_Bonus:_+{%_Damage"),
            "displayOrder": 71
        }),
        new HoleBuildingBase(58, <HoleBuildingModel>{
            "name": new GameText("Loadin'_some_'Lode"),
            "x1": 1,
            "x2": 0,
            "maxLevel": 12,
            "x3": 1,
            "description": new GameText("Gives_+5_Bucket_Fill_Rate_per_Power_of_10_Motherlode_Ore_mined._You_have_mined_#_so_far!_@_Total_Bonus:_+{/hr_Bucket_Fill_Rate"),
            "displayOrder": 80
        }),
        new HoleBuildingBase(59, <HoleBuildingModel>{
            "name": new GameText("Hiring_the_Hounds_from_Beyond"),
            "x1": 1,
            "x2": 0,
            "maxLevel": 30,
            "x3": 1,
            "description": new GameText("Gives_+10_B.F.R._per_100_hounds_defeated_in_best_runs_of_each_class._尬__Beginner:!,_Warrior:#,_Archer:$,_Mage:%_@_Total_Bonus:_+{/hr_Bucket_Fill_Rate_(B.F.R.)"),
            "displayOrder": 69
        }),
        new HoleBuildingBase(60, <HoleBuildingModel>{
            "name": new GameText("Triple_Tap_Tinkle"),
            "x1": 1,
            "x2": 6,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Ringing_the_Bell_now_has_another_+30%_chance_of_giving_+2_LV_to_a_bonus_instead_of_just_+1_LV._Also,_there's_a_new_+20%_chance_of_giving_+3_LV_instead_of_+2_or_+1!"),
            "displayOrder": 79
        }),
        new HoleBuildingBase(61, <HoleBuildingModel>{
            "name": new GameText("Compound_Interest"),
            "x1": 2,
            "x2": 12,
            "maxLevel": 600,
            "x3": undefined,
            "description": new GameText("You_start_with_+1_more_Court_Coins_every_Power_of_2_HRs_of_AFK_time_at_the_Justice_Monument!_So_2Hrs_you_get_+1_coin,_4Hrs_you_get_+2_coins,_8Hrs_you_get_+3_coins,_and_so_on!"),
            "displayOrder": 63
        }),
        new HoleBuildingBase(62, <HoleBuildingModel>{
            "name": new GameText("Big_Jar_Mach_II"),
            "x1": 3,
            "x2": 20,
            "maxLevel": 10,
            "x3": 1,
            "description": new GameText("Upgrades_the_main_jar,_doubling_the_base_value_of_every_rupie_you_find._So_if_you_see_2_red_rupies,_you_actually_got_4!"),
            "displayOrder": 85
        }),
        new HoleBuildingBase(63, <HoleBuildingModel>{
            "name": new GameText("Big_Jar_Mach_III"),
            "x1": 3,
            "x2": 21,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Upgrades_the_main_jar,_allowing_you_to_produce_2_jar_types_at_once!"),
            "displayOrder": 74
        }),
        new HoleBuildingBase(64, <HoleBuildingModel>{
            "name": new GameText("Big_Jar_Mach_IV"),
            "x1": 3,
            "x2": 22,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Upgrades_the_main_jar,_increasing_the_chance_for_multiple_rupies_in_a_jar_by_+50%"),
            "displayOrder": 81
        }),
        new HoleBuildingBase(65, <HoleBuildingModel>{
            "name": new GameText("Big_Jar_Mach_V"),
            "x1": 3,
            "x2": 24,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Upgrades_the_main_jar,_doubling_the_base_value_of_every_rupie_you_find_AGAIN!_If_2_red_rupies_gave_you_4_before,_now_it's_8!!!"),
            "displayOrder": 36
        }),
        new HoleBuildingBase(66, <HoleBuildingModel>{
            "name": new GameText("Big_Jar_Mach_VI"),
            "x1": 3,
            "x2": 25,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Upgrades_the_main_jar,_allowing_you_to_produce_3_jar_types_at_once!"),
            "displayOrder": 89
        }),
        new HoleBuildingBase(67, <HoleBuildingModel>{
            "name": new GameText("Big_Jar_Mach_VII"),
            "x1": 3,
            "x2": 27,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Upgrades_the_main_jar,_reducing_the_production_amount_required_to_make_jars_by_30%_so_you_can_make_them_faster!"),
            "displayOrder": 64
        }),
        new HoleBuildingBase(68, <HoleBuildingModel>{
            "name": new GameText("Big_Jar_Mach_VIII"),
            "x1": 3,
            "x2": 29,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Upgrades_the_main_jar,_doubling_the_base_value_of_every_rupie_you_find!_This_does_not_stack_with_the_other_ones..._just_kidding_it_totally_does!_ANOTHER_2x_RUPIES!!!"),
            "displayOrder": 90
        }),
        new HoleBuildingBase(69, <HoleBuildingModel>{
            "name": new GameText("Break_All_Button"),
            "x1": 3,
            "x2": 21,
            "maxLevel": 200,
            "x3": 1,
            "description": new GameText("Adds_a_new_button_to_the_top_left_of_the_Jar,_allowing_you_to_break_all_jars_at_once!"),
            "displayOrder": 76
        }),
        new HoleBuildingBase(70, <HoleBuildingModel>{
            "name": new GameText("Max_Monument_Rewards"),
            "x1": 1,
            "x2": 24,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Monument_Reward_Multi_now_increases_at_the_normal_rate_of_+100%_daily_for_4_full_days!_Before_this_upgrade,_it_was_only_2_days..."),
            "displayOrder": 70
        }),
        new HoleBuildingBase(71, <HoleBuildingModel>{
            "name": new GameText("Supergiant_Jars"),
            "x1": 3,
            "x2": 20,
            "maxLevel": 25,
            "x3": 1,
            "description": new GameText("Jars_now_COMBINE_to_save_space!_10_Jars_becomes_1_large_jar,_which_gives_10x_rewards._10_large_jars_become_1_giant_jar,_which_gives_100x_rewards._This_continues_forever!"),
            "displayOrder": 87
        }),
        new HoleBuildingBase(72, <HoleBuildingModel>{
            "name": new GameText("Light_Speed"),
            "x1": 3,
            "x2": 25,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Every_POW_10_white_rupies_you_own_increases_the_production_rate_of_jars_by_+10%_@_Total_Bonus:_+{%_Jar_Producton_Rate"),
            "displayOrder": 91
        }),
        new HoleBuildingBase(73, <HoleBuildingModel>{
            "name": new GameText("Dark_Luck"),
            "x1": 3,
            "x2": 27,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Every_POW_10_dark_rupies_you_own_increases_the_chance_of_enchanting_collectibles_from_the_Enchanted_Jar_by_1.10x_@_Total_Bonus:_{x_Enchantment"),
            "displayOrder": 65
        }),
        new HoleBuildingBase(74, <HoleBuildingModel>{
            "name": new GameText("Jar_Production_Line"),
            "x1": 3,
            "x2": 22,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("The_requirement_to_make_a_jar_is_5%_lower_per_POW_10_jars_made_of_the_previous_type._For_example,_making_100_Simple_Jars_would_mean_Tall_jars_are_10%_quicker_to_make!"),
            "displayOrder": 78
        }),
        new HoleBuildingBase(75, <HoleBuildingModel>{
            "name": new GameText("Advanced_Collection"),
            "x1": 3,
            "x2": 28,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("You_can_now_find_new_collectible_types_from_jars,_found_in_the_new_2nd_page_of_your_collection!_Go_collect_'em_all!"),
            "displayOrder": 72
        }),
        new HoleBuildingBase(76, <HoleBuildingModel>{
            "name": new GameText("Collect_'Em_All"),
            "x1": 3,
            "x2": 23,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Gives_a_1.02x_chance_to_find_a_new_collectible_for_every_digit_of_all_the_rupies_you_own._@_Total_Bonus:_{x_Collectible_Chance"),
            "displayOrder": 86
        }),
        new HoleBuildingBase(77, <HoleBuildingModel>{
            "name": new GameText("Roaring_Flame"),
            "x1": 3,
            "x2": 26,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("+25%_chance_to_get_DOUBLE_the_Torches_from_Ancient_Golems_when_picking_them_up!"),
            "displayOrder": 66
        }),
        new HoleBuildingBase(78, <HoleBuildingModel>{
            "name": new GameText("The_Sicilian"),
            "x1": 3,
            "x2": 25,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("+10%_Total_Gambit_Score"),
            "displayOrder": 92
        }),
        new HoleBuildingBase(79, <HoleBuildingModel>{
            "name": new GameText("Evertree_Trickledown"),
            "x1": 3,
            "x2": 20,
            "maxLevel": 400,
            "x3": 1,
            "description": new GameText("+15%_All_Skill_Efficiency,_and_+10%_All_Skill_EXP_gain_per_Evertree_Trunk_you've_whittled!"),
            "displayOrder": 22
        }),
        new HoleBuildingBase(80, <HoleBuildingModel>{
            "name": new GameText("Evertree_~_Rupie_Synergy"),
            "x1": 3,
            "x2": 20,
            "maxLevel": 100,
            "x3": 1,
            "description": new GameText("Boosts_overall_Rupie_value_by_1.10x_per_Evertree_Trunk_you've_whittled!_@_Total_Bonus:_{x"),
            "displayOrder": 73
        }),
        new HoleBuildingBase(81, <HoleBuildingModel>{
            "name": new GameText("Rock_Smart"),
            "x1": 3,
            "x2": 23,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("After_much_thought,_this_schematic_has_decided_to_give_+20%_Monument_AFK_gain,_and_+2_Starting_Attempts_for_the_Wisdom_Story_per_POW_10_Wisdom_Monument_Hours."),
            "displayOrder": 82
        }),
        new HoleBuildingBase(82, <HoleBuildingModel>{
            "name": new GameText("Sanctum_of_LOOT"),
            "x1": 3,
            "x2": 27,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("+20%_Drop_Rate_for_each_Sanctum_of_Ancient_Golems_you've_cleared!_@_Total_Bonus:_+{%"),
            "displayOrder": 67
        }),
        new HoleBuildingBase(83, <HoleBuildingModel>{
            "name": new GameText("Sanctum_of_EXP"),
            "x1": 3,
            "x2": 28,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("+40%_Class_EXP_for_each_Sanctum_of_Ancient_Golems_you've_cleared!_@_Total_Bonus:_+{%"),
            "displayOrder": 10
        }),
        new HoleBuildingBase(84, <HoleBuildingModel>{
            "name": new GameText("Sanctum_of_DMG"),
            "x1": 3,
            "x2": 29,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("+100%_Total_Damage_for_each_Sanctum_of_Ancient_Golems_you've_cleared!_@_Total_Bonus:_+{%"),
            "displayOrder": 75
        }),
        new HoleBuildingBase(85, <HoleBuildingModel>{
            "name": new GameText("Peer_Reviewed_Books"),
            "x1": 3,
            "x2": 21,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Bolaia_now_get_+7%_Study_Rate_per_LV,_instead_of_the_previous_+5%_per_LV!"),
            "displayOrder": 77
        }),
        new HoleBuildingBase(86, <HoleBuildingModel>{
            "name": new GameText("All_This_Ringing_in_my_Ears"),
            "x1": 3,
            "x2": 25,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("When_Ringing_the_Bell,_there_is_now_a_25%_chance_to_get_2x_more_LVs_than_you_otherwise_would_have_gotten!"),
            "displayOrder": 83
        }),
        new HoleBuildingBase(87, <HoleBuildingModel>{
            "name": new GameText("Cutting_Edge_Research"),
            "x1": 3,
            "x2": 24,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Bolaia_now_get_a_massive_+10%_Study_Rate_per_LV,_instead_of_the_previous_+7%_per_LV!"),
            "displayOrder": 93
        }),
        new HoleBuildingBase(88, <HoleBuildingModel>{
            "name": new GameText("Billion_Dollar_Grant"),
            "x1": 3,
            "x2": 29,
            "maxLevel": 1000000000,
            "x3": 1,
            "description": new GameText("Bolaia_now_get_a_sumptuous_+15%_Study_Rate_per_LV,_instead_of_the_previous_+10%_per_LV!"),
            "displayOrder": 11
        }),
        new HoleBuildingBase(89, <HoleBuildingModel>{
            "name": new GameText("Horsey_Gambit"),
            "x1": 3,
            "x2": 22,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Unlocks_the_Horsey_challenge_in_the_Gambit_cavern."),
            "displayOrder": 68
        }),
        new HoleBuildingBase(90, <HoleBuildingModel>{
            "name": new GameText("Bishop_Gambit"),
            "x1": 3,
            "x2": 24,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Unlocks_the_Bishop_challenge_in_the_Gambit_cavern."),
            "displayOrder": 88
        }),
        new HoleBuildingBase(91, <HoleBuildingModel>{
            "name": new GameText("Queen_Gambit"),
            "x1": 3,
            "x2": 20,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Unlocks_the_Queen_challenge_in_the_Gambit_cavern."),
            "displayOrder": 84
        }),
        new HoleBuildingBase(92, <HoleBuildingModel>{
            "name": new GameText("Castle_Gambit"),
            "x1": 3,
            "x2": 21,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Unlocks_the_Castle_challenge_in_the_Gambit_cavern."),
            "displayOrder": 97
        }),
        new HoleBuildingBase(93, <HoleBuildingModel>{
            "name": new GameText("Noob_Gambit"),
            "x1": 3,
            "x2": 27,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Unlocks_the_Noob_challenge_in_the_Gambit_cavern."),
            "displayOrder": 94
        }),
        new HoleBuildingBase(94, <HoleBuildingModel>{
            "name": new GameText("Trench_~_Coin_Synergy"),
            "x1": 4,
            "x2": 31,
            "maxLevel": 500,
            "x3": 1,
            "description": new GameText("Boosts_the_value_of_all_coin_types,_also_called_Currencies,_by_1.10x_per_Trench_Depth_you've_cast!_@_Total_Bonus:_{x"),
            "displayOrder": 98
        }),
        new HoleBuildingBase(95, <HoleBuildingModel>{
            "name": new GameText("Size_DOES_Matter"),
            "x1": 4,
            "x2": 32,
            "maxLevel": 7500,
            "x3": 1,
            "description": new GameText("When_collecting_a_coinstack_at_The_Fountain,_you_get_+10%_MULTI_per_stack_height._Example:If_a_stack_was_5_coins_high,_they'd_all_be_worth_1.50x_more!!!"),
            "displayOrder": 95
        }),
        new HoleBuildingBase(96, <HoleBuildingModel>{
            "name": new GameText("Monument_Mogmaxing"),
            "x1": 1,
            "x2": 34,
            "maxLevel": 25000,
            "x3": 1,
            "description": new GameText("Monument_Reward_Multi_now_increases_at_the_normal_rate_of_+100%_daily_for_6_full_days!_Before_this_upgrade,_it_was_only_4_days..."),
            "displayOrder": 96
        }),
        new HoleBuildingBase(97, <HoleBuildingModel>{
            "name": new GameText("Triple_Decker_Extender"),
            "x1": 4,
            "x2": 30,
            "maxLevel": 150,
            "x3": 1,
            "description": new GameText("All_coinstacks_at_The_Fountain_can_stack_+3_coins_higher_than_before!"),
            "displayOrder": 99
        }),
        new HoleBuildingBase(98, <HoleBuildingModel>{
            "name": new GameText("Trench_Trickledown"),
            "x1": 4,
            "x2": 31,
            "maxLevel": 2500,
            "x3": 1,
            "description": new GameText("+15%_All_Skill_Efficiency,_and_+10%_All_Skill_EXP_gain_per_Bottomless_Trench_Depth_you've_cast_down_to!"),
            "displayOrder": 100
        }),
        new HoleBuildingBase(99, <HoleBuildingModel>{
            "name": new GameText("2nd_Billion_Dollar_Grant"),
            "x1": 3,
            "x2": 33,
            "maxLevel": 1000000000,
            "x3": 1,
            "description": new GameText("Bolaia_now_get_a_brilliant_+20%_Study_Rate_per_LV,_instead_of_the_previous_+15%_per_LV!"),
            "displayOrder": 101
        }),
        new HoleBuildingBase(100, <HoleBuildingModel>{
            "name": new GameText("Glunko_Conglomeration"),
            "x1": 4,
            "x2": 34,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Crystal_Glunko_monsters_in_Cavern_18_now_respawn_25%_faster!"),
            "displayOrder": 102
        }),
        new HoleBuildingBase(101, <HoleBuildingModel>{
            "name": new GameText("More_Goo"),
            "x1": 4,
            "x2": 35,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Whenever_you_pick_up_shapes_dropped_by_Crystal_Glunko_monsters,_there's_a_10%_chance_to_get_DOUBLE_the_amount!"),
            "displayOrder": 103
        }),
        new HoleBuildingBase(102, <HoleBuildingModel>{
            "name": new GameText("Justin_Opal"),
            "x1": 0,
            "x2": 36,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Its_'just_an'_Opal._A_single_opal."),
            "displayOrder": 104
        }),
        new HoleBuildingBase(103, <HoleBuildingModel>{
            "name": new GameText("Even_More_Goo"),
            "x1": 4,
            "x2": 36,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Boosts_your_Double_Shape_chance_from_10%_up_to_20%"),
            "displayOrder": 105
        }),
        new HoleBuildingBase(104, <HoleBuildingModel>{
            "name": new GameText("Anotha_One"),
            "x1": 1,
            "x2": 37,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Gives_you_a_2nd_Golden_Bucket,_which_fills_faster_as_described_by_the_'Golden_Bucket_Boost'_upgrade_at_Cavern_16's_Fountain"),
            "displayOrder": 51
        }),
        new HoleBuildingBase(105, <HoleBuildingModel>{
            "name": new GameText("Increasingly_More_Goo"),
            "x1": 4,
            "x2": 37,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("Boosts_your_Double_Shape_chance_from_20%_up_to_30%"),
            "displayOrder": 31
        }),
        new HoleBuildingBase(106, <HoleBuildingModel>{
            "name": new GameText("NameNameName"),
            "x1": 3,
            "x2": 24,
            "maxLevel": 10,
            "x3": undefined,
            "description": new GameText("desc"),
            "displayOrder": -1
        })    
]
}
