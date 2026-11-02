import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';
import { SaltLickModel } from '../model/saltLickModel';

export class SaltLickBase { constructor(public index: number, public data: SaltLickModel) { } }



export const initSaltLickRepo = () => {
    return [    
        new SaltLickBase(0, <SaltLickModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "item": new GameText("Refinery1"),
            "desc": new GameText("Samples_taken_for_the_3D_printer_are_+{%_bigger!"),
            "baseCost": 5,
            "baseBonus": 0.5,
            "maxLevel": 20,
            "costInc": 1.5,
            "displayName": "Redox Salts"
        }),
        new SaltLickBase(1, <SaltLickModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "item": new GameText("Refinery1"),
            "desc": new GameText("+4_Obol_storage_slots_per_upgrade!_Circle,_Square,_Hexagon,_then_Sparkle,_in_that_order."),
            "baseCost": 10,
            "baseBonus": 1,
            "maxLevel": 8,
            "costInc": 2.3,
            "displayName": "Redox Salts"
        }),
        new SaltLickBase(2, <SaltLickModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "item": new GameText("Refinery2"),
            "desc": new GameText("+{%_Refinery_Speed_for_all_cycle_types._In_other_words,_cycles_take_less_time."),
            "baseCost": 5,
            "baseBonus": 2,
            "maxLevel": 100,
            "costInc": 1.15,
            "displayName": "Explosive Salts"
        }),
        new SaltLickBase(3, <SaltLickModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "item": new GameText("Refinery2"),
            "desc": new GameText("+{%_Class_EXP_and_Skill_EXP._Not_really_sure_what_those_blobulytes_do_with_these_souls..."),
            "baseCost": 10,
            "baseBonus": 0.2,
            "maxLevel": 100,
            "costInc": 1.2,
            "displayName": "Explosive Salts"
        }),
        new SaltLickBase(4, <SaltLickModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "item": new GameText("Refinery3"),
            "desc": new GameText("+{_Max_level_for_talent_books_from_the_library._RNG_be_with_you!"),
            "baseCost": 5,
            "baseBonus": 2,
            "maxLevel": 10,
            "costInc": 2.2,
            "displayName": "Spontaneity Salts"
        }),
        new SaltLickBase(5, <SaltLickModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "item": new GameText("Refinery3"),
            "desc": new GameText("+{%_Liquid_rate_and_Capacity_for_all_liquids_in_Alchemy."),
            "baseCost": 10,
            "baseBonus": 1,
            "maxLevel": 100,
            "costInc": 1.122,
            "displayName": "Spontaneity Salts"
        }),
        new SaltLickBase(6, <SaltLickModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "item": new GameText("Refinery4"),
            "desc": new GameText("+{%_Points_Earned_during_Worship_Tower_Defense_from_killing_monsters."),
            "baseCost": 5,
            "baseBonus": 5,
            "maxLevel": 10,
            "costInc": 2.1,
            "displayName": "Dioxide Synthesis"
        }),
        new SaltLickBase(7, <SaltLickModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "item": new GameText("Refinery4"),
            "desc": new GameText("+{%_Movement_Speed._Doesn't_work_if_you're_above_170%_move_speed_already."),
            "baseCost": 10,
            "baseBonus": 0.4,
            "maxLevel": 25,
            "costInc": 1.4,
            "displayName": "Dioxide Synthesis"
        }),
        new SaltLickBase(8, <SaltLickModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "item": new GameText("Refinery5"),
            "desc": new GameText("+{%_Multikill_Rate_for_all_worlds._All_of_them!"),
            "baseCost": 5,
            "baseBonus": 3,
            "maxLevel": 10,
            "costInc": 2.2,
            "displayName": "Purple Salt"
        }),
        new SaltLickBase(9, <SaltLickModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "item": new GameText("Refinery5"),
            "desc": new GameText("+{%_Total_Damage_dealt."),
            "baseCost": 10,
            "baseBonus": 0.1,
            "maxLevel": 250,
            "costInc": 1.04,
            "displayName": "Purple Salt"
        }),
        new SaltLickBase(10, <SaltLickModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "item": new GameText("Refinery6"),
            "desc": new GameText("+{%_Cooking_Mastery_EXP_gain,_a_feature_unlocked_via_Rift_61_deep_in_World_4."),
            "baseCost": 100,
            "baseBonus": 1,
            "maxLevel": 100,
            "costInc": 1.22,
            "displayName": "Nullo Salt"
        })    
]
}
