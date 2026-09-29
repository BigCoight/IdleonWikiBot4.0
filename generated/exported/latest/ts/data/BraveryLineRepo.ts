import { BraveryLineModel } from '../model/braveryLineModel';
import { GameText } from '../model/gameText';

export class BraveryLineBase { constructor(public index: number, public data: BraveryLineModel) { } }



export const initBraveryLineRepo = () => {
    return [    
        new BraveryLineBase(0, <BraveryLineModel>{
            "kind": "defeat",
            "index": 0,
            "text": new GameText("So_you_as_well_have_an_undying_lust_for_battle,_I_wish_you_could've_fought_with_me_in_my_final_hour...")
        }),
        new BraveryLineBase(1, <BraveryLineModel>{
            "kind": "defeat",
            "index": 1,
            "text": new GameText("Fighting_to_the_bitter_end,_we_really_did_make_the_best_of_this_test_known_as_life...")
        }),
        new BraveryLineBase(2, <BraveryLineModel>{
            "kind": "defeat",
            "index": 2,
            "text": new GameText("A_weaker_gamer_would_have_run_at_some_point,_but_I'm_glad_to_know_at_least_you_would've_stayed_with_me!")
        }),
        new BraveryLineBase(3, <BraveryLineModel>{
            "kind": "defeat",
            "index": 3,
            "text": new GameText("..._and_when_the_dust_settled_there_were_no_bonuses_kept,_just_an_everlasting_idea_of_bravery.")
        }),
        new BraveryLineBase(4, <BraveryLineModel>{
            "kind": "defeat",
            "index": 4,
            "text": new GameText("I_always_said_I'd_rather_live_by_what_I_live_by_than_die_when_I'm_fine")
        }),
        new BraveryLineBase(5, <BraveryLineModel>{
            "kind": "defeat",
            "index": 5,
            "text": new GameText("So_there_you_have_it,_that's_the_story!_I_tried_so_hard,_and_got_so_far,_but,_well_you_know_how_it_ended...")
        }),
        new BraveryLineBase(6, <BraveryLineModel>{
            "kind": "defeat",
            "index": 6,
            "text": new GameText("Ah_don't_feel_too_bad_for_me!_I'm_a_master_mental_gymnast,_I_already_see_the_loss_as_a_win!")
        }),
        new BraveryLineBase(7, <BraveryLineModel>{
            "kind": "defeat",
            "index": 7,
            "text": new GameText("I..._lost?_I_guess_I_only_thought_about_the_good_times,_I_forgot_that's_how_it_ended...")
        }),
        new BraveryLineBase(8, <BraveryLineModel>{
            "kind": "defeat",
            "index": 8,
            "text": new GameText("Wait_no_no,_that's_not_how_it_went..._I_must_have_been_thinking_about_a_friend,_I_would_never_have_lost_like_that!")
        }),
        new BraveryLineBase(9, <BraveryLineModel>{
            "kind": "defeat",
            "index": 9,
            "text": new GameText("Well,_that's_my_story!_Standing_up_against_true_evil_with_honor,_bonuses_be_darned!")
        }),
        new BraveryLineBase(10, <BraveryLineModel>{
            "kind": "fled",
            "index": 0,
            "text": new GameText("Maybe_when_I_was_younger,_before_I_came_to_understand_the_virtue_of_bravery...")
        }),
        new BraveryLineBase(11, <BraveryLineModel>{
            "kind": "fled",
            "index": 1,
            "text": new GameText("You_really_think_running_was_an_option?_To_abandon_the_fight,_all_for_a_few_bonuses?")
        }),
        new BraveryLineBase(12, <BraveryLineModel>{
            "kind": "fled",
            "index": 2,
            "text": new GameText("Huh,_well_uh,_I_never_actually_considered_running_away..._probably_why_I_have_a_monument_and_you_don't!")
        }),
        new BraveryLineBase(13, <BraveryLineModel>{
            "kind": "fled",
            "index": 3,
            "text": new GameText("No_no,_that's_not_how_MY_story_ended,_but_I_suppose_everyone_has_their_own_story_to_tell...")
        }),
        new BraveryLineBase(14, <BraveryLineModel>{
            "kind": "fled",
            "index": 4,
            "text": new GameText("Well_that's_not_how_MY_story_ended,_but_I_suppose_everyone_has_their_own_story_to_tell...")
        }),
        new BraveryLineBase(15, <BraveryLineModel>{
            "kind": "fled",
            "index": 5,
            "text": new GameText("No_wonder_I_was_left_to_fend_for_myself,_everyone_always_thinks_to_run_in_the_face_of_trouble...")
        }),
        new BraveryLineBase(16, <BraveryLineModel>{
            "kind": "fled",
            "index": 6,
            "text": new GameText("Ah,_you_didn't_think_I'd_want_to_risk_it_eh?_Even_just_one_more_fight?")
        }),
        new BraveryLineBase(17, <BraveryLineModel>{
            "kind": "fled",
            "index": 7,
            "text": new GameText("All_the_bonuses_in_the_world_wouldn't_have_convinced_me_of_running!")
        }),
        new BraveryLineBase(18, <BraveryLineModel>{
            "kind": "fled",
            "index": 8,
            "text": new GameText("The_bonuses_may_be_comforting_now,_but_I_wouldn't_be_able_to_live_with_a_guilty_conscience...")
        }),
        new BraveryLineBase(19, <BraveryLineModel>{
            "kind": "fled",
            "index": 9,
            "text": new GameText("Run_away?_Bah,_just_the_thought..._maybe_next_time_you'll_stand_by_me_'till_the_end!")
        }),
        new BraveryLineBase(20, <BraveryLineModel>{
            "kind": "fled",
            "index": 10,
            "text": new GameText("I_would_never_run,_but_go_ahead_and_keep_your_crummy_bonuses..._they're_worthless_compared_to_the_glory_of_battle!")
        }),
        new BraveryLineBase(21, <BraveryLineModel>{
            "kind": "fled",
            "index": 11,
            "text": new GameText("I'm_not_surprised_your_mind_thinks_to_flee..._you_weren't_the_only_one_who_left_me_to_perish!")
        }),
        new BraveryLineBase(22, <BraveryLineModel>{
            "kind": "fled",
            "index": 12,
            "text": new GameText("Ugh,_It's_always_about_bonuses_these_days..._no_one_is_in_it_for_the_glory_like_me!")
        }),
        new BraveryLineBase(23, <BraveryLineModel>{
            "kind": "fled",
            "index": 13,
            "text": new GameText("No_wonder_I_had_to_fight_alone,_all_you_gamers_think_about_is_running_away!")
        }),
        new BraveryLineBase(24, <BraveryLineModel>{
            "kind": "fled",
            "index": 14,
            "text": new GameText("I_think_I_had_one_more_fight_in_me,_but_that's_a_story_for_a_different_day...")
        }),
        new BraveryLineBase(25, <BraveryLineModel>{
            "kind": "fled",
            "index": 15,
            "text": new GameText("I_think_I_had_one_more_fight_in_me,_but_that's_a_story_for_a_different_day...")
        }),
        new BraveryLineBase(26, <BraveryLineModel>{
            "kind": "fled",
            "index": 16,
            "text": new GameText("I_couldn't_disagree_more,_but_I_know_bonuses_mean_so_much_to_so_many...")
        }),
        new BraveryLineBase(27, <BraveryLineModel>{
            "kind": "fled",
            "index": 17,
            "text": new GameText("You_would_rather_I_run_than_be_brave?_I_mean_yea,_you_get_to_keep_all_those_bonuses_forever..._but_still!")
        }),
        new BraveryLineBase(28, <BraveryLineModel>{
            "kind": "fled",
            "index": 18,
            "text": new GameText("You_would_rather_I_run_than_be_brave?_I_mean_yea,_you_get_to_keep_all_those_bonuses_forever..._but_still!")
        }),
        new BraveryLineBase(29, <BraveryLineModel>{
            "kind": "fled",
            "index": 19,
            "text": new GameText("You_would_rather_I_run_than_be_brave?_I_mean_yea,_you_get_to_keep_all_those_bonuses_forever..._but_still!")
        })    
]
}
