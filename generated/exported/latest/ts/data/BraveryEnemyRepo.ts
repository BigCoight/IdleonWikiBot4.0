import { BraveryEnemyModel } from '../model/braveryEnemyModel';
import { GameText } from '../model/gameText';

export class BraveryEnemyBase { constructor(public index: number, public data: BraveryEnemyModel) { } }



export const initBraveryEnemyRepo = () => {
    return [    
        new BraveryEnemyBase(0, <BraveryEnemyModel>{
            "wave": 0,
            "name": new GameText("DIRTY_NAPKIN"),
            "line": new GameText("Eww_gross_who_knows_where_that_thing_has_been")
        }),
        new BraveryEnemyBase(1, <BraveryEnemyModel>{
            "wave": 1,
            "name": new GameText("LIL_BABY_SPIDER"),
            "line": new GameText("AAAHH_KILL_IT_KILL_IT")
        }),
        new BraveryEnemyBase(2, <BraveryEnemyModel>{
            "wave": 2,
            "name": new GameText("STRAW_SCARECROW"),
            "line": new GameText("A_truly_intimidating_and_very_much_real_enemy_stood_before_me")
        }),
        new BraveryEnemyBase(3, <BraveryEnemyModel>{
            "wave": 3,
            "name": new GameText("DIM_NIGHTLIGHT"),
            "line": new GameText("In_darkness_the_monsters_under_the_bed_thrive")
        }),
        new BraveryEnemyBase(4, <BraveryEnemyModel>{
            "wave": 4,
            "name": new GameText("BEDTIME_SHADOW"),
            "line": new GameText("AAAAAAAAAHHHH_MONSTER")
        }),
        new BraveryEnemyBase(5, <BraveryEnemyModel>{
            "wave": 5,
            "name": new GameText("THE_1[_OF_GERMS"),
            "line": new GameText("If_the_sanitizer_couldn't_get_them_what_chance_do_I_have")
        }),
        new BraveryEnemyBase(6, <BraveryEnemyModel>{
            "wave": 6,
            "name": new GameText("SLOW_ESCORT_NPC"),
            "line": new GameText("WHY_CANT_YOU_MOVE_FASTER_YOU_FIEND")
        }),
        new BraveryEnemyBase(7, <BraveryEnemyModel>{
            "wave": 7,
            "name": new GameText("MONDAYS"),
            "line": new GameText("You_haven't_stopped_bothering_me_since_first_grade")
        }),
        new BraveryEnemyBase(8, <BraveryEnemyModel>{
            "wave": 8,
            "name": new GameText("BROCCOLINI"),
            "line": new GameText("Terrible_taste_and_pretentious_name,_I_HATE_YOU")
        }),
        new BraveryEnemyBase(9, <BraveryEnemyModel>{
            "wave": 9,
            "name": new GameText("POP_SONG"),
            "line": new GameText("I_don't_care_how_many_people_like_it,_it_sucks!!!")
        }),
        new BraveryEnemyBase(10, <BraveryEnemyModel>{
            "wave": 10,
            "name": new GameText("DOLL_TOY"),
            "line": new GameText("The_lamest_of_all_toys,_action_figure_gang_for_life!")
        }),
        new BraveryEnemyBase(11, <BraveryEnemyModel>{
            "wave": 11,
            "name": new GameText("INSIDE_OUT_SOCK"),
            "line": new GameText("I_nearly_lost_my_mind_fixing_you_every_day")
        }),
        new BraveryEnemyBase(12, <BraveryEnemyModel>{
            "wave": 12,
            "name": new GameText("MILKLESS_CEREAL"),
            "line": new GameText("Truly_a_horrendous_sight_to_behold_on_weekend_morning")
        }),
        new BraveryEnemyBase(13, <BraveryEnemyModel>{
            "wave": 13,
            "name": new GameText("EXCESS_CALORIES"),
            "line": new GameText("Why_must_you_take_such_a_hideous_form_upon_my_body?")
        }),
        new BraveryEnemyBase(14, <BraveryEnemyModel>{
            "wave": 14,
            "name": new GameText("SLIGHTLY_SHORT_LEG"),
            "line": new GameText("You_FIEND,_you_ALWAYS_make_the_chair_wobble_uncontrolably")
        }),
        new BraveryEnemyBase(15, <BraveryEnemyModel>{
            "wave": 15,
            "name": new GameText("MUMBLE_RAPPER"),
            "line": new GameText("What_are_you_even_SAYING???")
        }),
        new BraveryEnemyBase(16, <BraveryEnemyModel>{
            "wave": 16,
            "name": new GameText("VENTRILAKWIST"),
            "line": new GameText("Speaking_without_moving_your_mouth_should_be_illegal")
        }),
        new BraveryEnemyBase(17, <BraveryEnemyModel>{
            "wave": 17,
            "name": new GameText("SPELLING_TEST_RESULT"),
            "line": new GameText("An_F?_Noooooooo!")
        }),
        new BraveryEnemyBase(18, <BraveryEnemyModel>{
            "wave": 18,
            "name": new GameText("AIRPLANE_BABY"),
            "line": new GameText("SHUT_UP_SHUT_UPPPPPP")
        }),
        new BraveryEnemyBase(19, <BraveryEnemyModel>{
            "wave": 19,
            "name": new GameText("SPECIFIC_CROW"),
            "line": new GameText("Grrr,_the_one_that_stole_my_food_Sunday_March_11th_2007...")
        }),
        new BraveryEnemyBase(20, <BraveryEnemyModel>{
            "wave": 20,
            "name": new GameText("CLOWN"),
            "line": new GameText("Huh?_I_wasn't_afraid_of_clowns,_I_loved_clowns!")
        }),
        new BraveryEnemyBase(21, <BraveryEnemyModel>{
            "wave": 21,
            "name": new GameText("ABSENCE_OF_CLOWNS"),
            "line": new GameText("NOOOOOOOOOOOOOOOOoooooo!")
        }),
        new BraveryEnemyBase(22, <BraveryEnemyModel>{
            "wave": 22,
            "name": new GameText("DISCORD_CHAT_FLEX"),
            "line": new GameText("Terrible,_just_terrible...")
        }),
        new BraveryEnemyBase(23, <BraveryEnemyModel>{
            "wave": 23,
            "name": new GameText("VIDEO_GAMES"),
            "line": new GameText("The_worst_media_form!_You_poison_our_youth!")
        }),
        new BraveryEnemyBase(24, <BraveryEnemyModel>{
            "wave": 24,
            "name": undefined,
            "line": new GameText("It's_been_a_while_since_the_last_update,_they_have_formed_an_army")
        })    
]
}
