import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';
import { MonumentRewardModel } from '../model/monumentRewardModel';

export class MonumentRewardBase { constructor(public index: number, public data: MonumentRewardModel) { } }



export const initMonumentRewardRepo = () => {
    return [    
        new MonumentRewardBase(0, <MonumentRewardModel>{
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
            "monument": 0,
            "monumentName": new GameText("Bravery"),
            "position": 0,
            "description": new GameText("+{%|Mining|Efficiency"),
            "value": 2
        }),
        new MonumentRewardBase(1, <MonumentRewardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monument": 0,
            "monumentName": new GameText("Bravery"),
            "position": 1,
            "description": new GameText("}x_Bucket|Fill_Rate"),
            "value": 4
        }),
        new MonumentRewardBase(2, <MonumentRewardModel>{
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
            "monument": 0,
            "monumentName": new GameText("Bravery"),
            "position": 2,
            "description": new GameText("}x|Cooking_Speed"),
            "value": 10
        }),
        new MonumentRewardBase(3, <MonumentRewardModel>{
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
            "monument": 0,
            "monumentName": new GameText("Bravery"),
            "position": 3,
            "description": new GameText("+{%_EXP|Gain_for|Villagers"),
            "value": 1
        }),
        new MonumentRewardBase(4, <MonumentRewardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 8,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monument": 0,
            "monumentName": new GameText("Bravery"),
            "position": 4,
            "description": new GameText("}x|Gaming_Bits|Gain"),
            "value": 8
        }),
        new MonumentRewardBase(5, <MonumentRewardModel>{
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
            "monument": 0,
            "monumentName": new GameText("Bravery"),
            "position": 5,
            "description": new GameText("+{%_Chance|for_Bravery|Opals"),
            "value": 2
        }),
        new MonumentRewardBase(6, <MonumentRewardModel>{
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
            "monument": 0,
            "monumentName": new GameText("Bravery"),
            "position": 6,
            "description": new GameText("+{%_DMG|for_all|Characters"),
            "value": 1
        }),
        new MonumentRewardBase(7, <MonumentRewardModel>{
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
            "monument": 0,
            "monumentName": new GameText("Bravery"),
            "position": 7,
            "description": new GameText("}x_Bell_Ring|&_Ping_Rate"),
            "value": 1
        }),
        new MonumentRewardBase(8, <MonumentRewardModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 250,
                "round": "",
                "formula": ""
            },
            "monument": 0,
            "monumentName": new GameText("Bravery"),
            "position": 8,
            "description": new GameText("+{%|All_Monument|AFK_Gain"),
            "value": 50
        }),
        new MonumentRewardBase(9, <MonumentRewardModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 250,
                "x2": 250,
                "round": "",
                "formula": ""
            },
            "monument": 0,
            "monumentName": new GameText("Bravery"),
            "position": 9,
            "description": new GameText("}x_Bravery|Bonuses_Multi"),
            "value": 250
        }),
        new MonumentRewardBase(10, <MonumentRewardModel>{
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
            "monument": 1,
            "monumentName": new GameText("Justice"),
            "position": 0,
            "description": new GameText("+{%_Catching|Efficiency"),
            "value": 2
        }),
        new MonumentRewardBase(11, <MonumentRewardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monument": 1,
            "monumentName": new GameText("Justice"),
            "position": 1,
            "description": new GameText("}x_Harp|Note_Gain"),
            "value": 4
        }),
        new MonumentRewardBase(12, <MonumentRewardModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 500,
                "x2": 250,
                "round": "",
                "formula": ""
            },
            "monument": 1,
            "monumentName": new GameText("Justice"),
            "position": 2,
            "description": new GameText("}x_Artifact|Find_Chance"),
            "value": 500
        }),
        new MonumentRewardBase(13, <MonumentRewardModel>{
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
            "monument": 1,
            "monumentName": new GameText("Justice"),
            "position": 3,
            "description": new GameText("+{%_EXP|Gain_for|Villagers"),
            "value": 1
        }),
        new MonumentRewardBase(14, <MonumentRewardModel>{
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
            "monument": 1,
            "monumentName": new GameText("Justice"),
            "position": 4,
            "description": new GameText("}x|All_Summoning|Essence_Gain"),
            "value": 5
        }),
        new MonumentRewardBase(15, <MonumentRewardModel>{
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
            "monument": 1,
            "monumentName": new GameText("Justice"),
            "position": 5,
            "description": new GameText("+{%_Chance|for_Justice|Opals"),
            "value": 2
        }),
        new MonumentRewardBase(16, <MonumentRewardModel>{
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
            "monument": 1,
            "monumentName": new GameText("Justice"),
            "position": 6,
            "description": new GameText("+{%_Class|EXP_Gain"),
            "value": 1
        }),
        new MonumentRewardBase(17, <MonumentRewardModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 300,
                "x2": 250,
                "round": "",
                "formula": ""
            },
            "monument": 1,
            "monumentName": new GameText("Justice"),
            "position": 7,
            "description": new GameText("+{%_more|daily_Lamp|Wishes"),
            "value": 300
        }),
        new MonumentRewardBase(18, <MonumentRewardModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 250,
                "round": "",
                "formula": ""
            },
            "monument": 1,
            "monumentName": new GameText("Justice"),
            "position": 8,
            "description": new GameText("+{%|All_Monument|AFK_Gain"),
            "value": 50
        }),
        new MonumentRewardBase(19, <MonumentRewardModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 250,
                "x2": 250,
                "round": "",
                "formula": ""
            },
            "monument": 1,
            "monumentName": new GameText("Justice"),
            "position": 9,
            "description": new GameText("}x_Justice|Bonuses_Multi"),
            "value": 250
        }),
        new MonumentRewardBase(20, <MonumentRewardModel>{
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
            "monument": 2,
            "monumentName": new GameText("Wisdom"),
            "position": 0,
            "description": new GameText("+{%_Choppin|Efficiency"),
            "value": 2
        }),
        new MonumentRewardBase(21, <MonumentRewardModel>{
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
            "monument": 2,
            "monumentName": new GameText("Wisdom"),
            "position": 1,
            "description": new GameText("}x_Jar|Rupie_Value"),
            "value": 3
        }),
        new MonumentRewardBase(22, <MonumentRewardModel>{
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
            "monument": 2,
            "monumentName": new GameText("Wisdom"),
            "position": 2,
            "description": new GameText("}x_Jade|Coin_Gain"),
            "value": 2
        }),
        new MonumentRewardBase(23, <MonumentRewardModel>{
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
            "monument": 2,
            "monumentName": new GameText("Wisdom"),
            "position": 3,
            "description": new GameText("+{%_EXP|Gain_for|Villagers"),
            "value": 1
        }),
        new MonumentRewardBase(24, <MonumentRewardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monument": 2,
            "monumentName": new GameText("Wisdom"),
            "position": 4,
            "description": new GameText("}x|Farming_Crop|Evo_Chance"),
            "value": 4
        }),
        new MonumentRewardBase(25, <MonumentRewardModel>{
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
            "monument": 2,
            "monumentName": new GameText("Wisdom"),
            "position": 5,
            "description": new GameText("+{%_Chance|for_Wisdom|Opals"),
            "value": 2
        }),
        new MonumentRewardBase(26, <MonumentRewardModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 250,
                "round": "",
                "formula": ""
            },
            "monument": 2,
            "monumentName": new GameText("Wisdom"),
            "position": 6,
            "description": new GameText("+{%_Player|Drop_Rate"),
            "value": 100
        }),
        new MonumentRewardBase(27, <MonumentRewardModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 35,
                "x2": 250,
                "round": "",
                "formula": ""
            },
            "monument": 2,
            "monumentName": new GameText("Wisdom"),
            "position": 7,
            "description": new GameText("+{%_Gambit|Points"),
            "value": 35
        }),
        new MonumentRewardBase(28, <MonumentRewardModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 250,
                "round": "",
                "formula": ""
            },
            "monument": 2,
            "monumentName": new GameText("Wisdom"),
            "position": 8,
            "description": new GameText("+{%|All_Monument|AFK_Gain"),
            "value": 50
        }),
        new MonumentRewardBase(29, <MonumentRewardModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 250,
                "x2": 250,
                "round": "",
                "formula": ""
            },
            "monument": 2,
            "monumentName": new GameText("Wisdom"),
            "position": 9,
            "description": new GameText("}x_Wisdom|Bonuses_Multi"),
            "value": 250
        }),
        new MonumentRewardBase(30, <MonumentRewardModel>{
            "bonusCurve": undefined,
            "monument": 3,
            "monumentName": new GameText("Compassion"),
            "position": 0,
            "description": new GameText("Monument_4"),
            "value": 0
        }),
        new MonumentRewardBase(31, <MonumentRewardModel>{
            "bonusCurve": undefined,
            "monument": 3,
            "monumentName": new GameText("Compassion"),
            "position": 1,
            "description": new GameText("Monument_4"),
            "value": 0
        }),
        new MonumentRewardBase(32, <MonumentRewardModel>{
            "bonusCurve": undefined,
            "monument": 3,
            "monumentName": new GameText("Compassion"),
            "position": 2,
            "description": new GameText("Monument_4"),
            "value": 0
        }),
        new MonumentRewardBase(33, <MonumentRewardModel>{
            "bonusCurve": undefined,
            "monument": 3,
            "monumentName": new GameText("Compassion"),
            "position": 3,
            "description": new GameText("Monument_4"),
            "value": 0
        }),
        new MonumentRewardBase(34, <MonumentRewardModel>{
            "bonusCurve": undefined,
            "monument": 3,
            "monumentName": new GameText("Compassion"),
            "position": 4,
            "description": new GameText("Monument_4"),
            "value": 0
        }),
        new MonumentRewardBase(35, <MonumentRewardModel>{
            "bonusCurve": undefined,
            "monument": 3,
            "monumentName": new GameText("Compassion"),
            "position": 5,
            "description": new GameText("Monument_4"),
            "value": 0
        }),
        new MonumentRewardBase(36, <MonumentRewardModel>{
            "bonusCurve": undefined,
            "monument": 3,
            "monumentName": new GameText("Compassion"),
            "position": 6,
            "description": new GameText("Monument_4"),
            "value": 0
        }),
        new MonumentRewardBase(37, <MonumentRewardModel>{
            "bonusCurve": undefined,
            "monument": 3,
            "monumentName": new GameText("Compassion"),
            "position": 7,
            "description": new GameText("Monument_4"),
            "value": 0
        }),
        new MonumentRewardBase(38, <MonumentRewardModel>{
            "bonusCurve": undefined,
            "monument": 3,
            "monumentName": new GameText("Compassion"),
            "position": 8,
            "description": new GameText("Monument_5"),
            "value": 0
        }),
        new MonumentRewardBase(39, <MonumentRewardModel>{
            "bonusCurve": undefined,
            "monument": 3,
            "monumentName": new GameText("Compassion"),
            "position": 9,
            "description": new GameText("Monument_5"),
            "value": 0
        }),
        new MonumentRewardBase(40, <MonumentRewardModel>{
            "bonusCurve": undefined,
            "monument": 4,
            "monumentName": new GameText("Type5"),
            "position": 0,
            "description": new GameText("Monument_5"),
            "value": 0
        }),
        new MonumentRewardBase(41, <MonumentRewardModel>{
            "bonusCurve": undefined,
            "monument": 4,
            "monumentName": new GameText("Type5"),
            "position": 1,
            "description": new GameText("Monument_5"),
            "value": 0
        }),
        new MonumentRewardBase(42, <MonumentRewardModel>{
            "bonusCurve": undefined,
            "monument": 4,
            "monumentName": new GameText("Type5"),
            "position": 2,
            "description": new GameText("Monument_5"),
            "value": 0
        }),
        new MonumentRewardBase(43, <MonumentRewardModel>{
            "bonusCurve": undefined,
            "monument": 4,
            "monumentName": new GameText("Type5"),
            "position": 3,
            "description": new GameText("Monument_5"),
            "value": 0
        }),
        new MonumentRewardBase(44, <MonumentRewardModel>{
            "bonusCurve": undefined,
            "monument": 4,
            "monumentName": new GameText("Type5"),
            "position": 4,
            "description": new GameText("Monument_5"),
            "value": 0
        }),
        new MonumentRewardBase(45, <MonumentRewardModel>{
            "bonusCurve": undefined,
            "monument": 4,
            "monumentName": new GameText("Type5"),
            "position": 5,
            "description": new GameText("Monument_5"),
            "value": 0
        }),
        new MonumentRewardBase(46, <MonumentRewardModel>{
            "bonusCurve": undefined,
            "monument": 4,
            "monumentName": new GameText("Type5"),
            "position": 6,
            "description": new GameText("Monument_5"),
            "value": 0
        }),
        new MonumentRewardBase(47, <MonumentRewardModel>{
            "bonusCurve": undefined,
            "monument": 4,
            "monumentName": new GameText("Type5"),
            "position": 7,
            "description": new GameText("Monument_5"),
            "value": 0
        }),
        new MonumentRewardBase(48, <MonumentRewardModel>{
            "bonusCurve": undefined,
            "monument": 4,
            "monumentName": new GameText("Type5"),
            "position": 8,
            "description": new GameText("Monument_6"),
            "value": 0
        }),
        new MonumentRewardBase(49, <MonumentRewardModel>{
            "bonusCurve": undefined,
            "monument": 4,
            "monumentName": new GameText("Type5"),
            "position": 9,
            "description": new GameText("Monument_6"),
            "value": 0
        }),
        new MonumentRewardBase(50, <MonumentRewardModel>{
            "bonusCurve": undefined,
            "monument": 5,
            "monumentName": new GameText("Type6"),
            "position": 0,
            "description": new GameText("Monument_6"),
            "value": 0
        }),
        new MonumentRewardBase(51, <MonumentRewardModel>{
            "bonusCurve": undefined,
            "monument": 5,
            "monumentName": new GameText("Type6"),
            "position": 1,
            "description": new GameText("Monument_6"),
            "value": 0
        }),
        new MonumentRewardBase(52, <MonumentRewardModel>{
            "bonusCurve": undefined,
            "monument": 5,
            "monumentName": new GameText("Type6"),
            "position": 2,
            "description": new GameText("Monument_6"),
            "value": 0
        }),
        new MonumentRewardBase(53, <MonumentRewardModel>{
            "bonusCurve": undefined,
            "monument": 5,
            "monumentName": new GameText("Type6"),
            "position": 3,
            "description": new GameText("Monument_6"),
            "value": 0
        }),
        new MonumentRewardBase(54, <MonumentRewardModel>{
            "bonusCurve": undefined,
            "monument": 5,
            "monumentName": new GameText("Type6"),
            "position": 4,
            "description": new GameText("Monument_6"),
            "value": 0
        }),
        new MonumentRewardBase(55, <MonumentRewardModel>{
            "bonusCurve": undefined,
            "monument": 5,
            "monumentName": new GameText("Type6"),
            "position": 5,
            "description": new GameText("Monument_6"),
            "value": 0
        }),
        new MonumentRewardBase(56, <MonumentRewardModel>{
            "bonusCurve": undefined,
            "monument": 5,
            "monumentName": new GameText("Type6"),
            "position": 6,
            "description": new GameText("Monument_6"),
            "value": 0
        }),
        new MonumentRewardBase(57, <MonumentRewardModel>{
            "bonusCurve": undefined,
            "monument": 5,
            "monumentName": new GameText("Type6"),
            "position": 7,
            "description": new GameText("Monument_6"),
            "value": 0
        })    
]
}
