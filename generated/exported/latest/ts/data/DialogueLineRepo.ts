import { DialogueLineModel } from '../model/dialogueLineModel';
import { GameText } from '../model/gameText';

export class DialogueLineBase { constructor(public index: number, public data: DialogueLineModel) { } }



export const initDialogueLineRepo = () => {
    return [    
        new DialogueLineBase(0, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "troll_boss_openers",
            "index": 0,
            "text": new GameText("Oh_hi_again_cutie..._how_you_doing?")
        }),
        new DialogueLineBase(1, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "troll_boss_openers",
            "index": 1,
            "text": new GameText("Heyyyyy..._so_uhm,_yea..._about_that...")
        }),
        new DialogueLineBase(2, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "troll_boss_openers",
            "index": 2,
            "text": new GameText("Oh,_it's_you..._huh....")
        }),
        new DialogueLineBase(3, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "troll_boss_openers",
            "index": 3,
            "text": new GameText("Well_well_well_look_who_came_back!_I_knew_you_couldn't_resist_me!")
        }),
        new DialogueLineBase(4, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "troll_boss_openers",
            "index": 4,
            "text": new GameText("Great_timing!_I_just_finished_work,_I_dropped_351_new_players_off_at_world_1_#")
        }),
        new DialogueLineBase(5, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "troll_boss_openers",
            "index": 5,
            "text": new GameText("My_my..._you_look_just_as_handsome_as_the_day_we_first_met!")
        }),
        new DialogueLineBase(6, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "troll_boss_openers",
            "index": 6,
            "text": new GameText("Ew,_the_noob_is_back_|_@_Haha_just_kidding_you're_still_a_cutie.")
        }),
        new DialogueLineBase(7, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "troll_boss_openers",
            "index": 7,
            "text": new GameText("Oh_how_long_I've_been_waiting_for_you_to_return...")
        }),
        new DialogueLineBase(8, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "troll_boss_openers",
            "index": 8,
            "text": new GameText("Aha!_I_knew_you_wouldn't_forget_about_me!")
        }),
        new DialogueLineBase(9, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "troll_boss_openers",
            "index": 9,
            "text": new GameText("I_knew_what_we_had_between_us_was_special,_I'm_glad_you_felt_the_same_way...")
        }),
        new DialogueLineBase(10, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "troll_minigames",
            "index": 0,
            "text": new GameText("Kill_all_monsters_in_under_25_seconds!_Tick_tock,_times_running_out!!")
        }),
        new DialogueLineBase(11, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "troll_minigames",
            "index": 1,
            "text": new GameText("Defeat_10_monsters_without_hurting_a_green_mushroom!")
        }),
        new DialogueLineBase(12, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "troll_minigames",
            "index": 2,
            "text": new GameText("Yahtzee!!!!_You_need_a_6,_or_it's_gonna_be_all_over_baby!")
        }),
        new DialogueLineBase(13, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "troll_minigames",
            "index": 3,
            "text": new GameText("Oh_no,_the_energy_orbs_are_coming!_Hehehe_don't_get_zapped!")
        }),
        new DialogueLineBase(14, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "troll_minigames",
            "index": 4,
            "text": new GameText("I'm_gonna_close_my_eyes_and_count_to_10._You_better_be_climbing_when_I_open_them!")
        }),
        new DialogueLineBase(15, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "troll_minigames",
            "index": 5,
            "text": new GameText("Defeat_5_monsters_within_20_seconds!_Yeah_yeah_move_them_feet!!")
        }),
        new DialogueLineBase(16, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "troll_minigames",
            "index": 6,
            "text": new GameText("Ok_uhhmm..._how_about_a_classic_coin_flip?_Look_right_for_heads,_look_left_for_tails!")
        }),
        new DialogueLineBase(17, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "troll_minigames",
            "index": 7,
            "text": new GameText("Hmmm..._now_kill_the_monster_closest_to_the_middle_of_the_screen!")
        }),
        new DialogueLineBase(18, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "troll_minigames",
            "index": 8,
            "text": new GameText("'Yawn'..._Uh,_do_100_lines_of_damage_before_I_get_bored_and_self_heal!")
        }),
        new DialogueLineBase(19, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "troll_minigames",
            "index": 9,
            "text": new GameText("WHAT?_Who_let_all_these_shrooms_in??!?_Haha_jk_jk_it_was_obviously_me._Ya_got_35_seconds...")
        }),
        new DialogueLineBase(20, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "troll_minigames",
            "index": 10,
            "text": new GameText("I_sure_love_my_soda,_it'd_be_a_real_shame_if_any_were_to_get_spilled..._anyway,_go_kill_that_crab_hehe!")
        }),
        new DialogueLineBase(21, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "troll_dying",
            "index": 0,
            "text": new GameText("Aaaaarrrggghhh...._aauuguauauauauauau..._I'm_ded...._hehehehe")
        }),
        new DialogueLineBase(22, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "troll_dying",
            "index": 1,
            "text": new GameText("OOF_OUCHIE!_I'm_gonna_need_an_ice_pack_for_this_one..._pfft_hahahaha!!")
        }),
        new DialogueLineBase(23, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "troll_dying",
            "index": 2,
            "text": new GameText("Awww_ya_got_me_^_hahaha_\\")
        }),
        new DialogueLineBase(24, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "troll_dying",
            "index": 3,
            "text": new GameText("Oh_jeez,_Lava_ain't_gonna_be_happy_when_I_tell_him_that_you_made_it_this_Far..._erm,_I_mean_dying_noises!!!_Gahh_I'm_dead!!")
        }),
        new DialogueLineBase(25, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "troll_dying",
            "index": 4,
            "text": new GameText("Golly!_You_done_killed_me!_Shucks,_guess_you_get_all_this_loot_now_since_I'm_dead_and_all_that_lol")
        }),
        new DialogueLineBase(26, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "troll_dying",
            "index": 5,
            "text": new GameText("..._@_I'd_congratulate_you_for_killing_me,_but_I_think_Lava_told_me_that_playing_dead_means_not_talking,_so_I_won't_say_anything...")
        }),
        new DialogueLineBase(27, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "troll_dying",
            "index": 6,
            "text": new GameText("Oh_no_I'm_dead_etc_etc_yada_yada..._ugh_when_is_my_shift_over...")
        }),
        new DialogueLineBase(28, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "troll_dying",
            "index": 7,
            "text": new GameText("Oof_there_goes_my_HP_bar,_guess_you_finally_vanquished_IdleOn's_'FINAL'_Boss...._tehehehe")
        }),
        new DialogueLineBase(29, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "troll_dying",
            "index": 8,
            "text": new GameText("Wow_what_a_fight!_Here,_you_deserve_these_great_items,_after_all_I_am_the_final_boss_and_you_did_kill_me_once_and_for_all_#")
        }),
        new DialogueLineBase(30, <DialogueLineModel>{
            "speaker": "Friendly_Bonus",
            "group": "ActorEvents_116._event_Quests2",
            "index": 0,
            "text": new GameText("Omg_hi!!_I'm_so_flattered_you_want_to_choose_me,_but_you_already_have_this_bonus_type_active!_Delete_that_one_first,_then_you_can_select_me!")
        }),
        new DialogueLineBase(31, <DialogueLineModel>{
            "speaker": "Friendly_Bonus",
            "group": "ActorEvents_116._event_Quests2",
            "index": 1,
            "text": new GameText("I'd_love_to_join_you,_but_you_don't_have_any_open_slots_for_a_new_bonus!")
        }),
        new DialogueLineBase(32, <DialogueLineModel>{
            "speaker": "Friendly_Button",
            "group": "ActorEvents_116._event_Quests2",
            "index": 0,
            "text": new GameText("Yooo!!_That's_dope_you_wanna_send_some_bonuses,_but_you_gotta_click_on_their_name_instead!_Then,_click_the_envelope_button_next_to_the_bonus_you_wanna_send!")
        }),
        new DialogueLineBase(33, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_116._event_PopupButtons",
            "index": 0,
            "text": new GameText("Tap_to_jump,_tap_again_to_SLAM_down_onto_rocks_for_points!")
        }),
        new DialogueLineBase(34, <DialogueLineModel>{
            "speaker": "Mr._Musselini",
            "group": "ActorEvents_116._event_Menu34",
            "index": 0,
            "text": new GameText("Your_AFK_Gains_Rate_here_in_the_Clamworks_is_reduced_to_just_1/5th_of_normal_rate..._and_Clam_HP_will_only_increase_with_your_Worker_Class._@_NOW_STOP_WASTING_TIME_AND_GET_BACK_TO_WORK!")
        }),
        new DialogueLineBase(35, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_116._event_Menutype",
            "index": 0,
            "text": new GameText("..._you?_You_think_YOU'RE_the_chosen_one?_YOU?")
        }),
        new DialogueLineBase(36, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_116._event_Menutype",
            "index": 1,
            "text": new GameText("Yeaahhhh_no.")
        }),
        new DialogueLineBase(37, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_116._event_Menutype",
            "index": 2,
            "text": new GameText("I_don't_care_HOW_many_times_you_click,_you_ain't_it.")
        }),
        new DialogueLineBase(38, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_116._event_Menutype",
            "index": 3,
            "text": new GameText("Give_it_up_lil_bro,_you_could_never_click_enough_to_be_worthy.")
        }),
        new DialogueLineBase(39, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_116._event_Menutype",
            "index": 4,
            "text": new GameText("Wait,_25_CLICKS?_That's..._actually_the_IdleOn_record._Maybe_you_ARE_the_chosen_one...?")
        }),
        new DialogueLineBase(40, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_116._event_Menutype",
            "index": 5,
            "text": new GameText("You're_already_in_world_6,_just_go_get_Windwalker_yourself!_Masterius_will_help_you,_they're_in_the_4th_map_with_the_Baby_Trolls")
        }),
        new DialogueLineBase(41, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_12._customBlock_ArbitraryCode",
            "index": 0,
            "text": new GameText("I_just_reset_your_Event_progress!_Go_collect_50_gifts_again,_and_get_+1_Event_Plays_for_doing_so!")
        }),
        new DialogueLineBase(42, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_12._customBlock_ArbitraryCode",
            "index": 1,
            "text": new GameText("I_just_reset_your_daily_Research_Observation_Attempts!_Good_luck!")
        }),
        new DialogueLineBase(43, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_12._customBlock_ArbitraryCode",
            "index": 2,
            "text": new GameText("You've_already_gotten_enough_rewards_today!")
        }),
        new DialogueLineBase(44, <DialogueLineModel>{
            "speaker": "Inner_Voice",
            "group": "ActorEvents_124._customBlock_MonsterKill",
            "index": 0,
            "text": new GameText("BIG_TIME_W!_LETS_GO!_WE_WIPED_EM!_THEY_DONE_WITH!_LETS_GO_GET_OUR_MASTER_CLASS!")
        }),
        new DialogueLineBase(45, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_124._customBlock_MonsterKill",
            "index": 0,
            "text": new GameText("Whatcha_up_to_gamer?_@_A_quest?_Cool._@_Wait,_HOW_many_kills??_Dude_He's_obviously_pranking_you..._@_...there,_I_edited_your_Savefile._Go_complete_the_quest,_and_I'll_tell_him_to_stop_pranking.")
        }),
        new DialogueLineBase(46, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_124._customBlock_KilledMonsterType",
            "index": 0,
            "text": new GameText("Stop.")
        }),
        new DialogueLineBase(47, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_209.init",
            "index": 0,
            "text": new GameText("Nice..._haha!")
        }),
        new DialogueLineBase(48, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_29._event_TALENTS",
            "index": 0,
            "text": new GameText("That's_all_the_talent_resetting_you_can_do_today!")
        }),
        new DialogueLineBase(49, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_29._event_TALENTS",
            "index": 1,
            "text": new GameText("No_resetting_while_in_Arcanist_Form!")
        }),
        new DialogueLineBase(50, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_29._event_TALENTS",
            "index": 2,
            "text": new GameText("No_resetting_while_in_Tempest_Form!")
        }),
        new DialogueLineBase(51, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_312._event_resetTalPresets",
            "index": 0,
            "text": new GameText("No_changing_talents,_it's_part_of_the_rules.")
        }),
        new DialogueLineBase(52, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_340._event_3",
            "index": 0,
            "text": new GameText("No_no,_there's_still_monsters!_Kill_them_before_you_save....")
        }),
        new DialogueLineBase(53, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_345._customBlock_ActionBlock",
            "index": 0,
            "text": new GameText("You_already_claimed_that_reward!_If_you_want_more_free_stuff,_you're_gonna_have_to_come_back_with_a_different_code!")
        }),
        new DialogueLineBase(54, <DialogueLineModel>{
            "speaker": "Architect_Toucan",
            "group": "ActorEvents_358._event_release",
            "index": 0,
            "text": new GameText("Kreee!!!__Brrzzkk!!_'The_bird_makes_all_sorts_of_excited_noises_after_successfully_restoring_power_to_the_town_portal'")
        }),
        new DialogueLineBase(55, <DialogueLineModel>{
            "speaker": "Architect_Toucan",
            "group": "ActorEvents_358._event_release",
            "index": 1,
            "text": new GameText("Groomkk!_Kreekk!_'The_bird_patiently_waits_for_the_return_of_the_town_gem,_to_allow_you_travel_to_World_5'")
        }),
        new DialogueLineBase(56, <DialogueLineModel>{
            "speaker": "Portale_Peacock",
            "group": "ActorEvents_358._event_release",
            "index": 0,
            "text": new GameText("eeWAAAH!!_eeWAAAH!!_@_'The_bird_ruffles_its_feathers_confidently_after_successfully_restoring_power_to_the_town_portal'")
        }),
        new DialogueLineBase(57, <DialogueLineModel>{
            "speaker": "Portale_Peacock",
            "group": "ActorEvents_358._event_release",
            "index": 1,
            "text": new GameText("Cooououo_coououo..._@_'The_bird_shakes_its_head,_for_unlike_the_other_birds,_it_does_not_accept_IOUs._Come_back_with_the_real_thing.'")
        }),
        new DialogueLineBase(58, <DialogueLineModel>{
            "speaker": "Portale_Peacock",
            "group": "ActorEvents_358._event_release",
            "index": 2,
            "text": new GameText("eeWAAAH!!_eeWAAAH!!_@_'The_bird_ruffles_its_feathers_confidently_after_successfully_restoring_power_to_the_town_portal'")
        }),
        new DialogueLineBase(59, <DialogueLineModel>{
            "speaker": "Portale_Peacock",
            "group": "ActorEvents_358._event_release",
            "index": 3,
            "text": new GameText("eEEee_eEEeee..._@_'The_bird_patiently_waits_for_the_return_of_the_town_gem,_to_allow_you_travel_to_World_6'")
        }),
        new DialogueLineBase(60, <DialogueLineModel>{
            "speaker": "Producer_Pelican",
            "group": "ActorEvents_358._event_release",
            "index": 0,
            "text": new GameText("GRAWK!!_GRAWK!!_@_'The_bird_wiggles_its_giant_beak_with_glee_after_successfully_restoring_power_to_the_town_portal'")
        }),
        new DialogueLineBase(61, <DialogueLineModel>{
            "speaker": "Producer_Pelican",
            "group": "ActorEvents_358._event_release",
            "index": 1,
            "text": new GameText("hrrnk_hrrnk..._@_'The_bird_shakes_its_head,_for_unlike_the_other_birds,_it_does_not_accept_IOUs._Come_back_with_the_real_thing.'")
        }),
        new DialogueLineBase(62, <DialogueLineModel>{
            "speaker": "Producer_Pelican",
            "group": "ActorEvents_358._event_release",
            "index": 2,
            "text": new GameText("GRAWK!!_GRAWK!!_@_'The_bird_wiggles_its_giant_beak_with_glee_after_successfully_restoring_power_to_the_town_portal'")
        }),
        new DialogueLineBase(63, <DialogueLineModel>{
            "speaker": "Producer_Pelican",
            "group": "ActorEvents_358._event_release",
            "index": 3,
            "text": new GameText("gruuhh_gruuhh.._@_'The_bird_patiently_waits_for_the_return_of_the_town_gem,_to_allow_travel_to_World_7'")
        }),
        new DialogueLineBase(64, <DialogueLineModel>{
            "speaker": "Deadeye",
            "group": "ActorEvents_358._event_release",
            "index": 0,
            "text": new GameText("*blink*_@__You_can..._get_boss_keys_by_defeating_these_monsters..._@_*blink*_@__one_in..._15000_chance..._or_something,_check_your_codex..._@_*blink*")
        }),
        new DialogueLineBase(65, <DialogueLineModel>{
            "speaker": "Keymaster",
            "group": "ActorEvents_358._event_release",
            "index": 0,
            "text": new GameText("If_you_have_any_Idle_Skilling_codes,_please_say_them_out_loud._Or_type_them_out_quiet,_since_you_have_no_mouth._@_You_get_the_codes_from_playing_Idle_Skilling_on_Steam._@_..._and_no,_I_won't_give_you_my_key,_not_in_this_game_at_least...")
        }),
        new DialogueLineBase(66, <DialogueLineModel>{
            "speaker": "Anniversary_Cake",
            "group": "ActorEvents_358._event_release",
            "index": 0,
            "text": new GameText("IdleOn_turned_4_years_old_on_Steam,_being_launched_on_April_2nd_2021!_To_celebrate,_all_monsters_drop_Anniversary_Boxes,_and_collecting_all_50_every_day_gives_you_a_prize_ticket!_Thank_you_to_everyone_for_playing_IdleOn_over_the_years!")
        }),
        new DialogueLineBase(67, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_38._event_InvItem4custom",
            "index": 0,
            "text": new GameText("No_resetting_until_you_reach_World_6,_that's_the_rules.")
        }),
        new DialogueLineBase(68, <DialogueLineModel>{
            "speaker": "SYSTEM",
            "group": "ActorEvents_38._event_InvItem4custom",
            "index": 0,
            "text": new GameText("You've_been_caught_cheating._You_are_no_longer_able_to_gain_free_gems._If_you_are_found_cheating_again,_your_account_will_be_disabled.")
        }),
        new DialogueLineBase(69, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_38._event_InvItem6custom",
            "index": 0,
            "text": new GameText("No_resetting,_it's_part_of_the_rules.")
        }),
        new DialogueLineBase(70, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_38._event_InvItem6custom",
            "index": 1,
            "text": new GameText("No_no,_not_during_Happy_Hour!_Please_try_using_these_again_outside_of_the_dungeon_when_Happy_Hour_is_over!")
        }),
        new DialogueLineBase(71, <DialogueLineModel>{
            "speaker": "Wish",
            "group": "ActorEvents_38._event_InvItem6custom",
            "index": 0,
            "text": new GameText("I_already_came_true,_what_more_could_you_wish_for?")
        }),
        new DialogueLineBase(72, <DialogueLineModel>{
            "speaker": "Wish",
            "group": "ActorEvents_38._event_InvItem6custom",
            "index": 1,
            "text": new GameText("YOU_DID_IT!_YOU_REALLY_DID_IT,_I_CAME_TRUEEEE!!!_Go_check_your_inventory,_I'm_a_Top_0.1%_Nametag_now!")
        }),
        new DialogueLineBase(73, <DialogueLineModel>{
            "speaker": "Cavernous_Echoes",
            "group": "ActorEvents_38._event_InvItem6custom",
            "index": 0,
            "text": new GameText("OooOOooo!_@_That's_enoooOoough_lanterns_for_you_today!_@_You_can_use_more_tomorooOoow!")
        }),
        new DialogueLineBase(74, <DialogueLineModel>{
            "speaker": "Skeleton_Key",
            "group": "ActorEvents_38._event_InvItem6custom",
            "index": 0,
            "text": new GameText("You_got_a_Prisma_Bubble_fragment!_Check_it_in_Alchemy,_remember_you_need_10_for_a_full_Prisma!")
        }),
        new DialogueLineBase(75, <DialogueLineModel>{
            "speaker": "Skeleton_Key",
            "group": "ActorEvents_38._event_InvItem6custom",
            "index": 1,
            "text": new GameText("You_got_a_Cosmic_Ball!_Check_it_in_Arcade_Shop,_use_them_to_double_the_bonus_of_any_LV._100_upgrade!")
        }),
        new DialogueLineBase(76, <DialogueLineModel>{
            "speaker": "Secret_Map",
            "group": "ActorEvents_38._event_InvItem6custom",
            "index": 0,
            "text": new GameText("Wow_you're_uh..._you're_on_the_wrong_world_entirely._Try_a_different_world.")
        }),
        new DialogueLineBase(77, <DialogueLineModel>{
            "speaker": "Secret_Map",
            "group": "ActorEvents_38._event_InvItem6custom",
            "index": 1,
            "text": new GameText("Move_to_the_left...")
        }),
        new DialogueLineBase(78, <DialogueLineModel>{
            "speaker": "Secret_Map",
            "group": "ActorEvents_38._event_InvItem6custom",
            "index": 2,
            "text": new GameText("Move_to_the_right...")
        }),
        new DialogueLineBase(79, <DialogueLineModel>{
            "speaker": "Secret_Map",
            "group": "ActorEvents_38._event_InvItem6custom",
            "index": 3,
            "text": new GameText("Move_up...")
        }),
        new DialogueLineBase(80, <DialogueLineModel>{
            "speaker": "Secret_Map",
            "group": "ActorEvents_38._event_InvItem6custom",
            "index": 4,
            "text": new GameText("Move_to_the_right...")
        }),
        new DialogueLineBase(81, <DialogueLineModel>{
            "speaker": "Secret_Map",
            "group": "ActorEvents_38._event_InvItem6custom",
            "index": 5,
            "text": new GameText("Move_to_the_left...")
        }),
        new DialogueLineBase(82, <DialogueLineModel>{
            "speaker": "Secret_Map",
            "group": "ActorEvents_38._event_InvItem6custom",
            "index": 6,
            "text": new GameText("Where_even_are_you_right_now...??_I_can't_help_you_from_'here',_wherever_here_is.")
        }),
        new DialogueLineBase(83, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_38._event_ShopItem",
            "index": 0,
            "text": new GameText("You_need_to_drag_the_item_up_here_to_buy")
        }),
        new DialogueLineBase(84, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_38._customEvent_OpenEventBox",
            "index": 0,
            "text": new GameText("Happy_Valenslimes_Day!_If_you_open_500_of_these,_I'll_make_sure_that_500th_box_has_a_CHOCO_NAMETAG")
        }),
        new DialogueLineBase(85, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_38._customEvent_OpenEventBox",
            "index": 1,
            "text": new GameText("Eyyy_thats_500!_Here's_your_nametag,_thanks_for_playing_my_game,_let's_do_this_again_next_event_yea?")
        }),
        new DialogueLineBase(86, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_38._customEvent_OpenEventBox",
            "index": 2,
            "text": new GameText("BOO!_Happy_Halloween!_Open_500_more_Treats,_and_you're_guaranteed_the_new_Purle_Witch_Hat!")
        }),
        new DialogueLineBase(87, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_38._customEvent_OpenEventBox",
            "index": 3,
            "text": new GameText("That's_500_treats_opened!_Here's_your_Witch_Hat!")
        }),
        new DialogueLineBase(88, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_38._customEvent_OpenEventBox2",
            "index": 0,
            "text": new GameText("Happy_5th_Anniversary_Idleoneer!_If_you_open_500_of_these,_I'll_make_sure_the_500th_box_has_a_5TH_ANNIVERSARY_NAME_TAG!")
        }),
        new DialogueLineBase(89, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_38._customEvent_OpenEventBox2",
            "index": 1,
            "text": new GameText("That's_500_boxes_opened!_Here's_your_Nametag,_happy_5th!")
        }),
        new DialogueLineBase(90, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_38._customEvent_OpenEventBox2",
            "index": 2,
            "text": new GameText("Summer_is_here!_If_you_open_500_of_these_coolers,_I'll_make_sure_the_700th_box_has_a_TREASURE_CHEST_NAMETAG!")
        }),
        new DialogueLineBase(91, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_38._customEvent_OpenEventBox2",
            "index": 3,
            "text": new GameText("Crop_harvest_time!_If_you_open_400_of_these_baskets,_I'll_make_sure_the_400th_basket_has_a_SWEET_NAMETAG!")
        }),
        new DialogueLineBase(92, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_38._customEvent_OpenEventBox2",
            "index": 4,
            "text": new GameText("Yep,_that's_400!_Here's_your_nametag,_thanks_for_playing_my_game,_see_you_again_next_event_yea?")
        }),
        new DialogueLineBase(93, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_38._customEvent_OpenEventBox3",
            "index": 0,
            "text": new GameText("Giftmas_is_here!_If_you_open_500_of_these_gifts,_I'll_make_sure_the_500th_gift_has_a_special_Nametag!_No,_not_the_Gingerbread_Nametag_from_Starry_Night_Delight,_it's_a_different_nametag!")
        }),
        new DialogueLineBase(94, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_38._customEvent_OpenEventBox3",
            "index": 1,
            "text": new GameText("That's_500_boxes_opened!_Enjoy_the_Frostyman_Nametag!")
        }),
        new DialogueLineBase(95, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_38._customEvent_OpenEventBox3",
            "index": 2,
            "text": new GameText("It's_Goldrush_season!_If_you_open_500_of_these,_I'll_make_sure_that_500th_coin_has_an_EMERALD_NAMETAG!")
        }),
        new DialogueLineBase(96, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_38._customEvent_OpenEventBox3",
            "index": 3,
            "text": new GameText("Yep,_that's_500!_Here's_your_nametag,_thanks_for_playing_my_game,_let's_run_this_back_again_soon!")
        }),
        new DialogueLineBase(97, <DialogueLineModel>{
            "speaker": "Gobo",
            "group": "ActorEvents_44._customEvent_ItemDroppie",
            "index": 0,
            "text": new GameText("Zz.z.._New..._tome_bonus...?_ZzzZzz...")
        }),
        new DialogueLineBase(98, <DialogueLineModel>{
            "speaker": "Emporium_Grandulyte",
            "group": "ActorEvents_44._customEvent_ItemDroppie",
            "index": 0,
            "text": new GameText("Right_on!_Get_them_gfood_bonuses!")
        }),
        new DialogueLineBase(99, <DialogueLineModel>{
            "speaker": "Coral_Kid",
            "group": "ActorEvents_44._customEvent_ItemDroppie",
            "index": 0,
            "text": new GameText("No_I_dont_want_that_right_now!!_Presents_only!!!")
        }),
        new DialogueLineBase(100, <DialogueLineModel>{
            "speaker": "Coral_Kid",
            "group": "ActorEvents_44._customEvent_ItemDroppie",
            "index": 1,
            "text": new GameText("Woah!_My_own_mobile_home!_Now_I_can_be_with_my_fellow_divinities_in_World_5_whenever_I_want!!")
        }),
        new DialogueLineBase(101, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_44._customEvent_Tasks",
            "index": 0,
            "text": new GameText("Alright_alright,_look_you've_done_enough..._you_can_have_the_achievement,_I_don't_wanna_waste_any_more_of_your_time_on_this_silly_task.")
        }),
        new DialogueLineBase(102, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_44._customEvent_Tasks",
            "index": 1,
            "text": new GameText("For_something_called_a_Melty_Cube,_they_sure_do_stay_only_semi-melted_for_quite_a_while..._like,_they_never_'actually'_melt..._Anyway,_go_get_the_combs!")
        }),
        new DialogueLineBase(103, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_44._customEvent_Tasks",
            "index": 2,
            "text": new GameText("Nice_floof_balls,_MURDERER_^..._well_I_guess_I_did_kinda_force_you_to_kill_those_sheepies,_so_maybe_it's_my_fault...?_Eh,_lets_not_dwell_on_it,_go_get_the_melty_cubes!")
        }),
        new DialogueLineBase(104, <DialogueLineModel>{
            "speaker": "Goldric",
            "group": "ActorEvents_44.init",
            "index": 0,
            "text": new GameText("Ah!_A_dubloon_on_the_floor..._mmmm,_I_do_make_over_50_dubloons_through_passive_income_in_the_time_it_would_take_for_me_to_pick_it_up,_but_I_may_as_well_make_that_51!")
        }),
        new DialogueLineBase(105, <DialogueLineModel>{
            "speaker": "Statue_Man",
            "group": "ActorEvents_44.init",
            "index": 0,
            "text": new GameText("..._and_I_was_just_starting_to_think_I_couldn't_possibly_be_more_magnificent!_Look_at_that_shimmer!")
        }),
        new DialogueLineBase(106, <DialogueLineModel>{
            "speaker": "Statue_Man",
            "group": "ActorEvents_44.init",
            "index": 1,
            "text": new GameText("Ahh,_my_true_form..._as_opulent_and_magnificent_as_one_could_possibly_be.")
        }),
        new DialogueLineBase(107, <DialogueLineModel>{
            "speaker": "Statue_Man",
            "group": "ActorEvents_44.init",
            "index": 2,
            "text": new GameText("The_legends_were_true..._Zenith_form,_at_long_last!")
        }),
        new DialogueLineBase(108, <DialogueLineModel>{
            "speaker": "Cactolyte",
            "group": "ActorEvents_44.init",
            "index": 0,
            "text": new GameText("MMMMMMMM_PEANUTS!!!_YUMYUMYUMYUMYUMMMM_@_'The_blobulyte_snatches_the_bag_of_peanuts,_takes_a_look_at_the_bottom_left_of_your_screen,_then_quickly_goes_back_to_hiding.'")
        }),
        new DialogueLineBase(109, <DialogueLineModel>{
            "speaker": "Cactolyte",
            "group": "ActorEvents_44.init",
            "index": 1,
            "text": new GameText("MMMMMMMM_PEANUTS!!!_YUMYUMYUMYUMYUMMMM_@_'The_blobulyte_snatches_the_bag_of_peanuts,_takes_a_look_at_the_bottom_left_of_your_screen,_then_quickly_goe--'_@_WAIT_NO,_HE_IS_FELLOW_BEGINNER!!!_HI_HI_HI!_PLEASE,_COME_TALK_WITH_ME!")
        }),
        new DialogueLineBase(110, <DialogueLineModel>{
            "speaker": "Speccius",
            "group": "ActorEvents_44.init",
            "index": 0,
            "text": new GameText("zzzzz..._Bobjoe..._turned_himself_into_a_pickle..._hehe..._zzzz...._funniest_thing_Ive_ever_seen..._zzz...")
        }),
        new DialogueLineBase(111, <DialogueLineModel>{
            "speaker": "Mr_Pigibank",
            "group": "ActorEvents_44.init",
            "index": 0,
            "text": new GameText("Hey_lad,_what's_this_ya_got_for_me?_Hmm,_a_flyer_for_a_resort?_Look,_I'm_sure_you_mean_well,_but_I've_gotten_this_far_in_life_by_NOT_accepting_invitations_that_look_like_this._Count_me_out.")
        }),
        new DialogueLineBase(112, <DialogueLineModel>{
            "speaker": "Funguy",
            "group": "ActorEvents_44.init",
            "index": 0,
            "text": new GameText("Hehehe,_an_invitation_to_a_resort?_Sooounds_killerrrrr_my_dude,_you_should_totally_go!_...oh,_it's_an_invite_for_me?_Sorry_dude,_but_I'm_uh..._lets_just_say_'booked_up'_that_dayyyy,_hehehe!")
        }),
        new DialogueLineBase(113, <DialogueLineModel>{
            "speaker": "Krunk",
            "group": "ActorEvents_44.init",
            "index": 0,
            "text": new GameText("Hey_human,_what_is_this_wretched_thing?_It's_an_invitation?_To_what,_the_crazy_clown_circus?_Sorry,_I'm_quite_busy_not_being_murdered_by_psychos_in_funny_clothes.")
        }),
        new DialogueLineBase(114, <DialogueLineModel>{
            "speaker": "Unstable_Reliquarium",
            "group": "ActorEvents_44.init",
            "index": 0,
            "text": new GameText("'Spontaneously_evaporates'")
        }),
        new DialogueLineBase(115, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_481._event_3dPrinterLib",
            "index": 0,
            "text": new GameText("Here,_take_this_talent_book!_It_unlocks_the_Star_Talent_that_lets_you_take_resource_samples_for_the_3d_printer!!!")
        }),
        new DialogueLineBase(116, <DialogueLineModel>{
            "speaker": "Snakenhotep",
            "group": "ActorEvents_498._event_Dungeon2",
            "index": 0,
            "text": new GameText("Our_final_battle_issss_looming..._its_only_a_matter_of_time.")
        }),
        new DialogueLineBase(117, <DialogueLineModel>{
            "speaker": "Snakenhotep",
            "group": "ActorEvents_498._event_Dungeon2",
            "index": 1,
            "text": new GameText("The_ssssecret_pathway..._how_did_you_know?_No_matter,_a_motly_crew_like_yourssss_wont_ssstand_a_chance_in_there.")
        }),
        new DialogueLineBase(118, <DialogueLineModel>{
            "speaker": "Grandfrogger",
            "group": "ActorEvents_498._customEvent_DungeonStuffs4",
            "index": 0,
            "text": new GameText("What_are_you_lot_doing_out_here_at_this_time_of_night???_Eugh,_what_is_that_horrendous_smell..._anyway,_it's_time_for_you_to_go!!")
        }),
        new DialogueLineBase(119, <DialogueLineModel>{
            "speaker": "Grandfrogger",
            "group": "ActorEvents_498._customEvent_DungeonStuffs4",
            "index": 1,
            "text": new GameText("Again_with_you_lot??_Ugh,_what_IS_this_smell,_it's_making_my_skin_rot..._you're_gonna_get_it_now!")
        }),
        new DialogueLineBase(120, <DialogueLineModel>{
            "speaker": "Grandfrogger",
            "group": "ActorEvents_498._customEvent_DungeonStuffs4",
            "index": 2,
            "text": new GameText("THATS_IT,_I'VE_HAD_ENOUGH!_I'M_GON..._hey,_what's_all_this_in_my_soup_cauldron...?_Freddy...?_BOBBY?_MY_POOR_BABIES!!!_WHAT_HAVE_YOU_DONE???!?!!")
        }),
        new DialogueLineBase(121, <DialogueLineModel>{
            "speaker": "Grandfrogger",
            "group": "ActorEvents_498._customEvent_DungeonStuffs4",
            "index": 3,
            "text": new GameText("Look_at_what_you've_done_to_us._My_children,_reduced_to_lifeless_husks..._but_the_cauldron_soup,_it_tastes_so_good..._all_it's_really_missing,_is_you...")
        }),
        new DialogueLineBase(122, <DialogueLineModel>{
            "speaker": "Snakenhotep",
            "group": "ActorEvents_498._customEvent_Dungeon2Event",
            "index": 0,
            "text": new GameText("More_travelersssss..._I_know_why_you're_here._Enter_the_portal_to_enter_your_ssssssubconsious_thoughts,_and_return_to_me_once_you've_found_what_you_sssseek.")
        }),
        new DialogueLineBase(123, <DialogueLineModel>{
            "speaker": "Snakenhotep",
            "group": "ActorEvents_498._customEvent_Dungeon2Event",
            "index": 1,
            "text": new GameText("Did_you_even_TRY_to_find_anything_in_there???_Begone,_before_I_eat_you_like_the_sssscum_you_are...")
        }),
        new DialogueLineBase(124, <DialogueLineModel>{
            "speaker": "Snakenhotep",
            "group": "ActorEvents_498._customEvent_Dungeon2Event",
            "index": 2,
            "text": new GameText("You_ssssearched_well,_but_I_can_tell_you_didn't_truly_find_what_you_were_looking_for..._maybe_a_good_fight_will_whip_you_into_sssshape.")
        }),
        new DialogueLineBase(125, <DialogueLineModel>{
            "speaker": "Snakenhotep",
            "group": "ActorEvents_498._customEvent_Dungeon2Event",
            "index": 3,
            "text": new GameText("All_my_skull_rocks_have_crumbled_to_dust..._how_dissssappointing.")
        }),
        new DialogueLineBase(126, <DialogueLineModel>{
            "speaker": "Snakenhotep",
            "group": "ActorEvents_498._customEvent_Dungeon2Event",
            "index": 4,
            "text": new GameText("Gah,_those_are_my_revival_ssssstones_you_keep_desssstroying!_I've_only_got_a_few_left,_and_YOU'RE_not_touching_them!")
        }),
        new DialogueLineBase(127, <DialogueLineModel>{
            "speaker": "Snakenhotep",
            "group": "ActorEvents_498._customEvent_Dungeon2Event",
            "index": 5,
            "text": new GameText("I_may_be_out_of_revival_ssstones,_but_I've_still_got_one_MILLION_health,_compared_to_your_meager_hundredssss..._TIME_TO_DIE!")
        }),
        new DialogueLineBase(128, <DialogueLineModel>{
            "speaker": "Snakenhotep",
            "group": "ActorEvents_498._customEvent_Dungeon2Event",
            "index": 6,
            "text": new GameText("You_found_that_life_in_Idleon_is_just_a_ssssimulation?_Jeez,_talk_about_over_thinking_things!_An_imagination_as_big_as_yours_would_make_for_a_great_meal...!")
        }),
        new DialogueLineBase(129, <DialogueLineModel>{
            "speaker": "Worship_Totem",
            "group": "ActorEvents_53._event_Click",
            "index": 0,
            "text": new GameText("Visit_World_3_on_this_character_to_unlock_TOWER_DEFENCE_mode_and_interact_with_this_totem...")
        }),
        new DialogueLineBase(130, <DialogueLineModel>{
            "speaker": "Null_Nightmare",
            "group": "ActorEvents_575.init",
            "index": 0,
            "text": new GameText("If_you_close_your_eyes,_does_it_almost_feel_like_nothing_changed_at_all...?")
        }),
        new DialogueLineBase(131, <DialogueLineModel>{
            "speaker": "Null_Nightmare",
            "group": "ActorEvents_575.init",
            "index": 1,
            "text": new GameText("You_are_not_worthy_of_our_attention...")
        }),
        new DialogueLineBase(132, <DialogueLineModel>{
            "speaker": "Null_Nightmare",
            "group": "ActorEvents_575.init",
            "index": 2,
            "text": new GameText("Huh...")
        }),
        new DialogueLineBase(133, <DialogueLineModel>{
            "speaker": "Null_Nightmare",
            "group": "ActorEvents_575.init",
            "index": 3,
            "text": new GameText("We_have_no_issue_with_you...")
        }),
        new DialogueLineBase(134, <DialogueLineModel>{
            "speaker": "NULL_NIGHTMARE",
            "group": "ActorEvents_575.init",
            "index": 0,
            "text": new GameText("SKILL_ISSUE_DETECTED!!!_OOoooOOOoOOO!!!")
        }),
        new DialogueLineBase(135, <DialogueLineModel>{
            "speaker": "NULL_NIGHTMARE",
            "group": "ActorEvents_575.init",
            "index": 1,
            "text": new GameText("YOU_ARE_THE_ONE_WE_HAVE_BEEN_SEARCHING_FOR!")
        }),
        new DialogueLineBase(136, <DialogueLineModel>{
            "speaker": "NULL_NIGHTMARE",
            "group": "ActorEvents_575.init",
            "index": 2,
            "text": new GameText("You_are_surrounded._There_is_no_escape.")
        }),
        new DialogueLineBase(137, <DialogueLineModel>{
            "speaker": "NULL_NIGHTMARE",
            "group": "ActorEvents_575.init",
            "index": 3,
            "text": new GameText("OoOOooOOooOO_ooOOooOO_ooOOOO!!!!!")
        }),
        new DialogueLineBase(138, <DialogueLineModel>{
            "speaker": "Info",
            "group": "ActorEvents_623._customEvent_SummonUPGq",
            "index": 0,
            "text": new GameText("FREE_FAMILIAR!")
        }),
        new DialogueLineBase(139, <DialogueLineModel>{
            "speaker": "Lafu_Shi",
            "group": "ActorEvents_623.init",
            "index": 0,
            "text": new GameText("Traveler!_Come_talk_to_me,_I'm_over_here_to_the_left!")
        }),
        new DialogueLineBase(140, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_670._event_",
            "index": 0,
            "text": new GameText("You_can_never_go_wrong_with_more_storage!_You'll_need_to_leave_town_and_re_enter_for_those_slots_to_take_affect_though..._go_do_that_now_why_don't_ya?")
        }),
        new DialogueLineBase(141, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_670._event_",
            "index": 1,
            "text": new GameText("More_Item_space,_nice._Re_enter_town_for_those_to_take_effect.")
        }),
        new DialogueLineBase(142, <DialogueLineModel>{
            "speaker": "Meritocracy_Meiser",
            "group": "ActorEvents_670._event_2",
            "index": 0,
            "text": new GameText("Vote?_You??_@_BAH!_You_have_not_EARNED_the_right_to_vote!_@_Only_those_who_have_climbed_to_Pinpoint_Summit_and_returned_with_Demonflesh_are_considered_worthy_enough_for_this_ballot!")
        }),
        new DialogueLineBase(143, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_670._event_4",
            "index": 0,
            "text": new GameText("Scroll_down,_there's_more!")
        }),
        new DialogueLineBase(144, <DialogueLineModel>{
            "speaker": "Undying_Hive",
            "group": "ActorEvents_670._event_caverns03",
            "index": 0,
            "text": new GameText("I_stand_in_solidarity_with_my_fellow_skilling_caverns..._no_more_for_today!")
        }),
        new DialogueLineBase(145, <DialogueLineModel>{
            "speaker": "Evertree",
            "group": "ActorEvents_670._event_caverns03",
            "index": 0,
            "text": new GameText("That's_enough!_Myself,_the_hive_AND_the_motherlode_all_agree_that_you've_whittled_enough_of_my_trunk_today!_Try_again_tomorrow...")
        }),
        new DialogueLineBase(146, <DialogueLineModel>{
            "speaker": "Trench",
            "group": "ActorEvents_670._event_caverns03",
            "index": 0,
            "text": new GameText("Keep_casting_deeper_and_I_won't_be_so_bottomless..._give_me_some_time!_Please,_come_back_tomorrow!")
        }),
        new DialogueLineBase(147, <DialogueLineModel>{
            "speaker": "Motherlode",
            "group": "ActorEvents_670._event_caverns03",
            "index": 0,
            "text": new GameText("Please,_no_more!_At_least_give_me_a_day_to_recover,_just_a_day..._come_back_tomorrow!")
        }),
        new DialogueLineBase(148, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_670._event_12",
            "index": 0,
            "text": new GameText("When_the_story_ends_in_defeat,_you_don't_keep_ANY_bonuses!_You_have_to_RUN_to_keep_them..._I'll_give_you_another_try!")
        }),
        new DialogueLineBase(149, <DialogueLineModel>{
            "speaker": "_Lil_Buildie_",
            "group": "ActorEvents_672._event_Click",
            "index": 0,
            "text": new GameText("New_content_goes_here_soon!_@_I_help_Lava_make_faster,_we_build_it_good!")
        }),
        new DialogueLineBase(150, <DialogueLineModel>{
            "speaker": "Arcane_Entity",
            "group": "ActorEvents_713._event_CompassTitan",
            "index": 0,
            "text": new GameText("You_ran_out_of_time._Your_arcane_crystal_have_been_reset,_and_arcane_monsters_removed.")
        }),
        new DialogueLineBase(151, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_713._event_3",
            "index": 0,
            "text": new GameText("I_literally_just_watched_you_NOT_read_the_rules._They're_REALLY_important!_Read_them,_then_press_Accept.")
        }),
        new DialogueLineBase(152, <DialogueLineModel>{
            "speaker": "Zenelith",
            "group": "ActorEvents_713._event_Reef",
            "index": 0,
            "text": new GameText("Click_the_grey_button_to_turn_on_Zenith_Cluster_Farming...")
        }),
        new DialogueLineBase(153, <DialogueLineModel>{
            "speaker": "Mr._Musselini",
            "group": "ActorEvents_713._event_10",
            "index": 0,
            "text": new GameText("Ok_ok,_fine..._but_I_expect_TEN_TIMES_the_output_from_you!")
        }),
        new DialogueLineBase(154, <DialogueLineModel>{
            "speaker": "Coral_Kid",
            "group": "ActorEvents_713._event_10",
            "index": 0,
            "text": new GameText("Finally!_Someone_treats_me_like_the_Divinity_I_really_am!!!_@_I'M_A_GOD!!!!!!!")
        }),
        new DialogueLineBase(155, <DialogueLineModel>{
            "speaker": "Coral_Kid",
            "group": "ActorEvents_713._event_10",
            "index": 1,
            "text": new GameText("*cough_cough*_@_Ummmm,_anyway_can_I_have_more_Divinity_PTS_please?")
        }),
        new DialogueLineBase(156, <DialogueLineModel>{
            "speaker": "Zenelith",
            "group": "ActorEvents_713._event_10",
            "index": 0,
            "text": new GameText("Cluster_Farming_is_now_OFF...")
        }),
        new DialogueLineBase(157, <DialogueLineModel>{
            "speaker": "Zenelith",
            "group": "ActorEvents_713._event_10",
            "index": 1,
            "text": new GameText("Cluster_Farming_is_now_ON._@_When_fighting_monsters,_every_1_million_Statues_in_your_Inventory_will_be_converted_into_1_Zenith_Cluster,_dropped_at_your_feet.")
        }),
        new DialogueLineBase(158, <DialogueLineModel>{
            "speaker": "Zenelith",
            "group": "ActorEvents_713.init",
            "index": 0,
            "text": new GameText("Click_on_me,_let's_begin_Cluster_Farming...")
        }),
        new DialogueLineBase(159, <DialogueLineModel>{
            "speaker": "Zenelith",
            "group": "ActorEvents_713.init",
            "index": 1,
            "text": new GameText("Come_visit_me_at_the_Doodlefish_map.._I_have_more_to_show_you...")
        }),
        new DialogueLineBase(160, <DialogueLineModel>{
            "speaker": "Storage_Chest",
            "group": "ActorEvents_713.init",
            "index": 0,
            "text": new GameText("The_unstable_reliquarium_inside_of_me_has_shattered.")
        }),
        new DialogueLineBase(161, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_713.init",
            "index": 0,
            "text": new GameText("You_shouldn't_be_here_lmao_@_I'm_sending_you_back_to_W1")
        }),
        new DialogueLineBase(162, <DialogueLineModel>{
            "speaker": "Arcane_Entity",
            "group": "ActorEvents_713.init",
            "index": 0,
            "text": new GameText("Greetings_my_child._Use_your_new_talents_to_summon_an_Arcane_Crystal,_which_will_release_Arcane_Mobs_when_charged_with_normal_kills._@_Defeat_enough_Arcane_Mobs_before_time_runs_out_to_unlock_new_maps.")
        }),
        new DialogueLineBase(163, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_741._event_",
            "index": 0,
            "text": new GameText("You're_looking_for_a_brand_new_Kaleidoscope?_It's_all_yours,_enjoy!")
        }),
        new DialogueLineBase(164, <DialogueLineModel>{
            "speaker": "TP_Pete",
            "group": "ActorEvents_91._event_Updating2",
            "index": 0,
            "text": new GameText("HEY!!!_No_one_calls_me_that_without_getting_a_book_to_the_face!")
        }),
        new DialogueLineBase(165, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_91._event_Updating2",
            "index": 0,
            "text": new GameText("Woah_hey_now..._easy_there!_No_need_to_go_threatening_me_like_that!_Look,_I'll_mark_the_task_as_complete..._just_dont_gimme_no_1_star_chief!")
        }),
        new DialogueLineBase(166, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_91._event_Updating2",
            "index": 1,
            "text": new GameText("You_must_be_in_Pizza_1_to_dig._Use_the_Change_Server_button_in_Menu_to_go_to_Pizza_1.")
        }),
        new DialogueLineBase(167, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_91._event_Updating2",
            "index": 2,
            "text": new GameText("Don't_dig_in_town,_that's_rude!")
        }),
        new DialogueLineBase(168, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_91._event_Updating2",
            "index": 3,
            "text": new GameText("Wrong_world,_the_treasure_is_somewhere_else.")
        }),
        new DialogueLineBase(169, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_91._event_Updating2",
            "index": 4,
            "text": new GameText("Wrong_map,_no_treasure_here...")
        }),
        new DialogueLineBase(170, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_91._event_Updating2",
            "index": 5,
            "text": new GameText("Close,_but_not_quite.")
        }),
        new DialogueLineBase(171, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_91._event_Updating2",
            "index": 6,
            "text": new GameText("You_found_the_Treasure!!!_Enjoy_it,_and_come_back_tomorrow_for_a_new_treasure_hunt!")
        }),
        new DialogueLineBase(172, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_91._event_Updating2",
            "index": 7,
            "text": new GameText("The_treasure_was_Prisma_Bubbles_for_Alchemy!_You'll_see_them_on_the_Left_Side_of_bubbles.")
        }),
        new DialogueLineBase(173, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_91._event_Updating2",
            "index": 8,
            "text": new GameText("Still_digging?_You_already_found_today's_treasure..._try_again_tomorrow!")
        }),
        new DialogueLineBase(174, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_91._event_Updating2",
            "index": 9,
            "text": new GameText("Why_would_you_think_that?_Only_a_buffoon_would_use_art_like_that_as_a_crusade_boss!_Now_if_they_were_wearing_2_seatbelts...")
        }),
        new DialogueLineBase(175, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_91._event_Updating2",
            "index": 10,
            "text": new GameText("What_the..._again?_Why_does_everyone_keep_saying_that_about_the_sand_giants??_Is_someone_paying_you_gems_or_something?")
        }),
        new DialogueLineBase(176, <DialogueLineModel>{
            "speaker": "Funguy",
            "group": "ActorEvents_91._event_Updating2",
            "index": 0,
            "text": new GameText("Yooooo!!_Hows_it_hangin'_bro?")
        }),
        new DialogueLineBase(177, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "Design_23_23_EveryScene._event_Every025secs",
            "index": 0,
            "text": new GameText("You_have_to_hold_down_on_the_Colosseum_Tickets_in_your_inventory_for_them_to_count._Didn't_they_teach_you_this_in_Gamer_School?")
        }),
        new DialogueLineBase(178, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "Design_23_23_EveryScene._event_Every025secs",
            "index": 1,
            "text": new GameText("You_have_to_hold_down_on_the_Boss_Keys_in_your_inventory_for_them_to_count._Didn't_they_teach_you_this_in_Gamer_School?")
        }),
        new DialogueLineBase(179, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "Design_23_23_EveryScene._event_RateGame",
            "index": 0,
            "text": new GameText("You..._think_I'm_lame?_...Oh,_thats_um..._sorry,_I_just..._I_thought_we_were_best_bros_^_@_You_could've_pressed_the_tiny_'Sure_LavaCool2,_I'll_rate_your_game!'_button_in_the_bottom_left_corner,_but_you_didn't_and_no_I'm_not_crying_you_are_^^^^")
        }),
        new DialogueLineBase(180, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "Design_23_23_EveryScene._event_RateGame",
            "index": 1,
            "text": new GameText("HAHAHA!!_You_feel_RIGHT_into_my_trap!!!_You_see,_you_just_said_you_would_NOT_never_rate_the_game,_which_CLEARLY_means_you..._um..._which_means_you_are_legally_obligated_to_never_have_to..._not_rate_the_game?_But_without_the_need_tonotrefusemyrequesttoraterequires..._@_'Lava.exe_has_stopped_working'")
        }),
        new DialogueLineBase(181, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "Design_23_23_EveryScene.init",
            "index": 0,
            "text": new GameText("Hey._Playing_some_IdleOn?_Heh_nice.")
        }),
        new DialogueLineBase(182, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "Design_23_23_EveryScene.init",
            "index": 1,
            "text": new GameText("New_Limited_Time_gemshop_items_are_HERE!_Dont_forget,_one_of_them_is_freeeee!")
        }),
        new DialogueLineBase(183, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_0.init",
            "index": 0,
            "text": new GameText("Spend_your_dust_using_The_Compass!_It's_one_of_your_Windwalker_talents...")
        }),
        new DialogueLineBase(184, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_0.init",
            "index": 1,
            "text": new GameText("Psst..._@_You_can_buy_that_portal_now!_Just_hold_down_on_it...")
        }),
        new DialogueLineBase(185, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_0.init",
            "index": 2,
            "text": new GameText("You_don't_need_to_do_Scripticus'_quests_on_other_players._They're_just_there_to_help_you_understand_IdleOn!")
        }),
        new DialogueLineBase(186, <DialogueLineModel>{
            "speaker": "Inner_Voice",
            "group": "SceneEvents_108.init",
            "index": 0,
            "text": new GameText("We_must_defeat_400_Wurms_in_under_2_minutes..._Smoke_them_out._Leave_none_standing._")
        }),
        new DialogueLineBase(187, <DialogueLineModel>{
            "speaker": "Inner_Voice",
            "group": "SceneEvents_108.init",
            "index": 1,
            "text": new GameText("Mwahaha..._perfection..._@_We_have_the_power._@_We_are_ready._@_Our_masterclass_awaits.")
        }),
        new DialogueLineBase(188, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_111.init",
            "index": 0,
            "text": new GameText("Hit_that_FREE_PET_button!")
        }),
        new DialogueLineBase(189, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_111.init",
            "index": 1,
            "text": new GameText("Wow,_your_first_pet!_You_can_register_for_that_tournament_now._Good_luck!")
        }),
        new DialogueLineBase(190, <DialogueLineModel>{
            "speaker": "Inner_Voice",
            "group": "SceneEvents_119._customEvent_ClassAdvanceMasteryz",
            "index": 0,
            "text": new GameText("BOUT_TIME_YOU_LISTEN_TO_ME!_WE_MUST_CRUSH_OUR_ENEMIES,_AND_DEFEAT_25_DIFFERENT_MONSTER_TYPES!_LETS_GET_IT!!!")
        }),
        new DialogueLineBase(191, <DialogueLineModel>{
            "speaker": "Inner_Voice",
            "group": "SceneEvents_119._customEvent_ClassAdvanceMasteryz",
            "index": 1,
            "text": new GameText("Ah,_I_finally_caught_your_attention._We_must_hunt_down_the_legendary_spirit_reindeer,_without_teleporting._To_start,_lets_run_back_to_Town...")
        }),
        new DialogueLineBase(192, <DialogueLineModel>{
            "speaker": "Inner_Voice",
            "group": "SceneEvents_119._customEvent_ClassAdvanceMasteryz",
            "index": 2,
            "text": new GameText("Greetings,_I_see_my_communications_are_finally_seeping_in._We_must_eradicate_the_infestation_of_Tremor_Wurms_in_World_5._See_you_there.")
        }),
        new DialogueLineBase(193, <DialogueLineModel>{
            "speaker": "Inner_Voice",
            "group": "SceneEvents_119._customEvent_ClassAdvanceMasteryz",
            "index": 3,
            "text": new GameText("Salutations._Thine_king_has_deemed_us_worthy_of_promotion_of_the_highest_order,_if_we_pass_one_final_test!_Go_to_the_Valley_of_the_Bean_in_World_1,_post_haste!")
        }),
        new DialogueLineBase(194, <DialogueLineModel>{
            "speaker": "Inner_Voice",
            "group": "SceneEvents_119._customEvent_ClassAdvanceMasteryz",
            "index": 4,
            "text": new GameText("..._..._..._@_Only_Blood_Berserkers,_Beast_Masters,_Bubonic_Conjurors,_and_Divine_Knights_have_a_Master_Class._Our_class_doesn't_have_one_yet!")
        }),
        new DialogueLineBase(195, <DialogueLineModel>{
            "speaker": "Constellation_F-4",
            "group": "SceneEvents_120._event_EveryNsecs",
            "index": 0,
            "text": new GameText("Success!")
        }),
        new DialogueLineBase(196, <DialogueLineModel>{
            "speaker": "Constellation_F-4",
            "group": "SceneEvents_120._event_EveryNsecs",
            "index": 1,
            "text": new GameText("Well_that's_a_strange_thing_to_do..._you_failed,_try_again.")
        }),
        new DialogueLineBase(197, <DialogueLineModel>{
            "speaker": "Woodlin_Elder",
            "group": "SceneEvents_120.init",
            "index": 0,
            "text": new GameText("Good.")
        }),
        new DialogueLineBase(198, <DialogueLineModel>{
            "speaker": "Woodlin_Elder",
            "group": "SceneEvents_120.init",
            "index": 1,
            "text": new GameText("Good.")
        }),
        new DialogueLineBase(199, <DialogueLineModel>{
            "speaker": "Woodlin_Elder",
            "group": "SceneEvents_120.init",
            "index": 2,
            "text": new GameText("Good.")
        }),
        new DialogueLineBase(200, <DialogueLineModel>{
            "speaker": "Constellation_F-5",
            "group": "SceneEvents_122._event_EveryNsecs",
            "index": 0,
            "text": new GameText("Run_for_it!!")
        }),
        new DialogueLineBase(201, <DialogueLineModel>{
            "speaker": "Constellation_F-5",
            "group": "SceneEvents_122._event_EveryNsecs",
            "index": 1,
            "text": new GameText("You_did_it!")
        }),
        new DialogueLineBase(202, <DialogueLineModel>{
            "speaker": "Constellation_F-5",
            "group": "SceneEvents_122._event_EveryNsecs",
            "index": 2,
            "text": new GameText("Hit!_Try_again_once_all_mobs_respawn...")
        }),
        new DialogueLineBase(203, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_13._event_Portal1Copy",
            "index": 0,
            "text": new GameText("That's_the_party_dungeon_room,_where_you_fight_coop_with_other_people!_You_can't_go_in_here_until_you_reach_LV_15.")
        }),
        new DialogueLineBase(204, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_13.init",
            "index": 0,
            "text": new GameText("Go_spend_your_coins_at_the_Upgrade_Vault!_It's_like_the_BEST_thing_ever!")
        }),
        new DialogueLineBase(205, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_13.init",
            "index": 1,
            "text": new GameText("It's_this_button_right_here!")
        }),
        new DialogueLineBase(206, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_13.init",
            "index": 2,
            "text": new GameText("I_see_you've_already_bought_some_upgrades_at_the_Vault!_..._good!_Keep_doing_that!")
        }),
        new DialogueLineBase(207, <DialogueLineModel>{
            "speaker": "Emperor",
            "group": "SceneEvents_136._customEvent_AttackBoss",
            "index": 0,
            "text": new GameText("Spinning_Blades!")
        }),
        new DialogueLineBase(208, <DialogueLineModel>{
            "speaker": "Emperor",
            "group": "SceneEvents_136._customEvent_AttackBoss",
            "index": 1,
            "text": new GameText("Toxic_Deluge!")
        }),
        new DialogueLineBase(209, <DialogueLineModel>{
            "speaker": "Emperor",
            "group": "SceneEvents_136._customEvent_AttackBoss",
            "index": 2,
            "text": new GameText("Guards,_sieze_him!")
        }),
        new DialogueLineBase(210, <DialogueLineModel>{
            "speaker": "Emperor",
            "group": "SceneEvents_136._customEvent_AttackBoss",
            "index": 3,
            "text": new GameText("Mudslide!")
        }),
        new DialogueLineBase(211, <DialogueLineModel>{
            "speaker": "Emperor",
            "group": "SceneEvents_136._customEvent_AttackBoss",
            "index": 4,
            "text": new GameText("Energy_Surge!")
        }),
        new DialogueLineBase(212, <DialogueLineModel>{
            "speaker": "Emperor",
            "group": "SceneEvents_136._customEvent_Boss_HIT",
            "index": 0,
            "text": new GameText("Gotcha!_Your_pain_heals_me!")
        }),
        new DialogueLineBase(213, <DialogueLineModel>{
            "speaker": "Emperor",
            "group": "SceneEvents_136._customEvent_Boss_HIT",
            "index": 1,
            "text": new GameText("Bwahaha!_Take_that!")
        }),
        new DialogueLineBase(214, <DialogueLineModel>{
            "speaker": "Public_Notice",
            "group": "SceneEvents_138._event_clicknotice",
            "index": 0,
            "text": new GameText("A_recent_court_order_have_banned_the_following_talents_from_giving_any_bonus_here_in_Shimmerfin_Deep:_@_'Charred_Skulls',_'Stacked_Skulls',_and_'Memorial_Skulls'")
        }),
        new DialogueLineBase(215, <DialogueLineModel>{
            "speaker": "Public_Notice",
            "group": "SceneEvents_138._event_clicknotice2Copy",
            "index": 0,
            "text": new GameText("Moms_for_the_Preservation_of_Natural_Caves_has_restricted_the_impact_of_All_Skill_Efficiency_Bonuses_on_Spelunking_by_95%,_and_All_Skill_EXP_additive_bonuses_on_Spelunking_by_90%")
        }),
        new DialogueLineBase(216, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_14.init",
            "index": 0,
            "text": new GameText("Woah,_you're_a_Warrior_now?_That's_pretty_cool..._@_You_should_craft_your_class_weapon!_@_Click_Codex,_then_Anvil,_then_craft_the_Spear!")
        }),
        new DialogueLineBase(217, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_14.init",
            "index": 1,
            "text": new GameText("Woah,_you're_an_Archer_now?_That's_pretty_cool..._@_You_should_craft_your_class_weapon!_@_Click_Codex,_then_Anvil,_then_craft_the_Wooden_Bow!")
        }),
        new DialogueLineBase(218, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_14.init",
            "index": 2,
            "text": new GameText("Woah,_you're_a_Mage_now?_That's_pretty_cool..._@_You_should_craft_your_class_weapon!_@_Click_Codex,_then_Anvil,_then_craft_the_Gnarled_Wand!")
        }),
        new DialogueLineBase(219, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_14.init",
            "index": 3,
            "text": new GameText("Uh_heyyy,_Mr._Warrior,_go_make_a_better_weapon!_@_Click_Codex,_then_Anvil,_then_craft_the_Spear!")
        }),
        new DialogueLineBase(220, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_14.init",
            "index": 4,
            "text": new GameText("Uhh_heyy,_Mr._Archer,_go_make_a_better_weapon!_@_Click_Codex,_then_Anvil,_then_craft_the_Wooden_Bow!")
        }),
        new DialogueLineBase(221, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_14.init",
            "index": 5,
            "text": new GameText("Uh_heyyy,_Mr._Mage,_go_make_a_better_weapon!_@_Click_Codex,_then_Anvil,_then_craft_the_Gnarled_Wand!")
        }),
        new DialogueLineBase(222, <DialogueLineModel>{
            "speaker": "Inner_Voice",
            "group": "SceneEvents_14.init",
            "index": 0,
            "text": new GameText("The_King's_final_test_is_simple._@_We_must_achieve_a_score_of_250_or_more_on_thine_Orb_of_Rememberance!")
        }),
        new DialogueLineBase(223, <DialogueLineModel>{
            "speaker": "Inner_Voice",
            "group": "SceneEvents_14.init",
            "index": 1,
            "text": new GameText("Doth_thine_eyes_deceive_us,_we_have_exceeded_the_kings_expectation!_Our_promotion,_nay,_MASTER_CLASS,_awaits_us!_We_must_return_to_World_6_at_once!")
        }),
        new DialogueLineBase(224, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_14.init",
            "index": 6,
            "text": new GameText("Ooo_this_is_exciting!_Talk_to_Promotheus,_he'll_give_your_a_class_advancement!")
        }),
        new DialogueLineBase(225, <DialogueLineModel>{
            "speaker": "Coral_Kid",
            "group": "SceneEvents_142._event_Divchange",
            "index": 0,
            "text": new GameText("HEY!_That's_MY_volcano!!_@_You_gotta_talk_to_ME_first!!!")
        }),
        new DialogueLineBase(226, <DialogueLineModel>{
            "speaker": "Coral_Kid",
            "group": "SceneEvents_142.init",
            "index": 0,
            "text": new GameText("Hey_ummm_is_that_fish_bowl_for_me?_Can_I_uh_have_it_please_like_give_it_to_me??")
        }),
        new DialogueLineBase(227, <DialogueLineModel>{
            "speaker": "Mr._Musselini",
            "group": "SceneEvents_143.init",
            "index": 0,
            "text": new GameText("GET_BACK_TO_WORK!!!")
        }),
        new DialogueLineBase(228, <DialogueLineModel>{
            "speaker": "_Billroy_",
            "group": "SceneEvents_144._event_clicknotice",
            "index": 0,
            "text": new GameText("Killwho?_Nah_man,_I_don't_know_who_you're_talking_about..._I'm_Billroy.")
        }),
        new DialogueLineBase(229, <DialogueLineModel>{
            "speaker": "_Billroy_",
            "group": "SceneEvents_144._event_clicknotice",
            "index": 1,
            "text": new GameText("Autograph..?_For_who?_Nah_I_don't_do_those_anymore._@_Instead,_how_'bout_you_tell_them_to_work_harder,_and_make_ME_want_THEIR_autograph...")
        }),
        new DialogueLineBase(230, <DialogueLineModel>{
            "speaker": "Coralcave_Prince",
            "group": "SceneEvents_149._event_clicknotice",
            "index": 0,
            "text": new GameText("MY_PREEECIOUS!!!_DEEELIVERY_COMPLETE!_@_TAKEEE_NAMEEETAG,_YEEES!!!!_@_GIVE_MEEE_MORE_SHINEEY!!!")
        }),
        new DialogueLineBase(231, <DialogueLineModel>{
            "speaker": "Coralcave_Prince",
            "group": "SceneEvents_149.init",
            "index": 0,
            "text": new GameText("IT'S_HEREEE,_I_CAN_SENSEEE_IT!!?!")
        }),
        new DialogueLineBase(232, <DialogueLineModel>{
            "speaker": "Mr._Minehead",
            "group": "SceneEvents_151._event_Node",
            "index": 0,
            "text": new GameText("Aoiewr_aerohaw_doifwaef_weroigoer!??!!_Kjag_a_eargaet_owfohwafgaw_eahogearga!!!!!!?!?!??!")
        }),
        new DialogueLineBase(233, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_151._event_Node",
            "index": 0,
            "text": new GameText("You_don't_speak_Mineheadese....._you_need_to_unlock_it_in_Research!")
        }),
        new DialogueLineBase(234, <DialogueLineModel>{
            "speaker": "Glimbo",
            "group": "SceneEvents_152._event_clicknotice2Copy",
            "index": 0,
            "text": new GameText("Gabago_gabago_ga_gaga_bagagabo_gabogababa_gogobaba_gabogabo!!!!")
        }),
        new DialogueLineBase(235, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_152._event_clicknotice2Copy",
            "index": 0,
            "text": new GameText("Dude_you_don't_speak..._I'm_not_actually_sure_what_language_that_is,_but_you_need_to_unlock_it_in_Research!")
        }),
        new DialogueLineBase(236, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_16.init",
            "index": 0,
            "text": new GameText("You_umm..._you're_a..._ok_why_are_you_still_a_beginner?_Go_talk_to_Promotheus,_hes_back_the_way_you_just_came!_And_if_you're_looking_for_the_secret_beginner_class..._stop_looking!!!")
        }),
        new DialogueLineBase(237, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_16.init",
            "index": 1,
            "text": new GameText("Wait,_a_beginner?_Why_is_there_a_beginner_here?_Go_talk_to_Promotheus_and_get_yourself_a_class!_He's_in_the_map_you_just_came_from.")
        }),
        new DialogueLineBase(238, <DialogueLineModel>{
            "speaker": "Epic_Gamer",
            "group": "SceneEvents_20._event_Updating2",
            "index": 0,
            "text": new GameText("Eat_that,_monsters!")
        }),
        new DialogueLineBase(239, <DialogueLineModel>{
            "speaker": "Epic_Gamer",
            "group": "SceneEvents_20._event_Updating2",
            "index": 1,
            "text": new GameText("Defeating_enough_monsters_opened_the_portal!_Neat!")
        }),
        new DialogueLineBase(240, <DialogueLineModel>{
            "speaker": "Epic_Gamer",
            "group": "SceneEvents_20.init",
            "index": 0,
            "text": new GameText("Hmm..._outer_space,_I_guess_that's_a_cool_background_for_a_tutorial.")
        }),
        new DialogueLineBase(241, <DialogueLineModel>{
            "speaker": "Epic_Gamer",
            "group": "SceneEvents_20.init",
            "index": 1,
            "text": new GameText("Well,_I_guess_thats_it,_I'm_stuck_here_forever_until_you_tap_the_screen._@_...wait_a_minute,_YOURE_you!!!_Tap_the_screen_so_I_can_go_do_stuff!")
        }),
        new DialogueLineBase(242, <DialogueLineModel>{
            "speaker": "Epic_Gamer",
            "group": "SceneEvents_20.init",
            "index": 2,
            "text": new GameText("The_portal_is_open!_Let's_go!")
        }),
        new DialogueLineBase(243, <DialogueLineModel>{
            "speaker": "Epic_Gamer",
            "group": "SceneEvents_20.init",
            "index": 3,
            "text": new GameText("That_portal_still_looks_closed_and_gray...")
        }),
        new DialogueLineBase(244, <DialogueLineModel>{
            "speaker": "Epic_Gamer",
            "group": "SceneEvents_20.init",
            "index": 4,
            "text": new GameText("You_uh..._don't_kill_monsters_by_standing_still!_Tap_on_a_monster_and_I'll_go_fight_it.")
        }),
        new DialogueLineBase(245, <DialogueLineModel>{
            "speaker": "Epic_Gamer",
            "group": "SceneEvents_20.init",
            "index": 5,
            "text": new GameText("This_is_taking_longer_than_expected..._but_you'll_get_there_eventually!_The_entire_rest_of_the_game_is_counting_on_you!")
        }),
        new DialogueLineBase(246, <DialogueLineModel>{
            "speaker": "Epic_Gamer",
            "group": "SceneEvents_21._event_Updating",
            "index": 0,
            "text": new GameText("They're_too_tough,_we_need_a_better_weapon!_Let's_check_out_that_conveniently_placed_ANVIL!")
        }),
        new DialogueLineBase(247, <DialogueLineModel>{
            "speaker": "Epic_Gamer",
            "group": "SceneEvents_21._event_Updating",
            "index": 1,
            "text": new GameText("Woah!_You_did_all_that_without_me..._saying_anything..._thats_strange.")
        }),
        new DialogueLineBase(248, <DialogueLineModel>{
            "speaker": "Epic_Gamer",
            "group": "SceneEvents_21._event_Updating",
            "index": 2,
            "text": new GameText("I_need_some_Ores_and_Logs_to_craft_that_weapon._Tap_on_those_glowing_rocks!")
        }),
        new DialogueLineBase(249, <DialogueLineModel>{
            "speaker": "Epic_Gamer",
            "group": "SceneEvents_21._event_Updating",
            "index": 3,
            "text": new GameText("Drag_over_the_ores_to_pick_them_up!")
        }),
        new DialogueLineBase(250, <DialogueLineModel>{
            "speaker": "Epic_Gamer",
            "group": "SceneEvents_21._event_Updating",
            "index": 4,
            "text": new GameText("We_still_need_Logs,_tap_on_that_glowing_tree_on_the_right!")
        }),
        new DialogueLineBase(251, <DialogueLineModel>{
            "speaker": "Epic_Gamer",
            "group": "SceneEvents_21._event_Updating",
            "index": 5,
            "text": new GameText("Hey_thanks_for_helping_me_through_this_tutorial_btw_#")
        }),
        new DialogueLineBase(252, <DialogueLineModel>{
            "speaker": "Epic_Gamer",
            "group": "SceneEvents_21._event_Updating",
            "index": 6,
            "text": new GameText("That's_all_the_materials_we_need,_time_to_craft!")
        }),
        new DialogueLineBase(253, <DialogueLineModel>{
            "speaker": "Epic_Gamer",
            "group": "SceneEvents_21._event_Updating",
            "index": 7,
            "text": new GameText("Tap_the_'Items'_button,_and_double_click_that_new_weapon_to_equip_it!")
        }),
        new DialogueLineBase(254, <DialogueLineModel>{
            "speaker": "Epic_Gamer",
            "group": "SceneEvents_21._event_Updating",
            "index": 8,
            "text": new GameText("LETS_SLAY_SOME_DEMONS_\\")
        }),
        new DialogueLineBase(255, <DialogueLineModel>{
            "speaker": "Epic_Gamer",
            "group": "SceneEvents_21.init",
            "index": 0,
            "text": new GameText("Huh..._thats_weird,_who_would_put_an_Anvil_all_the_way_out_here?")
        }),
        new DialogueLineBase(256, <DialogueLineModel>{
            "speaker": "Orion",
            "group": "SceneEvents_25.init",
            "index": 0,
            "text": new GameText("Hoot..._hoot...")
        }),
        new DialogueLineBase(257, <DialogueLineModel>{
            "speaker": "Orion",
            "group": "SceneEvents_25.init",
            "index": 1,
            "text": new GameText("Hoot...")
        }),
        new DialogueLineBase(258, <DialogueLineModel>{
            "speaker": "Orion",
            "group": "SceneEvents_25.init",
            "index": 2,
            "text": new GameText("Hoot...")
        }),
        new DialogueLineBase(259, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_25.init",
            "index": 0,
            "text": new GameText("Oh,_that?_You_haven't_talked_to_Orion_the_Owl_yet??_@_Open_your_Codex_and_click_on_him!_@_He'll_give_you_bonuses_if_you_help_grow_his_business,_just_make_sure_Auto_Mode_is_on_first!")
        }),
        new DialogueLineBase(260, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_27.init",
            "index": 0,
            "text": new GameText("Talk_to_the_Ghost._Do_their_quest_to_get_Boss_Keys!")
        }),
        new DialogueLineBase(261, <DialogueLineModel>{
            "speaker": "_Killroy_",
            "group": "SceneEvents_29.init",
            "index": 0,
            "text": new GameText("Wait_wait,_you_met_THE_Billroy?!?_I'm_like_his_biggest_fan!_I_wanted_to_be_like_him_so_bad_growing_up..._I_copied_his_whole_style_haha!_@_Can_you_ask_him_for_an_autograph???")
        }),
        new DialogueLineBase(262, <DialogueLineModel>{
            "speaker": "_Killroy_",
            "group": "SceneEvents_29.init",
            "index": 1,
            "text": new GameText("He..._he_said_what?_@_..._wow._@_Ok._Fine._Get_me_more_skulls,_I've_added_5_new_purchases_to_my_skull_shop._@_I'm_gonna_lock_in_and_expand_my_business..._I'll_show_him.")
        }),
        new DialogueLineBase(263, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_29.init",
            "index": 0,
            "text": new GameText("You_need_to_defeat_the_World_2_boss_Efaunt_in_normal_mode_and_complete_the_Crow's_Quest_to_unlock_World_3,_it_was_part_of_the_rules.")
        }),
        new DialogueLineBase(264, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_3._event_Portal1",
            "index": 0,
            "text": new GameText("That's_the_mining_cave..._you_can't_go_in_here_until_you_create_a_2nd_character!")
        }),
        new DialogueLineBase(265, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_3.init",
            "index": 0,
            "text": new GameText("Use_this_2nd_player_to_gather_resources_or_money!_You_need_to_leave_town_to_do_this...")
        }),
        new DialogueLineBase(266, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_3.init",
            "index": 1,
            "text": new GameText("Go_here_to_start_mining_ore,_used_to_make_weapons!")
        }),
        new DialogueLineBase(267, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_3.init",
            "index": 2,
            "text": new GameText("..._or_go_here_to_fight_mushrooms_to_get_coins_for_the_Vault!")
        }),
        new DialogueLineBase(268, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_3.init",
            "index": 3,
            "text": new GameText("But_DONT_go_down_the_sewers_right_here...")
        }),
        new DialogueLineBase(269, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_3.init",
            "index": 4,
            "text": new GameText("You_need_to_defeat_the_World_1_boss_Amarok_in_normal_mode_and_complete_the_Crow's_Quest_to_unlock_World_2,_it_was_part_of_the_rules.")
        }),
        new DialogueLineBase(270, <DialogueLineModel>{
            "speaker": "Snake_Jar",
            "group": "SceneEvents_32._event_SnakeBite",
            "index": 0,
            "text": new GameText("Ahh_yesssss..._thatsss_enough_teeth!_Sssss....")
        }),
        new DialogueLineBase(271, <DialogueLineModel>{
            "speaker": "Snake_Jar",
            "group": "SceneEvents_32._event_SnakeBite",
            "index": 1,
            "text": new GameText("Thatssssss_not_enough_teeth..._try_again!_Sssss....")
        }),
        new DialogueLineBase(272, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_33.init",
            "index": 0,
            "text": new GameText("Still_a_beginner?_Go_talk_to_Promotheus_over_in_Bored_Beans_map_in_World_1,_Speccius_doesn't_talk_to_Beginners...")
        }),
        new DialogueLineBase(273, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_42._event_OnActor",
            "index": 0,
            "text": new GameText("Mmmm..._not_quite_right._For_those_of_you_confused,_'squaring'_is_a_math_term_for_asking_a_friend_for_math_help!_Do_that!")
        }),
        new DialogueLineBase(274, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_53.init",
            "index": 0,
            "text": new GameText("You_need_to_defeat_the_World_3_boss_Chizoar_in_normal_mode_and_complete_the_Bird's_Quest_to_unlock_World_4,_it_was_part_of_the_rules.")
        }),
        new DialogueLineBase(275, <DialogueLineModel>{
            "speaker": "Agent_L150",
            "group": "SceneEvents_78.init",
            "index": 0,
            "text": new GameText("*Cough_Cough*_@_..._@_...UMM_NO_YOU_DID_NOT_HEAR_ANYTHING_LOW_LEVEL_NOOBIE..!")
        }),
        new DialogueLineBase(276, <DialogueLineModel>{
            "speaker": "Agent_L150",
            "group": "SceneEvents_78.init",
            "index": 1,
            "text": new GameText("..._@_PSST,_HAI,_OVER_HERE!!!_I_SEE_YOUR_LEVEL_IS_GOOD,_I_WANT_TO_DISCUSS_THINGIES_AND_SUCH!")
        }),
        new DialogueLineBase(277, <DialogueLineModel>{
            "speaker": "Agent_L150",
            "group": "SceneEvents_78.init",
            "index": 2,
            "text": new GameText("..._@_PSST,_HAI,_OVER_HERE!!!_I_SEE_YOUR_LEVEL_IS_GOOD,_I_WANT_TO_DISCUSS_THINGIES_AND_SUCH!")
        }),
        new DialogueLineBase(278, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_78.init",
            "index": 0,
            "text": new GameText("You_need_to_defeat_the_World_4_boss_Troll_in_normal_mode_and_complete_the_Bird's_Quest_to_unlock_World_5,_it_was_part_of_the_rules.")
        }),
        new DialogueLineBase(279, <DialogueLineModel>{
            "speaker": "Gobo",
            "group": "SceneEvents_78.init",
            "index": 0,
            "text": new GameText("Zzzz..._zzz-guh.?_Wzhuuh..?_@_Uh,_come_up_here..._so_I_can_talk_to..._you..._....zzzz..._zz...z....")
        }),
        new DialogueLineBase(280, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "SceneEvents_94._customEvent_HitShieldMob",
            "index": 0,
            "text": new GameText("Hehe_stop_that!_It_tickles!!!_Alright_alright_fine,_we_can_fight..._lets_get_it_on_\\")
        }),
        new DialogueLineBase(281, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "SceneEvents_94._customEvent_HitShieldMob",
            "index": 1,
            "text": new GameText("Don't_look_at_me_like_that,_I_assure_you_I_am_very_much_dead!_No,_that's_not_me_breathing,_it's_uhhhhh_a_graphical_glitch..._\\")
        }),
        new DialogueLineBase(282, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "SceneEvents_94._customEvent_HitShieldMob",
            "index": 2,
            "text": new GameText("Why_are_you_still_here?_I'm_obviously_dead_and_gone..._look,_I'll_even_turn_slightly_invisible!_That's_proof_I'm_dead!")
        }),
        new DialogueLineBase(283, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "SceneEvents_94._customEvent_HitShieldMob",
            "index": 3,
            "text": new GameText("Look,_I'll_PROVE_I'm_still_alive_by_mind_controlling_you_to_go_into_the_portal._See?_@_Wait_no,_I_meant_dead,_that_proves_I'm..._@_Eh_forget_it_lol_\\")
        }),
        new DialogueLineBase(284, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "SceneEvents_94._customEvent_Minigame_over",
            "index": 0,
            "text": new GameText("Technically_you_weren't_facing_left_nor_right..._smart_move,_I'll_allow_it!_Fire_away!")
        }),
        new DialogueLineBase(285, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "SceneEvents_94._customEvent_Minigame_over",
            "index": 1,
            "text": new GameText("Wowwowow,_you_won!_Guess_it's_only_fair_to_give_you_some_attacks_after_that_stylish_victory!")
        }),
        new DialogueLineBase(286, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "SceneEvents_94._customEvent_Minigame_over",
            "index": 2,
            "text": new GameText("Oof_unlucky!!_I_win,_so_that_means_I_get_a_free_heal!_Yeehaw_\\\\")
        }),
        new DialogueLineBase(287, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "SceneEvents_94._customEvent_Minigame_over",
            "index": 3,
            "text": new GameText("I_said_CLIMBING,_not_descending,_I_ain't_countin'_that!_Sorry_not_sorry_\\_Free_heal_for_me!")
        }),
        new DialogueLineBase(288, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "SceneEvents_94._customEvent_Minigame_over",
            "index": 4,
            "text": new GameText("NOPE!_I_saw_that_I_saw_that!!!_You_weren't_climbing_at_all!_I_get_healz_haha_\\")
        }),
        new DialogueLineBase(289, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "SceneEvents_94._customEvent_Minigame_over",
            "index": 5,
            "text": new GameText("That_kinda_sucked..._|_eugh,_I'm_gonna_need_a_heal_just_to_recover_from_that_cringe!")
        }),
        new DialogueLineBase(290, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "SceneEvents_94.init",
            "index": 0,
            "text": new GameText("Look_bud,_you_know_what?_I'm_just_gonna_let_you_hit_me_a_bit,_since_you've_already_fake_killed_me_so_many_times._Go_ahead!_Hit_me!")
        }),
        new DialogueLineBase(291, <DialogueLineModel>{
            "speaker": "Massive_Troll",
            "group": "SceneEvents_94.init",
            "index": 1,
            "text": new GameText("You're_too_adorable_to_attack,_I_would_never_hurt_a_lil'_thing_like_u_#")
        }),
        new DialogueLineBase(292, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_95.init",
            "index": 0,
            "text": new GameText("You_need_to_defeat_the_World_5_boss_Kattlekruk_in_normal_mode_and_complete_the_Bird's_Quest_to_unlock_World_6,_it_was_part_of_the_rules.")
        }),
        new DialogueLineBase(293, <DialogueLineModel>{
            "speaker": "Kattlekruk",
            "group": "SceneEvents_112._DeadDialogue",
            "index": 0,
            "text": new GameText("Aaaaarrggggghhgghgghhg....")
        }),
        new DialogueLineBase(294, <DialogueLineModel>{
            "speaker": "Kattlekruk",
            "group": "SceneEvents_112._DeadDialogue",
            "index": 1,
            "text": new GameText("You_snuck_up_on_me..._in_my_own_dojo...")
        }),
        new DialogueLineBase(295, <DialogueLineModel>{
            "speaker": "Kattlekruk",
            "group": "SceneEvents_112._DeadDialogue",
            "index": 2,
            "text": new GameText("Good_fight,_you_have_bested_me.")
        }),
        new DialogueLineBase(296, <DialogueLineModel>{
            "speaker": "Kattlekruk",
            "group": "SceneEvents_112._DeadDialogue",
            "index": 3,
            "text": new GameText("You_cannot_kill_that_which_has_no_life...")
        }),
        new DialogueLineBase(297, <DialogueLineModel>{
            "speaker": "Kattlekruk",
            "group": "SceneEvents_112._DeadDialogue",
            "index": 4,
            "text": new GameText("I_will_return,_just_as_strong_as_before.")
        }),
        new DialogueLineBase(298, <DialogueLineModel>{
            "speaker": "Kattlekruk",
            "group": "SceneEvents_112._DeadDialogue",
            "index": 5,
            "text": new GameText("Defeated_by_a_mere_mortal...")
        }),
        new DialogueLineBase(299, <DialogueLineModel>{
            "speaker": "Kattlekruk",
            "group": "SceneEvents_112._DeadDialogue",
            "index": 6,
            "text": new GameText("The_other_Divinities_don't_need_to_know_about_this...")
        }),
        new DialogueLineBase(300, <DialogueLineModel>{
            "speaker": "Kattlekruk",
            "group": "SceneEvents_112._DeadDialogue",
            "index": 7,
            "text": new GameText("This_isn't_the_last_time_we_will_meet...")
        }),
        new DialogueLineBase(301, <DialogueLineModel>{
            "speaker": "Kattlekruk",
            "group": "SceneEvents_112._DeadDialogue",
            "index": 8,
            "text": new GameText("The_Sixth_World_awaits,_whether_now_or_later_it_is_inevitable...")
        }),
        new DialogueLineBase(302, <DialogueLineModel>{
            "speaker": "Kattlekruk",
            "group": "SceneEvents_112._DeadDialogue",
            "index": 9,
            "text": new GameText("You_stood_up_to_the_Divine_and..._lived...")
        }),
        new DialogueLineBase(303, <DialogueLineModel>{
            "speaker": "Kattlekruk",
            "group": "SceneEvents_112._DeadDialogue",
            "index": 10,
            "text": new GameText("This_wretched_place_is_perfect_for_an_unfeeling_soul_like_yours...")
        }),
        new DialogueLineBase(304, <DialogueLineModel>{
            "speaker": "Kattlekruk",
            "group": "SceneEvents_112._DeadDialogue",
            "index": 11,
            "text": new GameText("..._and_yet,_time_marches_on._You_too_will_succumb_to_a_greater_power_than_yourself.")
        }),
        new DialogueLineBase(305, <DialogueLineModel>{
            "speaker": "Kattlekruk",
            "group": "SceneEvents_112._DeadDialogue",
            "index": 12,
            "text": new GameText("An_outcome_most_unpredictable,_and_yet_I_feel_as_though_you_have_greater_things_ahead...")
        }),
        new DialogueLineBase(306, <DialogueLineModel>{
            "speaker": "Kattlekruk",
            "group": "SceneEvents_112._DeadDialogue",
            "index": 13,
            "text": new GameText("You_too_shall_meet_an_end_one_day...")
        }),
        new DialogueLineBase(307, <DialogueLineModel>{
            "speaker": "Kattlekruk",
            "group": "SceneEvents_112._DeadDialogue",
            "index": 14,
            "text": new GameText("I've_been_dead_before,_what's_a_2nd_time_to_a_divinity_like_myself?")
        }),
        new DialogueLineBase(308, <DialogueLineModel>{
            "speaker": "Kattlekruk",
            "group": "SceneEvents_112._DeadDialogue",
            "index": 15,
            "text": new GameText("It's_only_a_matter_of_time_before_I_add_your_skull_to_my_pile...")
        }),
        new DialogueLineBase(309, <DialogueLineModel>{
            "speaker": "Emperor",
            "group": "SceneEvents_136._DeadDialogue",
            "index": 0,
            "text": new GameText("You_win..._this_time...")
        }),
        new DialogueLineBase(310, <DialogueLineModel>{
            "speaker": "Emperor",
            "group": "SceneEvents_136._DeadDialogue",
            "index": 1,
            "text": new GameText("See_you_tomorrow._And_the_next_day,_and_the_next_day...")
        }),
        new DialogueLineBase(311, <DialogueLineModel>{
            "speaker": "Emperor",
            "group": "SceneEvents_136._DeadDialogue",
            "index": 2,
            "text": new GameText("Today_is_yours,_tomorrow_is_mine...")
        }),
        new DialogueLineBase(312, <DialogueLineModel>{
            "speaker": "Emperor",
            "group": "SceneEvents_136._DeadDialogue",
            "index": 3,
            "text": new GameText("Down_I_go...")
        }),
        new DialogueLineBase(313, <DialogueLineModel>{
            "speaker": "Emperor",
            "group": "SceneEvents_136._DeadDialogue",
            "index": 4,
            "text": new GameText("I'm_down,_but_never_out...")
        }),
        new DialogueLineBase(314, <DialogueLineModel>{
            "speaker": "Emperor",
            "group": "SceneEvents_136._DeadDialogue",
            "index": 5,
            "text": new GameText("You_won_the_battle,_but_not_the_war...")
        }),
        new DialogueLineBase(315, <DialogueLineModel>{
            "speaker": "Emperor",
            "group": "SceneEvents_136._DeadDialogue",
            "index": 6,
            "text": new GameText("I'll_only_get_stronger_with_each_defeat...")
        }),
        new DialogueLineBase(316, <DialogueLineModel>{
            "speaker": "Emperor",
            "group": "SceneEvents_136._DeadDialogue",
            "index": 7,
            "text": new GameText("This_isn't_the_last_time_we_will_meet...")
        }),
        new DialogueLineBase(317, <DialogueLineModel>{
            "speaker": "Emperor",
            "group": "SceneEvents_136._DeadDialogue",
            "index": 8,
            "text": new GameText("Enjoy_this_victory._One_day,_I_won't_go_down_so_easily...")
        }),
        new DialogueLineBase(318, <DialogueLineModel>{
            "speaker": "Emperor",
            "group": "SceneEvents_136._DeadDialogue",
            "index": 9,
            "text": new GameText("I_knew_I_recognizd_your_power_before...")
        }),
        new DialogueLineBase(319, <DialogueLineModel>{
            "speaker": "Emperor",
            "group": "SceneEvents_136._DeadDialogue",
            "index": 10,
            "text": new GameText("When_you_win,_you_learn_nothing...")
        }),
        new DialogueLineBase(320, <DialogueLineModel>{
            "speaker": "Emperor",
            "group": "SceneEvents_136._DeadDialogue",
            "index": 11,
            "text": new GameText("Hmmf._If_I_can't_stop_you,_perhaps_the_depths_will_drown_you_out...")
        }),
        new DialogueLineBase(321, <DialogueLineModel>{
            "speaker": "Emperor",
            "group": "SceneEvents_136._DeadDialogue",
            "index": 12,
            "text": new GameText("Is_this_all_I_am?_A_barrier_between_you_and_your_lust_for_bonuses...")
        }),
        new DialogueLineBase(322, <DialogueLineModel>{
            "speaker": "Emperor",
            "group": "SceneEvents_136._DeadDialogue",
            "index": 13,
            "text": new GameText("This_showdown_is_yours._The_next_one_will_be_mine...")
        }),
        new DialogueLineBase(323, <DialogueLineModel>{
            "speaker": "Emperor",
            "group": "SceneEvents_136._DeadDialogue",
            "index": 14,
            "text": new GameText("Well_fought,_I_thought_I_had_you_this_time...")
        }),
        new DialogueLineBase(324, <DialogueLineModel>{
            "speaker": "Emperor",
            "group": "SceneEvents_136._DeadDialogue",
            "index": 15,
            "text": new GameText("You'll_quit_eventually,_but_I_never_will...")
        }),
        new DialogueLineBase(325, <DialogueLineModel>{
            "speaker": "Emperor",
            "group": "SceneEvents_136._DeadDialogue",
            "index": 16,
            "text": new GameText("One_day_you'll_fight_me_for_the_last_time,_and_we_won't_even_know_it...")
        }),
        new DialogueLineBase(326, <DialogueLineModel>{
            "speaker": "Emperor",
            "group": "SceneEvents_136._DeadDialogue",
            "index": 17,
            "text": new GameText("Such_strength,_I'll_keep_that_in_mind_for_next_time...")
        }),
        new DialogueLineBase(327, <DialogueLineModel>{
            "speaker": "Emperor",
            "group": "SceneEvents_136._DeadDialogue",
            "index": 18,
            "text": new GameText("How_could_this_be?_The_Emperor..._falling_to_a_mere_peon...?")
        }),
        new DialogueLineBase(328, <DialogueLineModel>{
            "speaker": "King_Doot",
            "group": "SceneEvents_51._KingDootSays",
            "index": 0,
            "text": new GameText("Huh??_Who_dares_wake_me?")
        }),
        new DialogueLineBase(329, <DialogueLineModel>{
            "speaker": "King_Doot",
            "group": "SceneEvents_51._KingDootSays",
            "index": 1,
            "text": new GameText("Can't_a_guy_just_be_dead_for_5_minutes_anymore??")
        }),
        new DialogueLineBase(330, <DialogueLineModel>{
            "speaker": "King_Doot",
            "group": "SceneEvents_51._KingDootSays",
            "index": 2,
            "text": new GameText("Would_you_mind?_I'm_tryin'_to_be_dead_here!")
        }),
        new DialogueLineBase(331, <DialogueLineModel>{
            "speaker": "King_Doot",
            "group": "SceneEvents_51._KingDootSays",
            "index": 3,
            "text": new GameText("Well_sheet,_here_we_roll_again...")
        }),
        new DialogueLineBase(332, <DialogueLineModel>{
            "speaker": "King_Doot",
            "group": "SceneEvents_51._KingDootSays",
            "index": 4,
            "text": new GameText("Unless_you're_the_toilet_paper_delivery_man,_you_shouldn't_be_here")
        }),
        new DialogueLineBase(333, <DialogueLineModel>{
            "speaker": "King_Doot",
            "group": "SceneEvents_51._KingDootSays",
            "index": 5,
            "text": new GameText("Why_did_my_servants_build_my_tomb_to_be_so_obvious_to_activate...")
        }),
        new DialogueLineBase(334, <DialogueLineModel>{
            "speaker": "King_Doot",
            "group": "SceneEvents_51._KingDootSays",
            "index": 6,
            "text": new GameText("Still_don't_have_that_one_rare_drop_of_mine,_huh?")
        }),
        new DialogueLineBase(335, <DialogueLineModel>{
            "speaker": "King_Doot",
            "group": "SceneEvents_51._KingDootSays",
            "index": 7,
            "text": new GameText("Better_free_up_the_cheaper_seats,_cause_here_comes_a_Greek_Tragedy")
        }),
        new DialogueLineBase(336, <DialogueLineModel>{
            "speaker": "King_Doot",
            "group": "SceneEvents_51._KingDootSays",
            "index": 8,
            "text": new GameText("You're_lucky_I_wasn't_buried_with_my_Dragon_Scimi_or_Gmaul...")
        }),
        new DialogueLineBase(337, <DialogueLineModel>{
            "speaker": "King_Doot",
            "group": "SceneEvents_51._KingDootSays",
            "index": 9,
            "text": new GameText("Ah_don't_worry_about_my_flail,_you'll_love_being_dead!")
        }),
        new DialogueLineBase(338, <DialogueLineModel>{
            "speaker": "King_Doot",
            "group": "SceneEvents_51._KingDootSays",
            "index": 10,
            "text": new GameText("Better_free_up_the_cheaper_seats,_cause_here_comes_a_Greek_Tragedy")
        }),
        new DialogueLineBase(339, <DialogueLineModel>{
            "speaker": "King_Doot",
            "group": "SceneEvents_51._KingDootSays",
            "index": 11,
            "text": new GameText("Hope_you've_drunk_some_embalming_fluid_lately...")
        }),
        new DialogueLineBase(340, <DialogueLineModel>{
            "speaker": "King_Doot",
            "group": "SceneEvents_51._KingDootSays",
            "index": 12,
            "text": new GameText("Stop_coming_here,_it's_extremely_annoying!")
        }),
        new DialogueLineBase(341, <DialogueLineModel>{
            "speaker": "King_Doot",
            "group": "SceneEvents_51._KingDootSays",
            "index": 13,
            "text": new GameText("You_should've_uninstalled_while_you_still_had_the_chance...")
        }),
        new DialogueLineBase(342, <DialogueLineModel>{
            "speaker": "King_Doot",
            "group": "SceneEvents_51._KingDootSays",
            "index": 14,
            "text": new GameText("Hang_on,_let_me_equip_my_drop_rate_ring_before_I_kill_you...")
        }),
        new DialogueLineBase(343, <DialogueLineModel>{
            "speaker": "King_Doot",
            "group": "SceneEvents_51._KingDootSays",
            "index": 15,
            "text": new GameText("Ah..._time_to_farm_some_players!!")
        }),
        new DialogueLineBase(344, <DialogueLineModel>{
            "speaker": "King_Doot",
            "group": "SceneEvents_51._KingDootSays",
            "index": 16,
            "text": new GameText("Hope_you_have_your_insta_respawn_so_I_can_kill_you_twice!")
        }),
        new DialogueLineBase(345, <DialogueLineModel>{
            "speaker": "King_Doot",
            "group": "SceneEvents_51._KingDootSays",
            "index": 17,
            "text": new GameText("Ugh..._disturbed_once_again...")
        }),
        new DialogueLineBase(346, <DialogueLineModel>{
            "speaker": "King_Doot",
            "group": "SceneEvents_51._KingDootSays",
            "index": 18,
            "text": new GameText("Ugh..._disturbed_once_again...")
        }),
        new DialogueLineBase(347, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_312._customEvent_messagecrapOutside",
            "index": 0,
            "text": new GameText("2020_was_pretty_bad..._like,_wowwww._I_know_I'm_just_some_guy_in_his_room_you'll_probably_never_see,_but_lets_just_have_a_moment_together_here._@_(Name),_I_really_hope_you're_doing_ok,_even_if_'ok'_is_simply_getting_by_and_working_toward_something_far_in_the_future._@_Dont_lose_sight_of_whatever_you're_gunnin'_for,_it's_crazy_what's_possible_when_you_just_keep_your_head_up._Have_a_Great_holiday_Season,_enjoy_the_gems_\\_@_Love,_Santaflame2_")
        }),
        new DialogueLineBase(348, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_345._customBlock_ActionBlock",
            "index": 1,
            "text": new GameText("Nice_job_(Name),_I_deposited_the_750_balls_to_your_arcade!")
        }),
        new DialogueLineBase(349, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_345._customBlock_ActionBlock",
            "index": 2,
            "text": new GameText("Woah_there_(Name),_you_gotta_claim_the_rewards_in_order!")
        }),
        new DialogueLineBase(350, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_345._customBlock_ActionBlock",
            "index": 3,
            "text": new GameText("Yo_yo_hold_up_(Name)!_Sorry_to_slow_you_down,_but_I'm_gonna_need_you_to_wait_until_tomorrow_before_you_claim_the_next_reward!")
        }),
        new DialogueLineBase(351, <DialogueLineModel>{
            "speaker": "Mobile_Phone",
            "group": "ActorEvents_358._event_press",
            "index": 0,
            "text": new GameText("Yo_(Name),_IdleOn_is_now_available_on_iOS_devices!_Come_visit_me_from_any_iPhone_or_iPad_during_the_event_and_I'll_give_you_something_extra_special!")
        }),
        new DialogueLineBase(352, <DialogueLineModel>{
            "speaker": "Null_Nightmare",
            "group": "ActorEvents_575.init",
            "index": 4,
            "text": new GameText("Your_time_has_come._We_promise_to_make_this_painless..._wait,_you're_not_(Name)2,_our_apologies.")
        }),
        new DialogueLineBase(353, <DialogueLineModel>{
            "speaker": "Meritocracy_Meiser",
            "group": "ActorEvents_670._event_2",
            "index": 1,
            "text": new GameText("Let's_take_a_look..._@_Yes_sir,_that's_real_Demonflesh!_@_Congratulations_(Name),_you're_in!_Let_me_register_that_there_vote_for_ya._@_Come_back_every_Thursday_for_a_new_vote!")
        }),
        new DialogueLineBase(354, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_741._event_",
            "index": 1,
            "text": new GameText("Hey_(Name),_you're_after_a_new_Optical_Monocle?_You've_got_it!")
        }),
        new DialogueLineBase(355, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_91._event_Updating2",
            "index": 11,
            "text": new GameText("Glad_to_see_you_here_on_Steam_(Name)!_Hope_you're_having_a_fun_time,_enjoy_the_hat!")
        }),
        new DialogueLineBase(356, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "ActorEvents_91._event_Updating2",
            "index": 12,
            "text": new GameText("LOL_you_tell_'em_(Name)!_Now_if_only_it_would_give_me_the_dang_grandma_hat,_been_grinding_for_that_for_months...")
        }),
        new DialogueLineBase(357, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "Design_23_23_EveryScene.init",
            "index": 2,
            "text": new GameText("Dang_(Name),_you're_really_figuring_things_out_fast!_You_can_quickly_swap_between_your_players_using_the_PLAYERS_button!_Have_fun_specializing_all_your_characters_into_different_classes!")
        }),
        new DialogueLineBase(358, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "Design_23_23_EveryScene.init",
            "index": 3,
            "text": new GameText("Yooo_(Name)_you_made_it_to_Steam!_Here's_your_2000_Gems,_have_fun_dog")
        }),
        new DialogueLineBase(359, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_0.init",
            "index": 3,
            "text": new GameText("Wait_(Name),_go_back_to_town_and_get_your_quest_from_Scripticus!")
        }),
        new DialogueLineBase(360, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_0.init",
            "index": 4,
            "text": new GameText("Hey_(Name)_it's_me_again,_equip_those_boxing_gloves_you_just_made!_They'll_boost_your_Damage,_just_remember_to_craft_a_better_weapon_later.")
        }),
        new DialogueLineBase(361, <DialogueLineModel>{
            "speaker": "Lava_Flame2",
            "group": "SceneEvents_37._event_EveryNsecs",
            "index": 0,
            "text": new GameText("Sorry_(Name),_that_wasn't_exactly_4_coconut_thingies!_Leave_the_map,_come_back_in,_and_try_again!")
        })    
]
}
