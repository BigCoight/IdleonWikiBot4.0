import { CardSetModel } from '../model/cardSetModel';
import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';

export class CardSetBase { constructor(public index: number, public data: CardSetModel) { } }



export const initCardSetRepo = () => {
    return [    
        new CardSetBase(0, <CardSetModel>{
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
            "name": "Blunder Hills",
            "bonus": new GameText("{%_EXP_if_below_Lv_50"),
            "scaling": 8,
            "image": "CardSet0.png"
        }),
        new CardSetBase(1, <CardSetModel>{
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
            "name": "Yum-Yum Desert",
            "bonus": new GameText("{%_All_Food_Effect"),
            "scaling": 10,
            "image": "CardSet1.png"
        }),
        new CardSetBase(2, <CardSetModel>{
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
            "name": "Easy Resources",
            "bonus": new GameText("{%_Skill_Efficiency"),
            "scaling": 8,
            "image": "CardSet2.png"
        }),
        new CardSetBase(3, <CardSetModel>{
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
            "name": "Medium Resources",
            "bonus": new GameText("{%_Skill_EXP_Gain"),
            "scaling": 5,
            "image": "CardSet3.png"
        }),
        new CardSetBase(4, <CardSetModel>{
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
            "name": "Frostbite Tundra",
            "bonus": new GameText("{%_DEF_and_ACC"),
            "scaling": 5,
            "image": "CardSet4.png"
        }),
        new CardSetBase(5, <CardSetModel>{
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
            "name": "Hard Resources",
            "bonus": new GameText("{%_Skill_AFK_Gain_Rate"),
            "scaling": 2,
            "image": "CardSet5.png"
        }),
        new CardSetBase(6, <CardSetModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 6,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": "Hyperion Nebula",
            "bonus": new GameText("{%_Crit_Chance"),
            "scaling": 6,
            "image": "CardSet6.png"
        }),
        new CardSetBase(7, <CardSetModel>{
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
            "name": "Smolderin' Plateau",
            "bonus": new GameText("{%_Fight_AFK_Gain_Rate"),
            "scaling": 2,
            "image": "CardSet8.png"
        }),
        new CardSetBase(8, <CardSetModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 6,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": "Spirited Valley",
            "bonus": new GameText("{%_Multikill_Per_Tier"),
            "scaling": 6,
            "image": "CardSet9.png"
        }),
        new CardSetBase(9, <CardSetModel>{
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
            "name": "Shimmerfin Deep",
            "bonus": new GameText("{%_Class_Exp_(Multi)"),
            "scaling": 10,
            "image": "CardSet10.png"
        }),
        new CardSetBase(10, <CardSetModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 25,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": "Extreme Resources",
            "bonus": new GameText("{%_Skill_Exp_(Multi)"),
            "scaling": 25,
            "image": "CardSet11.png"
        }),
        new CardSetBase(11, <CardSetModel>{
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
            "name": "Dungeons",
            "bonus": new GameText("{%_more_Dungeon_Credits"),
            "scaling": 5,
            "image": "CardSet7.png"
        }),
        new CardSetBase(12, <CardSetModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 6,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": "Bosses",
            "bonus": new GameText("{%_Dmg,_Drop,_and_EXP"),
            "scaling": 6,
            "image": "CardSet26.png"
        }),
        new CardSetBase(13, <CardSetModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 7,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": "Event",
            "bonus": new GameText("{%_Drop_Rate"),
            "scaling": 7,
            "image": "CardSet25.png"
        }),
        new CardSetBase(14, <CardSetModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 7,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": "Set 14",
            "bonus": new GameText("_"),
            "scaling": 7,
            "image": "Blank.png"
        })    
]
}
