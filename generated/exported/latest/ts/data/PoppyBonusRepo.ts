import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';
import { PoppyBonusModel } from '../model/poppyBonusModel';

export class PoppyBonusBase { constructor(public index: number, public data: PoppyBonusModel) { } }



export const initPoppyBonusRepo = () => {
    return [    
        new PoppyBonusBase(0, <PoppyBonusModel>{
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
            "index": 0,
            "bonus": new GameText("+{%_Fish_Efficiency"),
            "amount": 3
        }),
        new PoppyBonusBase(1, <PoppyBonusModel>{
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
            "index": 1,
            "bonus": new GameText("+{_Defence"),
            "amount": 3
        }),
        new PoppyBonusBase(2, <PoppyBonusModel>{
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
            "index": 2,
            "bonus": new GameText("+{%_Fishing_XP"),
            "amount": 5
        }),
        new PoppyBonusBase(3, <PoppyBonusModel>{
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
            "index": 3,
            "bonus": new GameText("+{%_Accuracy"),
            "amount": 2
        }),
        new PoppyBonusBase(4, <PoppyBonusModel>{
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
            "index": 4,
            "bonus": new GameText("+{%_Total_DMG"),
            "amount": 2
        }),
        new PoppyBonusBase(5, <PoppyBonusModel>{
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
            "index": 5,
            "bonus": new GameText("+{%_AFK_Gains"),
            "amount": 0.5
        }),
        new PoppyBonusBase(6, <PoppyBonusModel>{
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
            "index": 6,
            "bonus": new GameText("+{%_Cash"),
            "amount": 3
        })    
]
}
