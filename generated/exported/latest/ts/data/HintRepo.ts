import { GameText } from '../model/gameText';
import { HintModel } from '../model/hintModel';

export class HintBase { constructor(public index: number, public data: HintModel) { } }



export const initHintRepo = () => {
    return [    
        new HintBase(0, <HintModel>{
            "world": 0,
            "num": 0,
            "name": new GameText("Hint_Intro_传"),
            "hint": new GameText("Hints_will_tell_you_specific_details_you'd_not_realize_on_your_own!_Like_how_the_QUICK_button_in_the_bottom_left_of_shops_makes_the_plus_button_on_items_Buy_All!")
        }),
        new HintBase(1, <HintModel>{
            "world": 0,
            "num": 1,
            "name": new GameText("Game_Overview_伪"),
            "hint": new GameText("Juggle_between_fighting_monsters_for_cash_and_collecting_resources_to_make_items._@_Create_new_characters,_specialize_them_to_more_efficiently_farm_resources,_and_defeat_the_boss_at_the_end_of_each_world_to_progress!")
        }),
        new HintBase(2, <HintModel>{
            "world": 0,
            "num": 2,
            "name": new GameText("NPCs_伯"),
            "hint": new GameText("Many_quests_give_unique_items_and_equipment_that_are_super_helpful_for_progressing_in_game!_@_YOU_DONT_NEED_TO_DO_QUESTS_ON_EVERY_CHARACTER,_only_if_you_want_to._@_Also,_the_Piggy_NPC's_are_the_best_NPC's!")
        }),
        new HintBase(3, <HintModel>{
            "world": 0,
            "num": 3,
            "name": new GameText("Talents_估"),
            "hint": new GameText("You_get_3_Talent_Points_per_Class_Level,_which_is_the_levels_you_get_from_fighting_monsters._@_You_also_get_1_Point_every_time_you_level_up_a_specialized_Skill._@_Eventually_you'll_choose_Class_Advancements,_which_unlock_separate_Talent_Tabs._@_Each_of_these_tabs_have_their_own_separate_Talent_Points.")
        }),
        new HintBase(4, <HintModel>{
            "world": 0,
            "num": 4,
            "name": new GameText("Specialized_Skills_伴"),
            "hint": new GameText("Warriors_specialize_in_Mining,_Fishing,_Construction,_Cooking,_and_Gaming._@_Archers_specialize_in_Smithing,_Catching,_Trapping,_Breeding,_and_Sailing._@_Mages_specialize_in_Choppin,_Alchemy,_Worship,_Lab,_and_Divinity.")
        }),
        new HintBase(5, <HintModel>{
            "world": 0,
            "num": 5,
            "name": new GameText("New_Characters_似"),
            "hint": new GameText("Make_new_characters_ASAP_at_the_main_menu!_@_ALL_of_your_characters_work_all_the_time,_so_you_can_play_on_one,_while_the_others_gather_materials_for_you!")
        }),
        new HintBase(6, <HintModel>{
            "world": 0,
            "num": 6,
            "name": new GameText("Auto_Movement_但"),
            "hint": new GameText("You_do_NOT_need_to_have_this_on_to_get_AFK_gains,_it_just_allows_you_to_farm_with_the_game_still_open.")
        }),
        new HintBase(7, <HintModel>{
            "world": 0,
            "num": 7,
            "name": new GameText("Tools_位"),
            "hint": new GameText("Stats_from_tools_count_at_all_times._For_example,_equipping_a_pickaxe_with_{2_STR_will_give_your_character_{2_STR_even_when_you_aren't_mining.")
        }),
        new HintBase(8, <HintModel>{
            "world": 0,
            "num": 8,
            "name": new GameText("Carrying_Capacity_低"),
            "hint": new GameText("Each_item_type_has_a_max_amount_you_can_carry_in_a_single_inventory_slot._Use_Carry_Capacity_Bags_crafted_at_the_Anvil_to_increase_these_maximum_amounts!_@_These_Max_Capacities_character_specific,_which_means_new_characters_you_make_will_start_with_low_carry_capacities!")
        }),
        new HintBase(9, <HintModel>{
            "world": 0,
            "num": 9,
            "name": new GameText("Hit_Chance_住"),
            "hint": new GameText("Increase_hit_chance_by_getting_Accuracy._WARRIORS_need_WIS,_ARCHERS_need_STR,_and_MAGES_need_AGI._Oh,_and_the_secret_4th_class_uses_LUK.")
        }),
        new HintBase(10, <HintModel>{
            "world": 0,
            "num": 10,
            "name": new GameText("Attack_Moves_佐"),
            "hint": new GameText("Your_character_will_use_them_while_you're_offline,_so_you_should_upgrade_them_even_if_you_don't_play_actively_as_they_boost_AFK_gains,_but_only_if_they_are_assigned_to_your_attack_bar!")
        }),
        new HintBase(11, <HintModel>{
            "world": 0,
            "num": 11,
            "name": new GameText("Mining_佑"),
            "hint": new GameText("Mining_Efficiency_is_increased_with_Mining_Power_(from_Pickaxe),_as_well_as_your_STR_stat_and_mining_level._@_Ores_require_a_certain_Efficiency_to_be_mined,_and_you_get_BONUS_ORES_if_you_have_a_really_high_Eff!")
        }),
        new HintBase(12, <HintModel>{
            "world": 0,
            "num": 12,
            "name": new GameText("Smithing_体"),
            "hint": new GameText("Find_and_use_recipes_to_unlock_new_items_to_craft,_and_unlock_entire_new_tabs_of_items_by_crafting_the_Tab_Expansion_items!_@_The_Production_tab_is_separate_for_each_character._You_gain_1_Point_for_upgrades_per_smithing_level._@_The_Production_Capacity_is_mainly_based_off_of_your_Material_carry_cap,_which_is_one_of_the_capacities_you_can_increase_with_Carry_Capacity_bags.")
        }),
        new HintBase(13, <HintModel>{
            "world": 0,
            "num": 13,
            "name": new GameText("Choppin_何"),
            "hint": new GameText("Choppin_works_exactly_like_mining,_except_Efficiency_is_boosted_by_WIS_stat._@_Trees_also_drop_leaves_from_the_minigame_based_on_which_world_it's_in.")
        }),
        new HintBase(14, <HintModel>{
            "world": 0,
            "num": 14,
            "name": new GameText("Colosseums_余"),
            "hint": new GameText("Defeat_all_monsters_to_progress_to_the_next_Round!_@_Pressing_'Next_Round'_will_progress_to_the_next_round_immediately,_and_increase_your_Score_Multiplier_too!_However,_the_more_enemies_there_are_on_the_screen,_the_faster_your_multiplier_will_decrease!_@_At_the_end_of_your_run,_you_are_rewarded_based_off_your_total_Score.")
        }),
        new HintBase(15, <HintModel>{
            "world": 0,
            "num": 15,
            "name": new GameText("Defence_作"),
            "hint": new GameText("Blocks_a_%_of_all_incoming_damage._This_%_is_based_on_how_big_your_DEF_is_compared_to_the_monster's_attack._@_If_your_DEF_is_much_higher_than_monster's_attack,_you_will_get_0_damage!_@_This_stat_is_VERY_necessary_for_'Survivability',_something_you_need_for_AFK_gains!")
        }),
        new HintBase(16, <HintModel>{
            "world": 0,
            "num": 16,
            "name": new GameText("Special_Talents_你"),
            "hint": new GameText("Unlocked_using_Star_Talent_books._Find_these_books_from_certain_quests,_bosses,_secret_areas,_tasks,_and_other_thingymabobbers..._you_get_what_I'm_sayin'_lol._@_You_get_1_special_talent_point_every_time_you_level_up,_both_from_monsters_or_in_Skills.")
        }),
        new HintBase(17, <HintModel>{
            "world": 0,
            "num": 17,
            "name": new GameText("Upgrade_Stones_佣"),
            "hint": new GameText("Drag_onto_an_equipment_to_boost_it's_stats,_as_long_as_the_Equip_has_available_Upgrade_Slots_left._@_If_a_stone_says_Random_Stat,_that_means_it_could_give_either_STR,_AGI,_WIS,_or_LUK._@_Most_Stones_only_use_up_a_Slot_if_it_succeeds,_but_not_all!")
        }),
        new HintBase(18, <HintModel>{
            "world": 0,
            "num": 18,
            "name": new GameText("Cards_佩"),
            "hint": new GameText("Monsters_and_resources_sometimes_drop_cards!_@_Your_card_collection_is_shared_by_all_your_characters,_and_you_can_equip_different_combinations_of_cards_onto_each_character!_@_Collect_enough_of_the_same_card,_and_it_will_Level_Up!_It's_bonus_will_go_up,_and_it'll_get_a_shiny_new_border!")
        }),
        new HintBase(19, <HintModel>{
            "world": 0,
            "num": 19,
            "name": new GameText("Tasks_佳"),
            "hint": new GameText("Talk_to_each_world's_Taskmaster_to_unlock_new_task_sets!_@_Everything_you_do_with_tasks_is_shared_between_all_your_characters,_no_need_to_switch!_@_IMPORTANT:_Recipes_and_gems_from_Unlocks_are_added_AUTOMATICALLY_to_your_anvil_and_account!")
        }),
        new HintBase(20, <HintModel>{
            "world": 0,
            "num": 20,
            "name": new GameText("Crystal_Monsters_使"),
            "hint": new GameText("While_actively_fighting_monsters,_there_is_a_rare_chance_for_a_Crystal_Monster_to_appear!_@_These_monsters_have_extremely_valuable_drop_tables,_and_extra_special_cards!_@_Tough_lads_tho,_they'll_smack_you_sideways_if_you're_not_prepared!")
        }),
        new HintBase(21, <HintModel>{
            "world": 0,
            "num": 21,
            "name": new GameText("Golden_Food_例"),
            "hint": new GameText("The_more_golden_food_you_have_within_a_stack,_the_bigger_the_bonus_you'll_get_from_it._The_increase_in_this_bonus_per_amount_is_not_linear,_so_each_time_the_stack_gets_bigger_the_bonus_will_get_bigger_by_less.")
        }),
        new HintBase(22, <HintModel>{
            "world": 0,
            "num": 22,
            "name": new GameText("Account_Items_供"),
            "hint": new GameText("Hold_down_on_these_items_to_add_them_to_your_account!_@_Items_like_Boss_Keys,_Tickets,_and_Gems,_are_shared_between_ALL_your_characters._@_Use_these_items_immediately,_there_is_no_reason_to_hold_onto_them_in_your_inventory!_Doesn't_matter_what_character_you_use_them_on_either!")
        }),
        new HintBase(23, <HintModel>{
            "world": 0,
            "num": 23,
            "name": new GameText("Stamps_依"),
            "hint": new GameText("Talk_to_Mr._Pigibank_to_access_your_stamp_collection._@_All_stamps,_and_their_upgrades,_are_shared_between_all_your_characters._@_If_your_level_is_low_compared_to_the_bonus_a_stamp_gives,_you'll_get_an_UNDERLEVELED_warning._This_feature_just_prevents_stamps_from_being_OP_to_new_characters_you_make!")
        }),
        new HintBase(24, <HintModel>{
            "world": 0,
            "num": 24,
            "name": new GameText("Star_Signs_侦"),
            "hint": new GameText("Spend_points_to_unlock_new_Star_Signs,_which_can_be_equipped_by_all_your_characters!_@_Earn_points_by_completing_Constellations._You_can_find_dozens_all_across_the_game,_but_only_if_you_look_carefully!_@_Haven't_found_any_constellations,_and_wondering_what_they_look_like?_Go_to_the_Treetops_map,_and_look_at_the_bottom_right_branch!")
        }),
        new HintBase(25, <HintModel>{
            "world": 0,
            "num": 25,
            "name": new GameText("Guilds_侧"),
            "hint": new GameText("Earn_Guild_Points(GP)_by_completing_tasks_in_the_GP_tab._@_Guild_leaders,_indicated_by_the_King_and_Crown_role_icons,_spend_everyone's_GP_on_bonuses!_@_These_bonuses_apply_to_all_guild_members._@_Every_week_you_get_2_Guild_Giftboxes_(or_more_with_the_bonus)_They_are_automatically_put_into_your_Storage_Chest._@_You_also_get_10_GP_for_logging_in_each_day.")
        }),
        new HintBase(26, <HintModel>{
            "world": 1,
            "num": 0,
            "name": new GameText("Yum_Yum_Desert_侵"),
            "hint": new GameText("You_made_it_to_world_2!_All_your_characters_now_have_access_to_this_world._@_You'll_probably_need_to_keep_some_characters_in_world_1,_since_lots_of_things_in_world_2_require_resources_from_world_1._@_There_are_two_secret_minibosses_somewhere_out_in_the_desert!")
        }),
        new HintBase(27, <HintModel>{
            "world": 1,
            "num": 1,
            "name": new GameText("Weekly_Battles_兴"),
            "hint": new GameText("Take_turns_with_each_character_fighting_a_boss,_earning_trophies_for_each_difficulty_defeated._@_Trophies_are_permanent,_and_wont_expire._@_Everyone_fights_the_same_boss,_with_the_same_choices,_so_you_can_share_strategies!_@_Different_UI_can_be_equipped_to_all_characters.")
        }),
        new HintBase(28, <HintModel>{
            "world": 1,
            "num": 2,
            "name": new GameText("Post_Office_便"),
            "hint": new GameText("Items_in_your_Storage_Chest_count_toward_completing_orders,_so_you_don't_have_to_carry_the_items_in_your_inventory!_@_ONLY_completed_orders_are_reset_every_24_hours._@_Each_character_has_their_own_set_of_Box_upgrades._So_yea,_when_you_complete_an_order,_all_characters_get_Box_Points_to_spend_on_upgrades._@_You'll_get_extra_Box_Points_at_delivery_streaks_of_5,_10,_15,_etc._@_Silver_and_Gold_pens_aren't_available_yet..._or_are_they??")
        }),
        new HintBase(29, <HintModel>{
            "world": 1,
            "num": 3,
            "name": new GameText("Obols_俄"),
            "hint": new GameText("Obols_are_rare_items_that_give_bonuses_similar_to_how_Equipment_gives_Bonuses._@_Your_obol_inventory_is_shared_between_all_players,_just_like_items_in_the_Storage_Chest._@_IMPORTANT:_The_'family'_tab_Lv._Requirements_count_your_COMBINED_family_class_level._So_if_you_have_a_lv.24_and_a_lv.26,_you_would_unlock_the_lv.50_Family_Obol_slot!")
        }),
        new HintBase(30, <HintModel>{
            "world": 1,
            "num": 4,
            "name": new GameText("Fishing_俗"),
            "hint": new GameText("Every_time_you_catch_a_fish,_it_will_bonk_you_on_the_head,_dealing_damage._Part_of_the_fishing_skill_is_having_the_defence_and_HP_to_survive_these_bonks._@_Each_different_fishing_spot_gives_a_hidden_Depth_bonus._Look_at_your_AFK_Gains_and_move_between_different_fishing_spots_to_find_the_one_that_gives_you_the_Depth_Bonus_that_you_want._@_Accessories_are_shared_between_all_characters.")
        }),
        new HintBase(31, <HintModel>{
            "world": 1,
            "num": 5,
            "name": new GameText("Alchemy_1_保"),
            "hint": new GameText("In_the_BREWING_TAB,_you_assign_players_to_cauldrons_to_fill_up_the_big_bar._@_Once_filled,_you_can_empty_it_to_unlock_New_Bubbles,_or_just_upgrade_the_cauldron_itself_@_Most_bubbles_are_passive,_so_you_always_get_their_bonus._The_large_bubbles_are_Active,_and_must_be_equipped_onto_a_character_to_get_the_bonus.")
        }),
        new HintBase(32, <HintModel>{
            "world": 1,
            "num": 6,
            "name": new GameText("Alchemy_2_保"),
            "hint": new GameText("In_the_LIQUID_TAB,_you_have_cauldrons_that_gain_liquid_over_time._@_Assigning_a_player_will_speed_up_liquid_gain,_and_gives_your_character_2X_EXP_compared_to_bubble_cauldrons._@_Liquids_will_stop_generating_when_you_fill_up_a_single_bar,_so_remember_to_spend_liquid_often!_@_The_VIALS_TAB_is_a_collection_of_special_resources!_Whenever_you_find_a_new_resource,_drop_it_on_top_of_the_cauldron,_and_it_has_a_chance_to_be_added!_Vials_can_be_upgraded,_just_tap_them!")
        }),
        new HintBase(33, <HintModel>{
            "world": 1,
            "num": 7,
            "name": new GameText("Catching_信"),
            "hint": new GameText("Attacking_a_Bug_Nest_will_spawn_a_swarm_of_bugs._@_The_more_damage_you_do_to_the_nest,_the_higher_your_'Destruction'_Bonus_will_be._@_Destruction_Bonus_is_the_number_shown_next_to_the_bar._This_bonus_increases_the_amount_of_bugs_you_get_while_catching!_@_The_bugs_will_rebuild_their_nest_every_24_hours,_but_don't_worry,_you_can_AFK_on_a_swarm_of_bugs_for_longer_and_get_full_rewards.")
        }),
        new HintBase(34, <HintModel>{
            "world": 1,
            "num": 8,
            "name": new GameText("Achievements_俱"),
            "hint": new GameText("Achievement_progress_and_rewards_are_shared_between_all_of_your_characters._@_Some_rewards_require_you_to_play_through_the_Steam_version_of_the_game_to_receive_them.")
        }),
        new HintBase(35, <HintModel>{
            "world": 1,
            "num": 9,
            "name": new GameText("Skill_Prowess_俩"),
            "hint": new GameText("Ever_notice_how_the_Green_bar_gets_replaced_with_an_Orange_bar_in_the_AFK_Info_for_skills?_Well,_this_happens_once_you_get_100%_resource_chance._@_Every_time_you_fill_this_bar,_more_resources_drop_per_stack!_So_instead_of_a_drop_being_1_resource,_it'll_be_2,_then_3,_then_4!_@_NOW_THEN,_'Skill_Prowess'_is_the_bonus_that_makes_it_EASIER_to_fill_up_this_orange_bar!_The_higher_your_Prowess_for_a_skill,_the_less_Efficiency_you'll_need_to_fill_the_orange_bar,_and_the_more_resources_you'll_get!")
        }),
        new HintBase(36, <HintModel>{
            "world": 1,
            "num": 10,
            "name": new GameText("Cross_Platform_Play_兵"),
            "hint": new GameText("You_can_play_from_PC_and_Mobile_with_your_account,_as_long_as_you_sign_in_with_the_same_email!_Android,_iOS,_Steam,_they_all_work!")
        }),
        new HintBase(37, <HintModel>{
            "world": 1,
            "num": 11,
            "name": new GameText("Blah"),
            "hint": new GameText("Blah_Blah")
        }),
        new HintBase(38, <HintModel>{
            "world": 2,
            "num": 0,
            "name": new GameText("Frostbite_Tundra_修"),
            "hint": new GameText("You_made_it_to_world_3!_This_world_is_all_about_building_things,_as_well_as_automation._@_Tower_defence,_shrines,_and_critter_traps_are_new_mechanics_featuring_'placeable'_structures._@_The_3d_printer_and_refinery_systems_help_automate_resource_collection,_so_your_characters_can_go_do_more_important_things!")
        }),
        new HintBase(39, <HintModel>{
            "world": 2,
            "num": 1,
            "name": new GameText("Refinery_俱"),
            "hint": new GameText("Whenever_a_'cycle'_finishes,_every_slot_that_you_have_turned_'ON'_will_produce_'power',_so_long_as_you_have_the_required_materials._@_When_you_press_'Refine',_you_get_Refinery_Salts_based_on_how_much_'Power'_you_have._@_If_you_refine_at_Max_Power,_that_slot_will_level_up,_which_increases_the_cost_each_cycle_and_the_power_each_cycle.")
        }),
        new HintBase(40, <HintModel>{
            "world": 2,
            "num": 2,
            "name": new GameText("Prayers_倍"),
            "hint": new GameText("Double_click_on_prayers_to_activate_them,_giving_you_their_bonuses_and_curses._@_The_number_of_prayers_you_can_activate_at_the_same_time_is_based_on_the_highest_level_Wizard_Class_you_have._@_Unlock_NEW_prayers_by_reaching_certain_waves_in_Worship.")
        }),
        new HintBase(41, <HintModel>{
            "world": 2,
            "num": 3,
            "name": new GameText("Filler"),
            "hint": new GameText("Blah_Blah")
        }),
        new HintBase(42, <HintModel>{
            "world": 2,
            "num": 4,
            "name": new GameText("Trapping_倒"),
            "hint": new GameText("Place_traps_on_platforms_with_critters_to_catch_them._@_Go_talk_to_the_'Lord_of_the_Hunt'_NPC_to_unlock_more_Critter_types_to_catch._@_Craft_and_equip_better_box_trap_sets_to_have_more_options_when_placing_traps.")
        }),
        new HintBase(43, <HintModel>{
            "world": 2,
            "num": 5,
            "name": new GameText("Worship_候"),
            "hint": new GameText("Once_you_have_a_Skull_Tool_equipped,_you_will_automatically_gain_'Worship_Charge'_over_time._@_Spend_charge_to_play_Tower_Defence,_and_get_rewards_based_on_how_many_waves_you_beat!_@_Or,_you_can_spend_charge_to_skip_straight_to_the_rewards,_based_on_your_Wave_Hiscore_from_earlier._@_Wizard_Defenders,_WHICH_YOU_NEED,_are_unlocked_in_Construction!")
        }),
        new HintBase(44, <HintModel>{
            "world": 2,
            "num": 6,
            "name": new GameText("Construction_-_Building_借"),
            "hint": new GameText("There_are_2_phases_to_building._First,_you_need_to_'Build'_using_Build_Rate_from_Cogs,_then_you_need_to_'Upgrade'_using_resources._@_The_top_row_contains_Utilities,_like_the_3D_Printer_and_Talent_Book_Library._@_The_middle_row_contains_Wizard_Defenders._YOU_NEED_THESE_FOR_WORSHIP._@_The_bottom_row_contains_Shrines,_which_you_can_place_anywhere_in_the_game_for_bonuses.")
        }),
        new HintBase(45, <HintModel>{
            "world": 2,
            "num": 7,
            "name": new GameText("Construction_-_Cogs_倦"),
            "hint": new GameText("In_order_to_boost_your_'Build_Rate',_you_need_to_place_your_characters_and_cogs_on_the_Cog_Board._@_You_can_unlock_new_slots_on_the_Cog_Board_by_placing_flags._@_Create_brand_new_Cogs_by_placing_characters_in_the_'Cog_Shelf'._Open_the_Cog_Shelf_with_the_top_left_button._@_When_you_make_a_new_Cog,_it's_stats_are_based_on_the_highest_construction_level_you_have_in_your_account._The_higher_your_best_Construction_player,_the_better_cog_stats_you'll_get!")
        }),
        new HintBase(46, <HintModel>{
            "world": 2,
            "num": 8,
            "name": new GameText("Tower_Defence_-_Colours_债"),
            "hint": new GameText("Pay_attention_to_a_monster's_colour!_@_Grey_monsters_are_normal._@_Green_monsters_heal_continuously_when_below_50%_HP._@_Red_monsters_apply_a_healing_buff_to_nearby_monsters_when_killed._@_Blue_monsters_go_invincible_for_a_short_time_after_taking_5_hits._@_Orange_mobs_explode_on_death,_stunning_all_nearby_towers_for_a_while._@_Purple_monsters_teleport_forward_every_time_they_are_hit.")
        }),
        new HintBase(47, <HintModel>{
            "world": 2,
            "num": 9,
            "name": new GameText("3D_Printer_值"),
            "hint": new GameText("Using_the_Star_Talent_in_Page_2_of_your_Star_Tab,_you_can_add_samples_to_the_Printer!_@_The_Quantity_of_the_sample_is_always_a_%_of_your_current_AFK_gains._@_Every_hour,_the_printer_will_AUTOMATICALLY_add_all_printed_materials_to_your_Storage_chest!_Also,_it_works_while_you're_offline,_all_day_every_day!")
        }),
        new HintBase(48, <HintModel>{
            "world": 2,
            "num": 10,
            "name": new GameText("Shrines_其"),
            "hint": new GameText("Place_shrines_on_any_map._All_players_on_that_map_will_get_its_bonus!_@_Level_up_shrines_by_claiming_AFK_time_while_on_the_Shrine's_map._@_IMPORTANT:_If_you_move_the_shrine,_it_will_LOSE_ALL_EXP_TO_NEXT_LEVEL._@_The_shrine_will_not_level_down_though,_don't_worry!_@_Also,_shoutout_to_you_for_actually_reading_these_hints!")
        }),
        new HintBase(49, <HintModel>{
            "world": 2,
            "num": 11,
            "name": new GameText("Multikill_Rate_倾"),
            "hint": new GameText("If_you_do_2x_more_damage_than_the_max_hp_of_a_monster,_you'll_start_Multikilling_them,_giving_you_EXTRA_materials!_@_The_more_damage_you_do,_the_higher_your_Multikill_Tier_will_be_(shown_as_a_Purple_Bar_in_the_AFK_menu),_and_the_higher_your_Multikill_bonus_will_be!_@_FOR_EXAMPLE:_If_a_monster_has_1000_HP,_and_you_deal_8000_dmg_per_hit,_you'd_be_in_Tier_3._If_your_multikill_rate_was_{50%,_you'd_have_{150%_multikill,_which_means_you_get_{150%_MORE_materials_from_the_monster!")
        }),
        new HintBase(50, <HintModel>{
            "world": 2,
            "num": 12,
            "name": new GameText("Giant_Monsters_假"),
            "hint": new GameText("These_absolute_units_drop_250x_as_much_stuff_as_normal_monsters._@_Giant_Monster_Spawn_chance_goes_DOWN_every_time_you_kill_one._This_resets_every_week!_@_You_can_see_the_exact_chance_for_one_to_spawn_in_your_player_stats_window!")
        }),
        new HintBase(51, <HintModel>{
            "world": 2,
            "num": 13,
            "name": new GameText("Blah"),
            "hint": new GameText("Blah_Blah")
        }),
        new HintBase(52, <HintModel>{
            "world": 3,
            "num": 0,
            "name": new GameText("Hyperion_Nebula_偏"),
            "hint": new GameText("You_made_it_to_world_4!_This_world_puts_the_IDLE_back_in_IdleOn,_and_features_3_skills_dedicated_to_idle_gameplay._@_Mob_Breeding_and_cooking_both_require_minimal_input_while_continuing_for_days_inbetween_play_sessions!_@_Even_better,_the_new_LAB_system_allows_you_to_'deactivate'_your_players_for_massive_bonuses,_allow_you_to_focus_on_a_few_characters_instead_of_all_of_them!")
        }),
        new HintBase(53, <HintModel>{
            "world": 3,
            "num": 1,
            "name": new GameText("Cooking_做"),
            "hint": new GameText("Unlock_new_recipes_by_selecting_spices_found_from_Mob_Foraging._@_After_discovering_a_recipe,_you_can_cook_it._@_Spend_these_cooked_meals_at_the_Menu_Diner,_or_to_level_up_Mob_Upgrades._@_Remember_to_upgrade_your_kitchens_using_spices!")
        }),
        new HintBase(54, <HintModel>{
            "world": 3,
            "num": 2,
            "name": new GameText("Menu_Diner_停"),
            "hint": new GameText("Each_meal_time_comes_with_its_own_permanent_bonus._@_This_permanent_bonus_is_active_all_the_time,_on_all_characters._@_Boost_these_bonuses_by_leveling_them_up.")
        }),
        new HintBase(55, <HintModel>{
            "world": 3,
            "num": 3,
            "name": new GameText("Mobs_-_Hatching_健"),
            "hint": new GameText("Use_eggs,_which_refill_over_time,_to_breed_Mobs._@_Mob_Power,_the_number_below_the_Mob,_is_mainly_based_on_your_Breeding_Lv._It_affects_its_Damage,_HP,_and_Forage_Spd._@_Upgrades_in_the_'Upgrade'_tab_are_100%_necessary_in_order_to_unlock_vital_multipliers_to_your_'New_Mob_Chance'.")
        }),
        new HintBase(56, <HintModel>{
            "world": 3,
            "num": 4,
            "name": new GameText("Mobs_-_Teams_健"),
            "hint": new GameText("The_Fenceyard_is_for_Breedability_and_Shiny_Mobs._You'll_know_what_these_are_later._@_Only_'Forage_Type'_Mobs,_shown_in_Green_Squares_like_the_Squirrel,_will_add_to_your_Foraging_speed._@_Unlock_the_other_4_Fighting_Slots_in_the_Arena,_unlocked_at_Lv.8_Breeding")
        }),
        new HintBase(57, <HintModel>{
            "world": 3,
            "num": 5,
            "name": new GameText("DNA_Splicing_偷"),
            "hint": new GameText("The_1st_Mob_Multiplier_is_DNA_upgrading._@_You_get_DNA_by_'splicing'_AFK_gains._@_YOU_MUST_HAVE_A_DNA_GUN_TOOL_EQUIPPED_TO_SPLICE._You_can_buy_your_1st_gun_from_the_town_shop._@_The_amount_of_DNA_from_splicing_is_based_on_the_number_of_kills_you_got_while_AFK.")
        }),
        new HintBase(58, <HintModel>{
            "world": 3,
            "num": 6,
            "name": new GameText("LAB_-_Mainframe_偿"),
            "hint": new GameText("Upload_players_to_Activate_them._Then,_'connect_the_dots'_between_your_active_players_and_bonuses!_@_Uploaded_players_must_remain_in_their_tubes_to_stay_active._This_way,_you_can_ignore_them_fully_and_focus_on_your_other_characters!_@_Line_Width_goes_up_by_2_pixels_per_Lab_Skill_Lv.")
        }),
        new HintBase(59, <HintModel>{
            "world": 3,
            "num": 7,
            "name": new GameText("LAB_-_Console_偿"),
            "hint": new GameText("Acquire_Console_Chips_from_the_Chip_Repository,_which_is_unlocked_by_buying_3_Processor_Chips_from_the_town_shop._@_You_do_NOT_need_to_have_a_character_uploaded_for_their_console_chips_to_work.")
        }),
        new HintBase(60, <HintModel>{
            "world": 3,
            "num": 8,
            "name": new GameText("Speedrun_Clock"),
            "hint": new GameText("Filler")
        }),
        new HintBase(61, <HintModel>{
            "world": 3,
            "num": 9,
            "name": new GameText("Endless_Rift"),
            "hint": new GameText("Filler")
        })    
]
}
