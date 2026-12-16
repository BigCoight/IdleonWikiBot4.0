import { BraveryEnemyModel } from '../model/braveryEnemyModel';
import { GameText } from '../model/gameText';

export class BraveryEnemyBase { constructor(public index: number, public data: BraveryEnemyModel) { } }



export const initBraveryEnemyRepo = () => {
    return [    
        new BraveryEnemyBase(0, <BraveryEnemyModel>{
            "wave": 0,
            "line": new GameText("Eww_gross_who_knows_where_that_thing_has_been"),
            "name": new GameText("DIRTY_NAPKIN")
        }),
        new BraveryEnemyBase(1, <BraveryEnemyModel>{
            "wave": 1,
            "line": new GameText("AAAHH_KILL_IT_KILL_IT"),
            "name": new GameText("LIL_BABY_SPIDER")
        }),
        new BraveryEnemyBase(2, <BraveryEnemyModel>{
            "wave": 2,
            "line": new GameText("A_truly_intimidating_and_very_much_real_enemy_stood_before_me"),
            "name": new GameText("STRAW_SCARECROW")
        }),
        new BraveryEnemyBase(3, <BraveryEnemyModel>{
            "wave": 3,
            "line": new GameText("In_darkness_the_monsters_under_the_bed_thrive"),
            "name": new GameText("DIM_NIGHTLIGHT")
        }),
        new BraveryEnemyBase(4, <BraveryEnemyModel>{
            "wave": 4,
            "line": new GameText("AAAAAAAAAHHHH_MONSTER"),
            "name": new GameText("BEDTIME_SHADOW")
        }),
        new BraveryEnemyBase(5, <BraveryEnemyModel>{
            "wave": 5,
            "line": new GameText("If_the_sanitizer_couldn't_get_them_what_chance_do_I_have"),
            "name": new GameText("THE_1[_OF_GERMS")
        }),
        new BraveryEnemyBase(6, <BraveryEnemyModel>{
            "wave": 6,
            "line": new GameText("WHY_CANT_YOU_MOVE_FASTER_YOU_FIEND"),
            "name": new GameText("SLOW_ESCORT_NPC")
        }),
        new BraveryEnemyBase(7, <BraveryEnemyModel>{
            "wave": 7,
            "line": new GameText("You_haven't_stopped_bothering_me_since_first_grade"),
            "name": new GameText("MONDAYS")
        }),
        new BraveryEnemyBase(8, <BraveryEnemyModel>{
            "wave": 8,
            "line": new GameText("Terrible_taste_and_pretentious_name,_I_HATE_YOU"),
            "name": new GameText("BROCCOLINI")
        }),
        new BraveryEnemyBase(9, <BraveryEnemyModel>{
            "wave": 9,
            "line": new GameText("I_don't_care_how_many_people_like_it,_it_sucks!!!"),
            "name": new GameText("POP_SONG")
        }),
        new BraveryEnemyBase(10, <BraveryEnemyModel>{
            "wave": 10,
            "line": new GameText("The_lamest_of_all_toys,_action_figure_gang_for_life!"),
            "name": new GameText("DOLL_TOY")
        }),
        new BraveryEnemyBase(11, <BraveryEnemyModel>{
            "wave": 11,
            "line": new GameText("I_nearly_lost_my_mind_fixing_you_every_day"),
            "name": new GameText("INSIDE_OUT_SOCK")
        }),
        new BraveryEnemyBase(12, <BraveryEnemyModel>{
            "wave": 12,
            "line": new GameText("Truly_a_horrendous_sight_to_behold_on_weekend_morning"),
            "name": new GameText("MILKLESS_CEREAL")
        }),
        new BraveryEnemyBase(13, <BraveryEnemyModel>{
            "wave": 13,
            "line": new GameText("Why_must_you_take_such_a_hideous_form_upon_my_body?"),
            "name": new GameText("EXCESS_CALORIES")
        }),
        new BraveryEnemyBase(14, <BraveryEnemyModel>{
            "wave": 14,
            "line": new GameText("You_FIEND,_you_ALWAYS_make_the_chair_wobble_uncontrolably"),
            "name": new GameText("SLIGHTLY_SHORT_LEG")
        }),
        new BraveryEnemyBase(15, <BraveryEnemyModel>{
            "wave": 15,
            "line": new GameText("What_are_you_even_SAYING???"),
            "name": new GameText("MUMBLE_RAPPER")
        }),
        new BraveryEnemyBase(16, <BraveryEnemyModel>{
            "wave": 16,
            "line": new GameText("Speaking_without_moving_your_mouth_should_be_illegal"),
            "name": new GameText("VENTRILAKWIST")
        }),
        new BraveryEnemyBase(17, <BraveryEnemyModel>{
            "wave": 17,
            "line": new GameText("An_F?_Noooooooo!"),
            "name": new GameText("SPELLING_TEST_RESULT")
        }),
        new BraveryEnemyBase(18, <BraveryEnemyModel>{
            "wave": 18,
            "line": new GameText("SHUT_UP_SHUT_UPPPPPP"),
            "name": new GameText("AIRPLANE_BABY")
        }),
        new BraveryEnemyBase(19, <BraveryEnemyModel>{
            "wave": 19,
            "line": new GameText("Grrr,_the_one_that_stole_my_food_Sunday_March_11th_2007..."),
            "name": new GameText("SPECIFIC_CROW")
        }),
        new BraveryEnemyBase(20, <BraveryEnemyModel>{
            "wave": 20,
            "line": new GameText("Huh?_I_wasn't_afraid_of_clowns,_I_loved_clowns!"),
            "name": new GameText("CLOWN")
        }),
        new BraveryEnemyBase(21, <BraveryEnemyModel>{
            "wave": 21,
            "line": new GameText("NOOOOOOOOOOOOOOOOoooooo!"),
            "name": new GameText("ABSENCE_OF_CLOWNS")
        }),
        new BraveryEnemyBase(22, <BraveryEnemyModel>{
            "wave": 22,
            "line": new GameText("Terrible,_just_terrible..."),
            "name": new GameText("DISCORD_CHAT_FLEX")
        }),
        new BraveryEnemyBase(23, <BraveryEnemyModel>{
            "wave": 23,
            "line": new GameText("The_worst_media_form!_You_poison_our_youth!"),
            "name": new GameText("VIDEO_GAMES")
        }),
        new BraveryEnemyBase(24, <BraveryEnemyModel>{
            "wave": 24,
            "line": new GameText("It's_been_a_while_since_the_last_update,_they_have_formed_an_army"),
            "name": undefined
        })    
]
}
