import { BraveryFoeLineModel } from '../model/braveryFoeLineModel';
import { BraveryScriptModel } from '../model/braveryScriptModel';
import { GameText } from '../model/gameText';

export class BraveryScriptBase { constructor(public index: number, public data: BraveryScriptModel) { } }



export const initBraveryScriptRepo = () => {
    return [    
        new BraveryScriptBase(0, <BraveryScriptModel>{
            "foes": [
                {
                    "foe": new GameText("DIRTY_NAPKIN"),
                    "line": new GameText("Eww_gross_who_knows_where_that_thing_has_been")
                },
                {
                    "foe": new GameText("LIL_BABY_SPIDER"),
                    "line": new GameText("AAAHH_KILL_IT_KILL_IT")
                },
                {
                    "foe": new GameText("STRAW_SCARECROW"),
                    "line": new GameText("A_truly_intimidating_and_very_much_real_enemy_stood_before_me")
                },
                {
                    "foe": new GameText("DIM_NIGHTLIGHT"),
                    "line": new GameText("In_darkness_the_monsters_under_the_bed_thrive")
                },
                {
                    "foe": new GameText("BEDTIME_SHADOW"),
                    "line": new GameText("AAAAAAAAAHHHH_MONSTER")
                },
                {
                    "foe": new GameText("THE_1[_OF_GERMS"),
                    "line": new GameText("If_the_sanitizer_couldn't_get_them_what_chance_do_I_have")
                },
                {
                    "foe": new GameText("SLOW_ESCORT_NPC"),
                    "line": new GameText("WHY_CANT_YOU_MOVE_FASTER_YOU_FIEND")
                },
                {
                    "foe": new GameText("MONDAYS"),
                    "line": new GameText("You_haven't_stopped_bothering_me_since_first_grade")
                },
                {
                    "foe": new GameText("BROCCOLINI"),
                    "line": new GameText("Terrible_taste_and_pretentious_name,_I_HATE_YOU")
                },
                {
                    "foe": new GameText("POP_SONG"),
                    "line": new GameText("I_don't_care_how_many_people_like_it,_it_sucks!!!")
                },
                {
                    "foe": new GameText("DOLL_TOY"),
                    "line": new GameText("The_lamest_of_all_toys,_action_figure_gang_for_life!")
                },
                {
                    "foe": new GameText("INSIDE_OUT_SOCK"),
                    "line": new GameText("I_nearly_lost_my_mind_fixing_you_every_day")
                },
                {
                    "foe": new GameText("MILKLESS_CEREAL"),
                    "line": new GameText("Truly_a_horrendous_sight_to_behold_on_weekend_morning")
                },
                {
                    "foe": new GameText("EXCESS_CALORIES"),
                    "line": new GameText("Why_must_you_take_such_a_hideous_form_upon_my_body?")
                },
                {
                    "foe": new GameText("SLIGHTLY_SHORT_LEG"),
                    "line": new GameText("You_FIEND,_you_ALWAYS_make_the_chair_wobble_uncontrolably")
                },
                {
                    "foe": new GameText("MUMBLE_RAPPER"),
                    "line": new GameText("What_are_you_even_SAYING???")
                },
                {
                    "foe": new GameText("VENTRILAKWIST"),
                    "line": new GameText("Speaking_without_moving_your_mouth_should_be_illegal")
                },
                {
                    "foe": new GameText("SPELLING_TEST_RESULT"),
                    "line": new GameText("An_F?_Noooooooo!")
                },
                {
                    "foe": new GameText("AIRPLANE_BABY"),
                    "line": new GameText("SHUT_UP_SHUT_UPPPPPP")
                },
                {
                    "foe": new GameText("SPECIFIC_CROW"),
                    "line": new GameText("Grrr,_the_one_that_stole_my_food_Sunday_March_11th_2007...")
                },
                {
                    "foe": new GameText("CLOWN"),
                    "line": new GameText("Huh?_I_wasn't_afraid_of_clowns,_I_loved_clowns!")
                },
                {
                    "foe": new GameText("ABSENCE_OF_CLOWNS"),
                    "line": new GameText("NOOOOOOOOOOOOOOOOoooooo!")
                },
                {
                    "foe": new GameText("DISCORD_CHAT_FLEX"),
                    "line": new GameText("Terrible,_just_terrible...")
                },
                {
                    "foe": new GameText("VIDEO_GAMES"),
                    "line": new GameText("The_worst_media_form!_You_poison_our_youth!")
                },
                {
                    "foe": new GameText(";]_BORED_GAMER_1"),
                    "line": new GameText("It's_been_a_while_since_the_last_update,_they_have_formed_an_army")
                }
            ],
            "defeat": [
                new GameText("So_you_as_well_have_an_undying_lust_for_battle,_I_wish_you_could've_fought_with_me_in_my_final_hour..."),
                new GameText("Fighting_to_the_bitter_end,_we_really_did_make_the_best_of_this_test_known_as_life..."),
                new GameText("A_weaker_gamer_would_have_run_at_some_point,_but_I'm_glad_to_know_at_least_you_would've_stayed_with_me!"),
                new GameText("..._and_when_the_dust_settled_there_were_no_bonuses_kept,_just_an_everlasting_idea_of_bravery."),
                new GameText("I_always_said_I'd_rather_live_by_what_I_live_by_than_die_when_I'm_fine"),
                new GameText("So_there_you_have_it,_that's_the_story!_I_tried_so_hard,_and_got_so_far,_but,_well_you_know_how_it_ended..."),
                new GameText("Ah_don't_feel_too_bad_for_me!_I'm_a_master_mental_gymnast,_I_already_see_the_loss_as_a_win!"),
                new GameText("I..._lost?_I_guess_I_only_thought_about_the_good_times,_I_forgot_that's_how_it_ended..."),
                new GameText("Wait_no_no,_that's_not_how_it_went..._I_must_have_been_thinking_about_a_friend,_I_would_never_have_lost_like_that!"),
                new GameText("Well,_that's_my_story!_Standing_up_against_true_evil_with_honor,_bonuses_be_darned!")
            ],
            "fled": [
                new GameText("Maybe_when_I_was_younger,_before_I_came_to_understand_the_virtue_of_bravery..."),
                new GameText("You_really_think_running_was_an_option?_To_abandon_the_fight,_all_for_a_few_bonuses?"),
                new GameText("Huh,_well_uh,_I_never_actually_considered_running_away..._probably_why_I_have_a_monument_and_you_don't!"),
                new GameText("No_no,_that's_not_how_MY_story_ended,_but_I_suppose_everyone_has_their_own_story_to_tell..."),
                new GameText("Well_that's_not_how_MY_story_ended,_but_I_suppose_everyone_has_their_own_story_to_tell..."),
                new GameText("No_wonder_I_was_left_to_fend_for_myself,_everyone_always_thinks_to_run_in_the_face_of_trouble..."),
                new GameText("Ah,_you_didn't_think_I'd_want_to_risk_it_eh?_Even_just_one_more_fight?"),
                new GameText("All_the_bonuses_in_the_world_wouldn't_have_convinced_me_of_running!"),
                new GameText("The_bonuses_may_be_comforting_now,_but_I_wouldn't_be_able_to_live_with_a_guilty_conscience..."),
                new GameText("Run_away?_Bah,_just_the_thought..._maybe_next_time_you'll_stand_by_me_'till_the_end!"),
                new GameText("I_would_never_run,_but_go_ahead_and_keep_your_crummy_bonuses..._they're_worthless_compared_to_the_glory_of_battle!"),
                new GameText("I'm_not_surprised_your_mind_thinks_to_flee..._you_weren't_the_only_one_who_left_me_to_perish!"),
                new GameText("Ugh,_It's_always_about_bonuses_these_days..._no_one_is_in_it_for_the_glory_like_me!"),
                new GameText("No_wonder_I_had_to_fight_alone,_all_you_gamers_think_about_is_running_away!"),
                new GameText("I_think_I_had_one_more_fight_in_me,_but_that's_a_story_for_a_different_day..."),
                new GameText("I_think_I_had_one_more_fight_in_me,_but_that's_a_story_for_a_different_day..."),
                new GameText("I_couldn't_disagree_more,_but_I_know_bonuses_mean_so_much_to_so_many..."),
                new GameText("You_would_rather_I_run_than_be_brave?_I_mean_yea,_you_get_to_keep_all_those_bonuses_forever..._but_still!"),
                new GameText("You_would_rather_I_run_than_be_brave?_I_mean_yea,_you_get_to_keep_all_those_bonuses_forever..._but_still!"),
                new GameText("You_would_rather_I_run_than_be_brave?_I_mean_yea,_you_get_to_keep_all_those_bonuses_forever..._but_still!")
            ]
        })    
]
}
