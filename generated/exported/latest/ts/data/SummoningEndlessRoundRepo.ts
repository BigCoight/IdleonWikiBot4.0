import { GameText } from '../model/gameText';
import { SummoningEndlessRoundModel } from '../model/summoningEndlessRoundModel';

export class SummoningEndlessRoundBase { constructor(public index: number, public data: SummoningEndlessRoundModel) { } }



export const initSummoningEndlessRoundRepo = () => {
    return [    
        new SummoningEndlessRoundBase(0, <SummoningEndlessRoundModel>{
            "index": 0,
            "winBonus": 20,
            "amount": 1,
            "modifier": new GameText("Extra_Time"),
            "modifierDescription": new GameText("I've_doubled_our_health_points_so we_can_play_longer.")
        }),
        new SummoningEndlessRoundBase(1, <SummoningEndlessRoundModel>{
            "index": 1,
            "winBonus": 21,
            "amount": 3,
            "modifier": new GameText("Fair_Play"),
            "modifierDescription": new GameText("No_lane_stacking!_When_you_hurt_me, all_your_units_in_that_lane take_damage.")
        }),
        new SummoningEndlessRoundBase(2, <SummoningEndlessRoundModel>{
            "index": 2,
            "winBonus": 22,
            "amount": 1,
            "modifier": new GameText("Fast_Forward"),
            "modifierDescription": new GameText("All_of_our_units,_yours_and mine,_move_at_170%_speed.")
        }),
        new SummoningEndlessRoundBase(3, <SummoningEndlessRoundModel>{
            "index": 3,
            "winBonus": 23,
            "amount": 12,
            "modifier": new GameText("Invincibility"),
            "modifierDescription": new GameText("Just_let_me_play_my_units,_I_will forfeit_one_health_each_time,_but you_must_deal_the_final_blow.")
        }),
        new SummoningEndlessRoundBase(4, <SummoningEndlessRoundModel>{
            "index": 4,
            "winBonus": 24,
            "amount": 1,
            "modifier": new GameText("Extra_Time"),
            "modifierDescription": new GameText("I've_doubled_our_health_points_so we_can_play_longer.")
        }),
        new SummoningEndlessRoundBase(5, <SummoningEndlessRoundModel>{
            "index": 5,
            "winBonus": 26,
            "amount": 7,
            "modifier": new GameText("Slow_Motion"),
            "modifierDescription": new GameText("All_units,_both_yours_and_my own,_move_at_60%_speed.")
        }),
        new SummoningEndlessRoundBase(6, <SummoningEndlessRoundModel>{
            "index": 6,
            "winBonus": 22,
            "amount": 2,
            "modifier": new GameText("Fair_Play"),
            "modifierDescription": new GameText("No_lane_stacking!_When_you_hurt_me, all_your_units_in_that_lane take_damage.")
        }),
        new SummoningEndlessRoundBase(7, <SummoningEndlessRoundModel>{
            "index": 7,
            "winBonus": 21,
            "amount": 4,
            "modifier": new GameText("Invincibility"),
            "modifierDescription": new GameText("Just_let_me_play_my_units,_I_will forfeit_one_health_each_time,_but you_must_deal_the_final_blow.")
        }),
        new SummoningEndlessRoundBase(8, <SummoningEndlessRoundModel>{
            "index": 8,
            "winBonus": 23,
            "amount": 15,
            "modifier": new GameText("Offsides_Rule"),
            "modifierDescription": new GameText("When_you_hurt_me,_all_your_minions beyond_the_midfield_perish.")
        }),
        new SummoningEndlessRoundBase(9, <SummoningEndlessRoundModel>{
            "index": 9,
            "winBonus": 28,
            "amount": 3,
            "modifier": new GameText("Triple_Overtime"),
            "modifierDescription": new GameText("Ten_times_the_health_points._I_wanna see_your_deck's_lategame_viability.")
        }),
        new SummoningEndlessRoundBase(10, <SummoningEndlessRoundModel>{
            "index": 10,
            "winBonus": 24,
            "amount": 1,
            "modifier": new GameText("Zerg_Surprise"),
            "modifierDescription": new GameText("You_best_be_ready,_I'm_playing_all my_minions_on_turn_1!")
        }),
        new SummoningEndlessRoundBase(11, <SummoningEndlessRoundModel>{
            "index": 11,
            "winBonus": 25,
            "amount": 4,
            "modifier": new GameText("Uno_Draw_7"),
            "modifierDescription": new GameText("You're_playing_with_a_7_card_hand. It's_more_fun_this_way,_trust me_you'll_love_it!")
        }),
        new SummoningEndlessRoundBase(12, <SummoningEndlessRoundModel>{
            "index": 12,
            "winBonus": 23,
            "amount": 18,
            "modifier": new GameText("Glass_Cannon"),
            "modifierDescription": new GameText("You_have_but_a_single_health point,_as_do_I.")
        }),
        new SummoningEndlessRoundBase(13, <SummoningEndlessRoundModel>{
            "index": 13,
            "winBonus": 22,
            "amount": 2,
            "modifier": new GameText("Truce"),
            "modifierDescription": new GameText("No_mods,_no_effects,_no_tricks. I_want_a_proper_match_this_time.")
        }),
        new SummoningEndlessRoundBase(14, <SummoningEndlessRoundModel>{
            "index": 14,
            "winBonus": 21,
            "amount": 4,
            "modifier": new GameText("Offsides_Rule"),
            "modifierDescription": new GameText("When_you_hurt_me,_all_your_minions beyond_the_midfield_perish.")
        }),
        new SummoningEndlessRoundBase(15, <SummoningEndlessRoundModel>{
            "index": 15,
            "winBonus": 31,
            "amount": 3,
            "modifier": new GameText("Fast_Forward"),
            "modifierDescription": new GameText("All_of_our_units,_yours_and mine,_move_at_170%_speed.")
        }),
        new SummoningEndlessRoundBase(16, <SummoningEndlessRoundModel>{
            "index": 16,
            "winBonus": 29,
            "amount": 2,
            "modifier": new GameText("Invincibility"),
            "modifierDescription": new GameText("Just_let_me_play_my_units,_I_will forfeit_one_health_each_time,_but you_must_deal_the_final_blow.")
        }),
        new SummoningEndlessRoundBase(17, <SummoningEndlessRoundModel>{
            "index": 17,
            "winBonus": 30,
            "amount": 2,
            "modifier": new GameText("Fair_Play"),
            "modifierDescription": new GameText("No_lane_stacking!_When_you_hurt_me, all_your_units_in_that_lane take_damage.")
        }),
        new SummoningEndlessRoundBase(18, <SummoningEndlessRoundModel>{
            "index": 18,
            "winBonus": 24,
            "amount": 2,
            "modifier": new GameText("Glass_Cannon"),
            "modifierDescription": new GameText("You_have_but_a_single_health point,_as_do_I.")
        }),
        new SummoningEndlessRoundBase(19, <SummoningEndlessRoundModel>{
            "index": 19,
            "winBonus": 23,
            "amount": 20,
            "modifier": new GameText("Triple_Overtime"),
            "modifierDescription": new GameText("Ten_times_the_health_points._I_wanna see_your_deck's_lategame_viability.")
        }),
        new SummoningEndlessRoundBase(20, <SummoningEndlessRoundModel>{
            "index": 20,
            "winBonus": 25,
            "amount": 5,
            "modifier": new GameText("Zerg_Surprise"),
            "modifierDescription": new GameText("You_best_be_ready,_I'm_playing_all my_minions_on_turn_1!")
        }),
        new SummoningEndlessRoundBase(21, <SummoningEndlessRoundModel>{
            "index": 21,
            "winBonus": 28,
            "amount": 4,
            "modifier": new GameText("Extra_Time"),
            "modifierDescription": new GameText("I've_doubled_our_health_points_so we_can_play_longer.")
        }),
        new SummoningEndlessRoundBase(22, <SummoningEndlessRoundModel>{
            "index": 22,
            "winBonus": 23,
            "amount": 24,
            "modifier": new GameText("Uno_Draw_7"),
            "modifierDescription": new GameText("You're_playing_with_a_7_card_hand. It's_more_fun_this_way,_trust me_you'll_love_it!")
        }),
        new SummoningEndlessRoundBase(23, <SummoningEndlessRoundModel>{
            "index": 23,
            "winBonus": 21,
            "amount": 4,
            "modifier": new GameText("Invincibility"),
            "modifierDescription": new GameText("Just_let_me_play_my_units,_I_will forfeit_one_health_each_time,_but you_must_deal_the_final_blow.")
        }),
        new SummoningEndlessRoundBase(24, <SummoningEndlessRoundModel>{
            "index": 24,
            "winBonus": 20,
            "amount": 1,
            "modifier": new GameText("Fast_Forward"),
            "modifierDescription": new GameText("All_of_our_units,_yours_and mine,_move_at_170%_speed.")
        }),
        new SummoningEndlessRoundBase(25, <SummoningEndlessRoundModel>{
            "index": 25,
            "winBonus": 22,
            "amount": 2,
            "modifier": new GameText("Offsides_Rule"),
            "modifierDescription": new GameText("When_you_hurt_me,_all_your_minions beyond_the_midfield_perish.")
        }),
        new SummoningEndlessRoundBase(26, <SummoningEndlessRoundModel>{
            "index": 26,
            "winBonus": 30,
            "amount": 3,
            "modifier": new GameText("Glass_Cannon"),
            "modifierDescription": new GameText("You_have_but_a_single_health point,_as_do_I.")
        }),
        new SummoningEndlessRoundBase(27, <SummoningEndlessRoundModel>{
            "index": 27,
            "winBonus": 27,
            "amount": 5,
            "modifier": new GameText("Slow_Motion"),
            "modifierDescription": new GameText("All_units,_both_yours_and_my own,_move_at_60%_speed.")
        }),
        new SummoningEndlessRoundBase(28, <SummoningEndlessRoundModel>{
            "index": 28,
            "winBonus": 26,
            "amount": 9,
            "modifier": new GameText("Invincibility"),
            "modifierDescription": new GameText("Just_let_me_play_my_units,_I_will forfeit_one_health_each_time,_but you_must_deal_the_final_blow.")
        }),
        new SummoningEndlessRoundBase(29, <SummoningEndlessRoundModel>{
            "index": 29,
            "winBonus": 23,
            "amount": 26,
            "modifier": new GameText("Zerg_Surprise"),
            "modifierDescription": new GameText("You_best_be_ready,_I'm_playing_all my_minions_on_turn_1!")
        }),
        new SummoningEndlessRoundBase(30, <SummoningEndlessRoundModel>{
            "index": 30,
            "winBonus": 25,
            "amount": 5,
            "modifier": new GameText("Fair_Play"),
            "modifierDescription": new GameText("No_lane_stacking!_When_you_hurt_me, all_your_units_in_that_lane take_damage.")
        }),
        new SummoningEndlessRoundBase(31, <SummoningEndlessRoundModel>{
            "index": 31,
            "winBonus": 21,
            "amount": 5,
            "modifier": new GameText("Triple_Overtime"),
            "modifierDescription": new GameText("Ten_times_the_health_points._I_wanna see_your_deck's_lategame_viability.")
        }),
        new SummoningEndlessRoundBase(32, <SummoningEndlessRoundModel>{
            "index": 32,
            "winBonus": 29,
            "amount": 3,
            "modifier": new GameText("Truce"),
            "modifierDescription": new GameText("No_mods,_no_effects,_no_tricks. I_want_a_proper_match_this_time.")
        }),
        new SummoningEndlessRoundBase(33, <SummoningEndlessRoundModel>{
            "index": 33,
            "winBonus": 24,
            "amount": 1,
            "modifier": new GameText("Extra_Time"),
            "modifierDescription": new GameText("I've_doubled_our_health_points_so we_can_play_longer.")
        }),
        new SummoningEndlessRoundBase(34, <SummoningEndlessRoundModel>{
            "index": 34,
            "winBonus": 28,
            "amount": 5,
            "modifier": new GameText("Invincibility"),
            "modifierDescription": new GameText("Just_let_me_play_my_units,_I_will forfeit_one_health_each_time,_but you_must_deal_the_final_blow.")
        }),
        new SummoningEndlessRoundBase(35, <SummoningEndlessRoundModel>{
            "index": 35,
            "winBonus": 27,
            "amount": 8,
            "modifier": new GameText("Glass_Cannon"),
            "modifierDescription": new GameText("You_have_but_a_single_health point,_as_do_I.")
        }),
        new SummoningEndlessRoundBase(36, <SummoningEndlessRoundModel>{
            "index": 36,
            "winBonus": 22,
            "amount": 2,
            "modifier": new GameText("Fast_Forward"),
            "modifierDescription": new GameText("All_of_our_units,_yours_and mine,_move_at_170%_speed.")
        }),
        new SummoningEndlessRoundBase(37, <SummoningEndlessRoundModel>{
            "index": 37,
            "winBonus": 25,
            "amount": 6,
            "modifier": new GameText("Fair_Play"),
            "modifierDescription": new GameText("No_lane_stacking!_When_you_hurt_me, all_your_units_in_that_lane take_damage.")
        }),
        new SummoningEndlessRoundBase(38, <SummoningEndlessRoundModel>{
            "index": 38,
            "winBonus": 23,
            "amount": 30,
            "modifier": new GameText("Uno_Draw_7"),
            "modifierDescription": new GameText("You're_playing_with_a_7_card_hand. It's_more_fun_this_way,_trust me_you'll_love_it!")
        }),
        new SummoningEndlessRoundBase(39, <SummoningEndlessRoundModel>{
            "index": 39,
            "winBonus": 31,
            "amount": 3,
            "modifier": new GameText("Triple_Overtime"),
            "modifierDescription": new GameText("Ten_times_the_health_points._I_wanna see_your_deck's_lategame_viability.")
        })    
]
}
