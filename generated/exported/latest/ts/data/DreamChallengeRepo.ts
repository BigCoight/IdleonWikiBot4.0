import { DreamChallengeModel } from '../model/dreamChallengeModel';
import { GameText } from '../model/gameText';

export class DreamChallengeBase { constructor(public index: number, public data: DreamChallengeModel) { } }



export const initDreamChallengeRepo = () => {
    return [    
        new DreamChallengeBase(0, <DreamChallengeModel>{
            "challenge": new GameText("Greenstack_20_different_items_in_your_Storage_Chest"),
            "req": 20,
            "reward": new GameText("Unlock_next_Equinox_upgrade"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(1, <DreamChallengeModel>{
            "challenge": new GameText("Get_400_kills_in_a_single_Killroy_run._Why_do_they_keep_respawning_anyway,_are_they_stupid?"),
            "req": 400,
            "reward": new GameText("+1_Trophy_per_Weekly_Battle_boss_kill_forever"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(2, <DreamChallengeModel>{
            "challenge": new GameText("Reach_Lv_100_on_all_of_your_characters._Single_character_accounts,_it's_your_time_to_shine!"),
            "req": 1,
            "reward": new GameText("Unlock_next_Equinox_upgrade"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(3, <DreamChallengeModel>{
            "challenge": new GameText("Reach_a_total_Refinery_Rank_of_30_across_all_cycles"),
            "req": 30,
            "reward": new GameText("+10%_Equinox_Bar_fill_rate"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(4, <DreamChallengeModel>{
            "challenge": new GameText("Get_a_single_sample_of_1_million_or_more_of_any_item._7_digit_sample_club,_you_in?"),
            "req": 1,
            "reward": new GameText("New_Star_Talent"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(5, <DreamChallengeModel>{
            "challenge": new GameText("Reach_wave_50_on_first_6_Tower_Defence_Worship_Summons"),
            "req": 6,
            "reward": new GameText("Unlock_next_Equinox_upgrade"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(6, <DreamChallengeModel>{
            "challenge": new GameText("Defeat_all_5_difficulties_of_a_Weekly_BATTLE_boss._RIP!"),
            "req": 1,
            "reward": new GameText("+3_Max_LV_for_Equinox_Upgrade_'Liquidvestment'"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(7, <DreamChallengeModel>{
            "challenge": new GameText("Max_out_5_stat_upgrades_within_the_Flurbo_Shop_of_the_Dungeon"),
            "req": 5,
            "reward": new GameText("Unlock_next_Equinox_upgrade"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(8, <DreamChallengeModel>{
            "challenge": new GameText("Defeat_the_Vengeful_Grandfrogger,_4th_difficulty,_in_a_party_with_others_or_alone."),
            "req": 1,
            "reward": new GameText("Tick_Tock_book_from_alchemy_can_now_go_up_to_Lv.200"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(9, <DreamChallengeModel>{
            "challenge": new GameText("Reach_Lv_300_Construction_on_any_character"),
            "req": 300,
            "reward": new GameText("+15%_Equinox_Bar_fill_rate"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(10, <DreamChallengeModel>{
            "challenge": new GameText("Reach_Lv_250_on_all_of_your_characters,_every_one_of_them._Yes,_even_the_bad_ones_you_neglect"),
            "req": 1,
            "reward": new GameText("Unlock_next_Equinox_upgrade"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(11, <DreamChallengeModel>{
            "challenge": new GameText("Greenstack_75_different_items_in_your_Storage_Chest"),
            "req": 75,
            "reward": new GameText("+1_Trophy_per_Weekly_Battle_boss_kill_forever"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(12, <DreamChallengeModel>{
            "challenge": new GameText("Get_100,000_sec_of_instant_progress_from_a_single_use_of_Cranium_Cooking_talent"),
            "req": 100000,
            "reward": new GameText("+5_Max_LV_for_'Matching_Scims'_Equinox_Upgrade"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(13, <DreamChallengeModel>{
            "challenge": new GameText("Reach_a_total_shrine_lv_of_140_across_all_shrines"),
            "req": 140,
            "reward": new GameText("Unlock_next_Equinox_upgrade"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(14, <DreamChallengeModel>{
            "challenge": new GameText("Defeat_the_Inevitable_Snakenhotep_in_a_party_with_others_or_alone._That's_the_3rd_and_final_W2_Dungeon_boss"),
            "req": 1,
            "reward": new GameText("+20%_Equinox_Bar_fill_rate"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(15, <DreamChallengeModel>{
            "challenge": new GameText("Fill_half_of_your_cog_board,_at_least_48_slots,_with_Ulti_Double_Cogs."),
            "req": 48,
            "reward": new GameText("+4_Max_LV_for_'Liquidvestment'_Equinox_Upgrade"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(16, <DreamChallengeModel>{
            "challenge": new GameText("Get_a_Lucky_Lad_trophy_drop_on_a_beginner_type_character"),
            "req": 1,
            "reward": new GameText("New_Recipe_in_Anvil_III_for_the_'Luckier_Lad'_trophy"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(17, <DreamChallengeModel>{
            "challenge": new GameText("Reach_a_total_Refinery_Rank_of_60_across_all_cycles"),
            "req": 60,
            "reward": new GameText("Unlock_next_Equinox_upgrade"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(18, <DreamChallengeModel>{
            "challenge": new GameText("Use_a_stack_of_100,000_cooking_Ladles_in_a_single_usage"),
            "req": 1,
            "reward": new GameText("+10_Max_LV_for_'Matching_Scims'_Equinox_Upgrade"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(19, <DreamChallengeModel>{
            "challenge": new GameText("Defeat_the_Caustic_Glaciaxus_in_a_party_with_others_or_alone._That's_the_3rd_and_final_W3_Dungeon_boss"),
            "req": 1,
            "reward": new GameText("+25%_Equinox_Bar_fill_rate"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(20, <DreamChallengeModel>{
            "challenge": new GameText("Reach_round_115_in_the_Mob_Arena,_but_only_using_a_team_of_4_Mobs_or_less"),
            "req": 115,
            "reward": new GameText("Unlock_next_Equinox_upgrade"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(21, <DreamChallengeModel>{
            "challenge": new GameText("Upgrade_the_Bobjoepickle_vial_to_Lv_2._It_will_still_do_nothing,_but_one_can_dream!"),
            "req": 2,
            "reward": new GameText("+5_Max_LV_for_'Faux_Jewels'_Equinox_Upgrade"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(22, <DreamChallengeModel>{
            "challenge": new GameText("Reach_Lv_500_on_all_of_your_characters._That's_over_half_way_to_the_fabled_9999!"),
            "req": 1,
            "reward": new GameText("+30%_Equinox_Bar_fill_rate"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(23, <DreamChallengeModel>{
            "challenge": new GameText("Have_15_chemical_plants_just_chillin'_in_your_Gaming_Garden_all_at_once"),
            "req": 15,
            "reward": new GameText("Unlock_next_Equinox_upgrade"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(24, <DreamChallengeModel>{
            "challenge": new GameText("Get_2000_kills_in_a_single_Killroy_run._Seems_like_a_lot,_but_compared_to_your_deathnote,_it_really_isn't_huh..."),
            "req": 2000,
            "reward": new GameText("+35%_Equinox_Bar_fill_rate"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(25, <DreamChallengeModel>{
            "challenge": new GameText("Get_a_total_of_100_BILLION_Green_Mushroom_deathnote_kills."),
            "req": 1,
            "reward": new GameText("+4_Max_LV_for_'Food_Lust'_Equinox_Upg"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(26, <DreamChallengeModel>{
            "challenge": new GameText("Get_a_single_sample_of_1_billion_or_more_of_any_item._10_digit_sample_club,_you_in?"),
            "req": 1,
            "reward": new GameText("+10_Max_LV_for_'Faux_Jewels'_Equinox_Upgrade"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(27, <DreamChallengeModel>{
            "challenge": new GameText("Reach_wave_121_on_first_6_Tower_Defence_Worship_Summons"),
            "req": 6,
            "reward": new GameText("+200_Starting_Points_in_Worship_TD"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(28, <DreamChallengeModel>{
            "challenge": new GameText("Greenstack_200_different_items_in_your_Storage_Chest"),
            "req": 200,
            "reward": new GameText("Unlock_next_Equinox_upgrade"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(29, <DreamChallengeModel>{
            "challenge": new GameText("Successfully_take_a_Red_Frisbee_sample_at_Wood_Mushrooms._Yeah,_it's_possible"),
            "req": 1,
            "reward": new GameText("+40%_Equinox_Bar_fill_rate"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(30, <DreamChallengeModel>{
            "challenge": new GameText("Get_100_5_star_ruby_cards._Or,_get_1_500_star_card._The_latter_does_not_exist._Sadly"),
            "req": 100,
            "reward": new GameText("+4_Max_LV_for_'Equinox_Symbols'_Equinox_Upgrade"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(31, <DreamChallengeModel>{
            "challenge": new GameText("Acquire_all_10_Megafeathers_from_Orion_the_Great_Owl,_and_all_12_Megafish_from_Poppy_the_Kangaroo_Mouse"),
            "req": 22,
            "reward": new GameText("Unlock_next_Equinox_upgrade"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(32, <DreamChallengeModel>{
            "challenge": new GameText("Unlock_75_or_more_Portals_on_a_single_Voidwalker_Speedrun"),
            "req": 75,
            "reward": new GameText("+6_Max_LV_for_'Slow_Roast_Wiz'_Equinox_Upgrade"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(33, <DreamChallengeModel>{
            "challenge": new GameText("Reach_a_total_Cooking_Meal_Upgrade_Lv_of_4242_across_all_meals"),
            "req": 4242,
            "reward": new GameText("'Food_Lust'_Equinox_Upg_now_reduces_cost_by_-42%_per_stack"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(34, <DreamChallengeModel>{
            "challenge": new GameText("Find_every_type_of_hat_in_Sneaking,_including_the_Funky_Hat,_which_is_a_SUPER_rare_drop_from_the_lobby_floor..."),
            "req": 15,
            "reward": new GameText("+10_Max_LV_for_'Matching_Scims'_Equinox_Upgrade"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(35, <DreamChallengeModel>{
            "challenge": new GameText("Get_at_least_100_Killroy_kills_on_HALF_of_monsters_in_World_1_through_6,_as_shown_in_Killroy_Prime_in_Rift"),
            "req": 40,
            "reward": new GameText("+15_Max_LV_for_'Voter_Rights'_Equinox_Upgrade"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(36, <DreamChallengeModel>{
            "challenge": new GameText("Hit_a_bomb_instantly_while_playing_Mr._Minehead's_Depth_Charge_5_times"),
            "req": 5,
            "reward": new GameText("Unlock_next_Equinox_upgrade"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(37, <DreamChallengeModel>{
            "challenge": new GameText("Create_a_Tier_25_Sushi_at_the_Sushi_Station"),
            "req": 25,
            "reward": new GameText("+5_Max_LV_for_'Nonstop_Studies'_Equinox_Upgrade"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(38, <DreamChallengeModel>{
            "challenge": new GameText("Reach_Worker_Class_Lv.3_or_higher_at_The_Clamworks_in_World_7"),
            "req": 3,
            "reward": new GameText("+60%_Equinox_Bar_fill_rate"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(39, <DreamChallengeModel>{
            "challenge": new GameText("Reach_Showdown_100_at_the_Emperor's_Castle_in_World_6"),
            "req": 100,
            "reward": new GameText("+10_Max_LV_for_'Matching_Scims'_Equinox_Upgrade"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(40, <DreamChallengeModel>{
            "challenge": new GameText("Fill_half_of_your_cog_board,_at_least_48_slots,_with_Jewel_Cogs._They're_unlocked_from_Duperbits_in_Gaming."),
            "req": 48,
            "reward": new GameText("+65%_Equinox_Bar_fill_rate"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(41, <DreamChallengeModel>{
            "challenge": new GameText("Reach_Lv_1000_on_ALL_your_characters!"),
            "req": 1,
            "reward": new GameText("All_Minehead_opponents_have_1_less_Depth_Charge"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(42, <DreamChallengeModel>{
            "challenge": new GameText("Reach_LV._30_for_any_Palette_Colour_in_Gaming"),
            "req": 30,
            "reward": new GameText("+5_Max_LV_for_'Nonstop_Studies'_Equinox_Upgrade"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(43, <DreamChallengeModel>{
            "challenge": new GameText("Reclaim_at_least_50_of_the_King_Rat's_missing_crowns,_as_shown_in_your_Gaming_Logbook"),
            "req": 50,
            "reward": new GameText("+5_Max_LV_for_'Nonstop_Studies'_Equinox_Upgrade"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(44, <DreamChallengeModel>{
            "challenge": new GameText("Complete_300_different_Quests._This_is_the_same_value_used_by_those_Star_Talents_of_yours_on_the_1st_page!"),
            "req": 300,
            "reward": new GameText("+75%_Equinox_Bar_fill_rate"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(45, <DreamChallengeModel>{
            "challenge": new GameText("Help_Bolaia,_Student_of_Cavern_Lore,_reach_Lv_200_or_higher"),
            "req": 200,
            "reward": new GameText("1.03x_Equinox_Bar_fill_rate,_MULTI!"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(46, <DreamChallengeModel>{
            "challenge": new GameText("Level_up_your_C_String_at_The_Harp_in_the_Caverns_to_Lv_150_or_higher"),
            "req": 150,
            "reward": new GameText("+90%_Equinox_Bar_fill_rate"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(47, <DreamChallengeModel>{
            "challenge": new GameText("Defeat_300_opponents_in_Endless_Summoning"),
            "req": 300,
            "reward": new GameText("+5_Max_LV_for_'Nonstop_Studies'_Equinox_Upgrade"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(48, <DreamChallengeModel>{
            "challenge": new GameText("Reach_10,000,000+_Total_Points_in_the_Gambit_Cavern"),
            "req": 10000000,
            "reward": new GameText("+100%_Equinox_Bar_fill_rate"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(49, <DreamChallengeModel>{
            "challenge": new GameText("Reach_LV._60_for_any_Palette_Colour_in_Gaming"),
            "req": 60,
            "reward": new GameText("1.05x_Equinox_Bar_fill_rate,_MULTI!"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(50, <DreamChallengeModel>{
            "challenge": new GameText("Reach_Sanctum_25_in_the_Temple_Cavern"),
            "req": 25,
            "reward": new GameText("+5_Max_LV_for_'Nonstop_Studies'_Equinox_Upgrade"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(51, <DreamChallengeModel>{
            "challenge": new GameText("Get_a_score_of_100,000,000_or_more_in_The_Dawg_Den_Cavern"),
            "req": 100000000,
            "reward": new GameText("+120%_Equinox_Bar_fill_rate"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(52, <DreamChallengeModel>{
            "challenge": new GameText("Collect_60_Stickers_from_Harvesting_Megacrops_in_Farming"),
            "req": 60,
            "reward": new GameText("1.06x_Equinox_Bar_fill_rate,_MULTI!"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(53, <DreamChallengeModel>{
            "challenge": new GameText("Get_a_LV._7_slot_in_Sneaking,_using_Symbols._This_is_the_Green_slot_that_comes_after_the_Lv.6_White_slot."),
            "req": 7,
            "reward": new GameText("+100_Max_possible_LV_for_all_Sneaking_Charms"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(54, <DreamChallengeModel>{
            "challenge": new GameText("Have_16_or_more_Millionmega_Gold_Foods_on_the_Beanstalk._You_must_complete_Sad_Urie's_questline_first..."),
            "req": 16,
            "reward": new GameText("+150%_Equinox_Bar_fill_rate"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(55, <DreamChallengeModel>{
            "challenge": new GameText("Acquire_at_least_8_Megaflesh_from_Bubba_the_Seal"),
            "req": 8,
            "reward": new GameText("+5_Max_LV_for_'Nonstop_Studies'_Equinox_Upgrade"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(56, <DreamChallengeModel>{
            "challenge": new GameText("Find_at_least_1850_items,_according_to_The_Slab"),
            "req": 1850,
            "reward": new GameText("+160%_Equinox_Bar_fill_rate"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(57, <DreamChallengeModel>{
            "challenge": new GameText("Reach_LV._82_for_any_Palette_Colour_in_Gaming"),
            "req": 82,
            "reward": new GameText("+170%_Equinox_Bar_fill_rate"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(58, <DreamChallengeModel>{
            "challenge": new GameText("Reach_a_200,000x_or_higher_multiplier_for_Extra_Bones,_or_Extra_Tachyons._Your_choice."),
            "req": 200000,
            "reward": new GameText("+6_Max_LV_for_'Nonstop_Studies'_Equinox_Upgrade"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(59, <DreamChallengeModel>{
            "challenge": new GameText("Find_a_Nugget_worth_at_least_1000Mx_Bits_Gain_in_Gaming._Yes,_a_BILLIONAIRE_golden_nugget..."),
            "req": 1000000000,
            "reward": new GameText("1.07x_Equinox_Bar_fill_rate,_MULTI!"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(60, <DreamChallengeModel>{
            "challenge": new GameText("Acquire_a_Tier_6_Tiny_Cog._Yes,_a_Tier_6_exactly._Tier_7_and_up_ain't_it."),
            "req": 1,
            "reward": new GameText("+185%_Equinox_Bar_fill_rate"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(61, <DreamChallengeModel>{
            "challenge": new GameText("Reach_Lv._1500_on_any_of_your_characters,_you_absolute_legend"),
            "req": 1,
            "reward": new GameText("+6_Max_LV_for_'Nonstop_Studies'_Equinox_Upgrade"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(62, <DreamChallengeModel>{
            "challenge": new GameText("Add_either_the_Nine_Dart_Finish_Trophy_or_the_Baller_Trophy_to_your_Gallery"),
            "req": 1,
            "reward": new GameText("+190%_Equinox_Bar_fill_rate"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(63, <DreamChallengeModel>{
            "challenge": new GameText("Press_THE_BUTTON_at_least_200_times..._actually,_better_make_that_210_times!"),
            "req": 210,
            "reward": new GameText("+195%_Equinox_Bar_fill_rate"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(64, <DreamChallengeModel>{
            "challenge": new GameText("Create_a_Tier_54_Sushi_at_the_Sushi_Station"),
            "req": 54,
            "reward": new GameText("+7_Max_LV_for_'Nonstop_Studies'_Equinox_Upgrade"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(65, <DreamChallengeModel>{
            "challenge": new GameText("Reclaim_at_least_70_of_the_King_Rat's_missing_crowns,_as_shown_in_your_Gaming_Logbook"),
            "req": 70,
            "reward": new GameText("+200%_Equinox_Bar_fill_rate"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(66, <DreamChallengeModel>{
            "challenge": new GameText("Reach_Worker_Class_Lv.8_or_higher_at_The_Clamworks_in_World_7"),
            "req": 8,
            "reward": new GameText("+3_Exotic_Market_purchases_per_week"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(67, <DreamChallengeModel>{
            "challenge": new GameText("Hit_a_bomb_instantly_while_playing_Mr._Minehead's_Depth_Charge_500_times"),
            "req": 500,
            "reward": new GameText("1.07x_Equinox_Bar_fill_rate,_MULTI!"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(68, <DreamChallengeModel>{
            "challenge": new GameText("Collect_80_Stickers_from_Harvesting_Megacrops_in_Farming"),
            "req": 80,
            "reward": new GameText("+220%_Equinox_Bar_fill_rate"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(69, <DreamChallengeModel>{
            "challenge": new GameText("Acquire_at_least_10_Megaflesh_from_Bubba_the_Seal"),
            "req": 10,
            "reward": new GameText("1.05x_Drop_Rate_multi"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(70, <DreamChallengeModel>{
            "challenge": new GameText("Reach_LV._100_for_any_Palette_Colour_in_Gaming"),
            "req": 100,
            "reward": new GameText("1.05x_Class_EXP_multi"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(71, <DreamChallengeModel>{
            "challenge": new GameText("Find_all_10_Grand_Discoveries_in_Pebble_Cove,_the_first_Spelunking_tunnel"),
            "req": 10,
            "reward": new GameText("All_Research_Grid_bonuses_are_+1%_bigger"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(72, <DreamChallengeModel>{
            "challenge": new GameText("Deliver_the_Unstable_Reliquarium_7_times"),
            "req": 7,
            "reward": new GameText("All_Research_Grid_bonuses_are_+1%_bigger"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(73, <DreamChallengeModel>{
            "challenge": new GameText("Get_a_Rank_20_Ribbon."),
            "req": 1,
            "reward": new GameText("Ribbons_give_+1%_extra_multi_every_10_Ranks!"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(74, <DreamChallengeModel>{
            "challenge": new GameText("Discover_every_object_across_all_Spelunking_tunnels._Better_do_this_now_before_the_next_tunnel_comes_out!"),
            "req": 90,
            "reward": new GameText("+250%_Equinox_Bar_fill_rate"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(75, <DreamChallengeModel>{
            "challenge": new GameText("Reach_Sneaking_Mastery_VII"),
            "req": 7,
            "reward": new GameText("+8_Max_LV_for_'Nonstop_Studies'_Equinox_Upgrade"),
            "filler": new GameText("Filler")
        }),
        new DreamChallengeBase(76, <DreamChallengeModel>{
            "challenge": new GameText("Get_at_least_100_Killroy_kills_on_ALL_monsters_in_World_1_through_6,_as_shown_in_Killroy_Prime_in_Rift"),
            "req": 80,
            "reward": new GameText("All_Research_Grid_bonuses_are_+1%_bigger"),
            "filler": new GameText("Filler")
        })    
]
}
