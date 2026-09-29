import { ActionTypeEnum } from '../enum/actionTypeEnum';
import { GameText } from '../model/gameText';
import { WeeklyBossActionModel } from '../model/weeklyBossActionModel';

export class WeeklyBossActionBase { constructor(public index: number, public data: WeeklyBossActionModel) { } }



export const initWeeklyBossActionRepo = () => {
    return [    
        new WeeklyBossActionBase(0, <WeeklyBossActionModel>{
            "actionType": ActionTypeEnum.Attack,
            "description": new GameText("_You_steady_your_nerves_and_strike_the_boss_directly,_dealing_{_damage"),
            "scaling": 1,
            "max": 1000,
            "key": "none"
        }),
        new WeeklyBossActionBase(1, <WeeklyBossActionModel>{
            "actionType": ActionTypeEnum.Buff,
            "description": new GameText("_You_drop_your_weapon,_drawing_attention_and_allowing_the_next_ATTACK_to_deal_{%_more_damage"),
            "scaling": 1,
            "max": 150,
            "key": "a"
        }),
        new WeeklyBossActionBase(2, <WeeklyBossActionModel>{
            "actionType": ActionTypeEnum.Buff,
            "description": new GameText("_You_tell_the_others_of_a_new_technique,_so_every_ATTACK_in_the_future_deals_{%_more_damage"),
            "scaling": 0.5,
            "max": 60,
            "key": "b"
        }),
        new WeeklyBossActionBase(3, <WeeklyBossActionModel>{
            "actionType": ActionTypeEnum.Misc,
            "description": new GameText("_Tired_and_slightly_agitated,_you_take_a_tea_drinking_break,_giving_+{%_Class_EXP_for_all_characters."),
            "scaling": 1,
            "max": 30,
            "key": "c"
        }),
        new WeeklyBossActionBase(4, <WeeklyBossActionModel>{
            "actionType": ActionTypeEnum.Attack,
            "description": new GameText("_You_burn_their_skin,_dealing_{_damage._This_exact_damage_re-triggers_each_time_an_ATTACK_is_chosen."),
            "scaling": 1,
            "max": 400,
            "key": "d"
        }),
        new WeeklyBossActionBase(5, <WeeklyBossActionModel>{
            "actionType": ActionTypeEnum.Buff,
            "description": new GameText("_You_conjure_a_friendly_spirit,_which_boosts_all_damage_dealt_to_boss_by_{%"),
            "scaling": 1,
            "max": 40,
            "key": "e"
        }),
        new WeeklyBossActionBase(6, <WeeklyBossActionModel>{
            "actionType": ActionTypeEnum.Attack,
            "description": new GameText("_You_clamp_a_cursed_ring_to_their_toe,_dealing_{_damage_now_and_each_time_a_BUFF_is_cast_in_the_future."),
            "scaling": 1,
            "max": 250,
            "key": "k"
        }),
        new WeeklyBossActionBase(7, <WeeklyBossActionModel>{
            "actionType": ActionTypeEnum.Attack,
            "description": new GameText("_Dual_wielding_the_next_characters_weapon,_you_deal_{_damage,_but_the_next_char_can't_choose_ATTACK."),
            "scaling": 1.5,
            "max": 1500,
            "key": "f"
        }),
        new WeeklyBossActionBase(8, <WeeklyBossActionModel>{
            "actionType": ActionTypeEnum.Misc,
            "description": new GameText("_You_add_extra_chilly_cheese_to_everyone's_hotdogs_outside_the_fight,_giving_+{%_DMG_to_all_characters"),
            "scaling": 1,
            "max": 10,
            "key": "g"
        }),
        new WeeklyBossActionBase(9, <WeeklyBossActionModel>{
            "actionType": ActionTypeEnum.Attack,
            "description": new GameText("_You_just_start_randomly_grabbing_weapons,_dealing_{_damage,_but_the_next_2_chars_can't_choose_ATTACK."),
            "scaling": 1.5,
            "max": 2500,
            "key": "f"
        }),
        new WeeklyBossActionBase(10, <WeeklyBossActionModel>{
            "actionType": ActionTypeEnum.Buff,
            "description": new GameText("_You_cast_a_gross_but_effective_fog,_increasing_all_damage_by_{%,_but_the_next_char_can't_choose_BUFF."),
            "scaling": 1.5,
            "max": 120,
            "key": "h"
        }),
        new WeeklyBossActionBase(11, <WeeklyBossActionModel>{
            "actionType": ActionTypeEnum.Attack,
            "description": new GameText("_You_trip_and_fall_dealing_{_damage_lmao,_but_the_boss's_HP_gets_set_to_30%_from_laughing_so_hard."),
            "scaling": 1,
            "max": 0,
            "key": "none"
        }),
        new WeeklyBossActionBase(12, <WeeklyBossActionModel>{
            "actionType": ActionTypeEnum.Buff,
            "description": new GameText("_You_align_the_energy_in_the_air,_so_that_the_next_BUFF_is_2x_more_powerful,_except_for_this_one._No_4x_for_you."),
            "scaling": 0,
            "max": 1,
            "key": "i"
        }),
        new WeeklyBossActionBase(13, <WeeklyBossActionModel>{
            "actionType": ActionTypeEnum.Buff,
            "description": new GameText("_You_create_a_portal_to_the_'oof_owie'_dimension,_so_that_whatever_damage_hits_the_boss_next_is_doubled."),
            "scaling": 0,
            "max": 1,
            "key": "j"
        }),
        new WeeklyBossActionBase(14, <WeeklyBossActionModel>{
            "actionType": ActionTypeEnum.Misc,
            "description": new GameText("_You_notice_a_trophy_on_the_ground,_and_run_to_pick_it_up_instead_of_attacking."),
            "scaling": 0,
            "max": 1,
            "key": "none"
        }),
        new WeeklyBossActionBase(15, <WeeklyBossActionModel>{
            "actionType": ActionTypeEnum.Attack,
            "description": new GameText("_Deal_{_damage_for_each_previous_ATTACK_cast._If_3_or_more,_rewind_a_character_and_reset_number_of_casts"),
            "scaling": 1,
            "max": 650,
            "key": "none"
        }),
        new WeeklyBossActionBase(16, <WeeklyBossActionModel>{
            "actionType": ActionTypeEnum.Buff,
            "description": new GameText("_Boost_all_damage_by_{%_for_each_previous_BUFF_cast._If_3_or_more,_rewind_a_character_and_reset_number_of_casts"),
            "scaling": 1,
            "max": 25,
            "key": "e"
        }),
        new WeeklyBossActionBase(17, <WeeklyBossActionModel>{
            "actionType": ActionTypeEnum.Misc,
            "description": new GameText("_You_reminisce_on_all_the_times_MISC_was_cast._If_2_or_more,_rewind_back_to_1st_character._This_only_works_once."),
            "scaling": 0,
            "max": 1,
            "key": "none"
        }),
        new WeeklyBossActionBase(18, <WeeklyBossActionModel>{
            "actionType": ActionTypeEnum.Misc,
            "description": new GameText("_You_tell_a_really_freakin'_funny_joke_to_your_final_character,_who_gets_to_select_an_extra_turn!"),
            "scaling": 0,
            "max": 1,
            "key": "o"
        }),
        new WeeklyBossActionBase(19, <WeeklyBossActionModel>{
            "actionType": ActionTypeEnum.Attack,
            "description": new GameText("_You_sense_weakness_and_deal_a_crushing_blow_of_{_damage._If_boss_is_under_half_HP,_damage_is_dealt_twice."),
            "scaling": 1,
            "max": 700,
            "key": "none"
        }),
        new WeeklyBossActionBase(20, <WeeklyBossActionModel>{
            "actionType": ActionTypeEnum.Attack,
            "description": new GameText("_Punch_them_into_yesteryear,_dealing_{_damage._If_9+_ATTACK_casted,_rewind_to_1st_character._Only_works_once."),
            "scaling": 1,
            "max": 500,
            "key": "none"
        }),
        new WeeklyBossActionBase(21, <WeeklyBossActionModel>{
            "actionType": ActionTypeEnum.Buff,
            "description": new GameText("_Summon_a_blackhole,_boosting_all_damage_by_{%._If_9+_BUFF_casted,_rewind_to_1st_character._Only_works_once."),
            "scaling": 1,
            "max": 30,
            "key": "e"
        })    
]
}
