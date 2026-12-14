import { CoralReefUpgradeModel } from '../model/coralReefUpgradeModel';
import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';

export class CoralReefUpgradeBase { constructor(public index: number, public data: CoralReefUpgradeModel) { } }



export const initCoralReefUpgradeRepo = () => {
    return [    
        new CoralReefUpgradeBase(0, <CoralReefUpgradeModel>{
            "desc": new GameText("Every_day_you_play,_your_Grind_Time_bubble_gets_+{_LVs"),
            "maxLevel": 15,
            "costBase": 10,
            "costScaling": 1.25,
            "descriptionWidth": 243,
            "backgroundX": 0,
            "backgroundY": 274,
            "levelX": 22,
            "levelY": 324,
            "levelOffsetX": 19,
            "levelOffsetY": 31,
            "descriptionX": 171,
            "descriptionY": 389,
            "markCurves": {
                "{": {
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
        new CoralReefUpgradeBase(1, <CoralReefUpgradeModel>{
            "desc": new GameText("Instantly_gives_+{_Shells_for_the_Luminous_Menagerie!"),
            "maxLevel": 13,
            "costBase": 5000,
            "costScaling": 2.7,
            "descriptionWidth": 226,
            "backgroundX": 329,
            "backgroundY": 55,
            "levelX": 342,
            "levelY": 100,
            "levelOffsetX": 20,
            "levelOffsetY": 38,
            "descriptionX": 480,
            "descriptionY": 176,
            "markCurves": {
                "{": {
                    "kind": "add",
                    "per": 1,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                }
            }
        }),
        new CoralReefUpgradeBase(2, <CoralReefUpgradeModel>{
            "desc": new GameText("Adds_a_new_bonus_to_your_Tome's_Epilogue_in_World_4,_which_goes_up_with_your_Tome_Score!"),
            "maxLevel": 10,
            "costBase": 15,
            "costScaling": 1.75,
            "descriptionWidth": 236,
            "backgroundX": 328,
            "backgroundY": 248,
            "levelX": 350,
            "levelY": 309,
            "levelOffsetX": 25,
            "levelOffsetY": 0,
            "descriptionX": 479,
            "descriptionY": 381,
            "markCurves": {}
        }),
        new CoralReefUpgradeBase(3, <CoralReefUpgradeModel>{
            "desc": new GameText("Adds_a_new_mini_'Ninja_Knowledge'_upgrade,_level_it_up_with_your_Jade!"),
            "maxLevel": 12,
            "costBase": 10,
            "costScaling": 1.65,
            "descriptionWidth": 263,
            "backgroundX": 611,
            "backgroundY": 270,
            "levelX": 647,
            "levelY": 325,
            "levelOffsetX": 24,
            "levelOffsetY": 0,
            "descriptionX": 789,
            "descriptionY": 384,
            "markCurves": {}
        }),
        new CoralReefUpgradeBase(4, <CoralReefUpgradeModel>{
            "desc": new GameText("The_Gallery_gives_+{%_higher_bonuses,_@_and_has_+}_more_slots_for_Trophies"),
            "maxLevel": 10,
            "costBase": 40,
            "costScaling": 1.6,
            "descriptionWidth": 290,
            "backgroundX": 0,
            "backgroundY": 13,
            "levelX": 24,
            "levelY": 95,
            "levelOffsetX": 28,
            "levelOffsetY": 13,
            "descriptionX": 164,
            "descriptionY": 189,
            "markCurves": {
                "}": {
                    "kind": "ceil",
                    "per": 1,
                    "base": 0,
                    "every": 4,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "{": {
                    "kind": "add",
                    "per": 3,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                }
            }
        }),
        new CoralReefUpgradeBase(5, <CoralReefUpgradeModel>{
            "desc": new GameText("Blue..."),
            "maxLevel": 1,
            "costBase": 10,
            "costScaling": 1.5,
            "descriptionWidth": 300,
            "backgroundX": 615,
            "backgroundY": 52,
            "levelX": 400,
            "levelY": 300,
            "levelOffsetX": 20,
            "levelOffsetY": 0,
            "descriptionX": 400,
            "descriptionY": 400,
            "markCurves": {}
        })    
]
}
