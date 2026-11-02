import { EmperorBonusModel } from '../model/emperorBonusModel';
import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';

export class EmperorBonusBase { constructor(public index: number, public data: EmperorBonusModel) { } }



export const initEmperorBonusRepo = () => {
    return [    
        new EmperorBonusBase(0, <EmperorBonusModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 30,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 0,
            "bonus": new GameText("}x_Ninja_Stealth"),
            "value": 30,
            "awardedAt": [
                0,
                2,
                6,
                11,
                15,
                19,
                25,
                32,
                44
            ]
        }),
        new EmperorBonusBase(1, <EmperorBonusModel>{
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
            "id": 1,
            "bonus": new GameText("}x_Deathbringer_Extra_Bones"),
            "value": 5,
            "awardedAt": [
                1,
                4,
                10,
                16,
                26,
                37,
                47
            ]
        }),
        new EmperorBonusBase(2, <EmperorBonusModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 20,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 2,
            "bonus": new GameText("$%_cheaper_Farming_Upgrades"),
            "value": 20,
            "awardedAt": [
                3,
                7,
                12,
                17,
                23,
                36,
                45
            ]
        }),
        new EmperorBonusBase(3, <EmperorBonusModel>{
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
            "id": 3,
            "bonus": new GameText("+{_Opals"),
            "value": 1,
            "awardedAt": [
                9,
                27
            ]
        }),
        new EmperorBonusBase(4, <EmperorBonusModel>{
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
            "id": 4,
            "bonus": new GameText("}x_Windwalker_Extra_Dust"),
            "value": 5,
            "awardedAt": [
                5,
                8,
                13,
                18,
                22,
                29,
                40
            ]
        }),
        new EmperorBonusBase(5, <EmperorBonusModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 15,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 5,
            "bonus": new GameText("+{%_Equinox_Bar_Fill_Rate"),
            "value": 15,
            "awardedAt": [
                14,
                21,
                28,
                41
            ]
        }),
        new EmperorBonusBase(6, <EmperorBonusModel>{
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
            "id": 6,
            "bonus": new GameText("}x_Arcane_Cultist_Extra_Tachyons"),
            "value": 5,
            "awardedAt": [
                20,
                34,
                43
            ]
        }),
        new EmperorBonusBase(7, <EmperorBonusModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 50,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 7,
            "bonus": new GameText("}x_Gaming_Bit_gain"),
            "value": 50,
            "awardedAt": [
                24,
                33,
                38,
                42
            ]
        }),
        new EmperorBonusBase(8, <EmperorBonusModel>{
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
            "id": 8,
            "bonus": new GameText("}x_Summoning_Winner_Bonuses"),
            "value": 1,
            "awardedAt": [
                31
            ]
        }),
        new EmperorBonusBase(9, <EmperorBonusModel>{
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
            "id": 9,
            "bonus": new GameText("+{%_something_World_7ish"),
            "value": 5,
            "awardedAt": [
                35
            ]
        }),
        new EmperorBonusBase(10, <EmperorBonusModel>{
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
            "id": 10,
            "bonus": new GameText("+{%_something_World_7ish"),
            "value": 5,
            "awardedAt": [
                39
            ]
        }),
        new EmperorBonusBase(11, <EmperorBonusModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "id": 11,
            "bonus": new GameText("+{%_Drop_Rate"),
            "value": 10,
            "awardedAt": [
                30,
                46
            ]
        })    
]
}
