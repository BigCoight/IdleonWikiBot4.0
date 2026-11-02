import { GameText } from '../model/gameText';
import { LampWishModel } from '../model/lampWishModel';
import { LevelCurveModel } from '../model/levelCurveModel';

export class LampWishBase { constructor(public index: number, public data: LampWishModel) { } }



export const initLampWishRepo = () => {
    return [    
        new LampWishBase(0, <LampWishModel>{
            "name": new GameText("More_Wishes"),
            "baseCost": 1,
            "costIncrement": 3,
            "unreadColumn3": 1,
            "desc": new GameText("Your_wish_is_my_command..._wait_stop_no_you_can't_just_wish_for_more_wishes!!"),
            "markCurves": {}
        }),
        new LampWishBase(1, <LampWishModel>{
            "name": new GameText("Another_Try"),
            "baseCost": 6,
            "costIncrement": 0,
            "unreadColumn3": 0,
            "desc": new GameText("That_sounds_like_a_fair_request,_what_exactly_would_you_like_another_try_at?_@_|"),
            "markCurves": {}
        }),
        new LampWishBase(2, <LampWishModel>{
            "name": new GameText("1000000_Opals"),
            "baseCost": 2,
            "costIncrement": 2,
            "unreadColumn3": 1,
            "desc": new GameText("A_million_opals??!?_M'lord_please,_lets_be_reasonable_here!_I_can_give_to_you_but_one_opal..."),
            "markCurves": {}
        }),
        new LampWishBase(3, <LampWishModel>{
            "name": new GameText("Bring_Them_Back"),
            "baseCost": 2,
            "costIncrement": 0,
            "unreadColumn3": 0,
            "desc": new GameText("I'm_sorry,_I_can't_do_this..._it_wouldn't_be_right._@_But_I_can_grant_12_hours_of_respect,_to_whom_should_it_go?_@_|"),
            "markCurves": {}
        }),
        new LampWishBase(4, <LampWishModel>{
            "name": new GameText("World_4_Stuff"),
            "baseCost": 1,
            "costIncrement": 0.2,
            "unreadColumn3": 1,
            "desc": new GameText("Uhh,_sure,_how_about_these_bonuses:_@_+{%_Cooking_Speed_@_+}%_Shiny_Mob_LV_Up_&_Breedability_Rate_@_+~%_Lab_EXP_gain"),
            "markCurves": {
                "{": {
                    "kind": "add",
                    "per": 25,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "}": {
                    "kind": "add",
                    "per": 10,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "~": {
                    "kind": "add",
                    "per": 8,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                }
            }
        }),
        new LampWishBase(5, <LampWishModel>{
            "name": new GameText("A_Moderate_Discount"),
            "baseCost": 2,
            "costIncrement": 0.5,
            "unreadColumn3": 1,
            "desc": new GameText("A..._discount?_Just_a_discount?_Thats_uh,_yea,_that_is_certainly_doable_m'lord._@_I_can_grant_an_additional_15%_discount_on_the_next_Engineer_Schematic_creation!"),
            "markCurves": {}
        }),
        new LampWishBase(6, <LampWishModel>{
            "name": new GameText("World_5_Things"),
            "baseCost": 1,
            "costIncrement": 0.2,
            "unreadColumn3": 1,
            "desc": new GameText("Wow_very_specific!_How_about:_@_+{%_Sailing_Loot_Value_@_+}%_Bits_gain_@_+~%_Divinity_Pts_gain"),
            "markCurves": {
                "{": {
                    "kind": "add",
                    "per": 15,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "}": {
                    "kind": "add",
                    "per": 40,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "~": {
                    "kind": "add",
                    "per": 10,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                }
            }
        }),
        new LampWishBase(7, <LampWishModel>{
            "name": new GameText("Infinite_Resources"),
            "baseCost": 1,
            "costIncrement": 0.05,
            "unreadColumn3": 1,
            "desc": new GameText("Infinite_is_more_of_a_concept..._instead,_I'll_grant_a_#x_bonus_to_Well_and_Harp_resource_gain!_Oh,_and_$x_for_Jar_Rupie_gain_and_Fountain_Currency_value!"),
            "markCurves": {
                "#": {
                    "kind": "add",
                    "per": 0.25,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "$": {
                    "kind": "add",
                    "per": 0.0625,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                }
            }
        }),
        new LampWishBase(8, <LampWishModel>{
            "name": new GameText("World_6_Majigers"),
            "baseCost": 1,
            "costIncrement": 0.2,
            "unreadColumn3": 1,
            "desc": new GameText("Yes_yes_majigers,_how_about_things_like:_@_+{%_Next_Crop_chance_@_+}%_Stealth_for_Ninja_twins_@_+~%_All_Essence_gain"),
            "markCurves": {
                "{": {
                    "kind": "add",
                    "per": 20,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "}": {
                    "kind": "add",
                    "per": 35,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "~": {
                    "kind": "add",
                    "per": 12,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                }
            }
        }),
        new LampWishBase(9, <LampWishModel>{
            "name": new GameText("Knowledge_of_Future"),
            "baseCost": 999,
            "costIncrement": 999,
            "unreadColumn3": 1,
            "desc": new GameText("If_I_told_you_what_the_future_was,_it_wouldn't_really_be_the_future_anymore_would_it_m'lord?_No,_you'll_have_to_wait_for_the_future_to_be_the_now."),
            "markCurves": {}
        }),
        new LampWishBase(10, <LampWishModel>{
            "name": new GameText("World_7_Watsinames"),
            "baseCost": 3,
            "costIncrement": 0.5,
            "unreadColumn3": 1,
            "desc": new GameText("Hmm..._I_suspect_you're_wanting_things_like_+{%_total_Spelunking_Amber,_and_maybe_a_little_bit_for_the_future_skills...?_Granted!"),
            "markCurves": {
                "{": {
                    "kind": "add",
                    "per": 5,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                }
            }
        }),
        new LampWishBase(11, <LampWishModel>{
            "name": new GameText("World_8_Stuff"),
            "baseCost": 999,
            "costIncrement": 999,
            "unreadColumn3": 1,
            "desc": new GameText("Oh_please,_World_8?_Is_this_'World_8'_in_the_room_with_us_right_now?_M'lord,_you_waste_both_our_time!"),
            "markCurves": {}
        })    
]
}
