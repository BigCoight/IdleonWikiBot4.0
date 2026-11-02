import { BellBonusModel } from '../model/bellBonusModel';
import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';

export class BellBonusBase { constructor(public index: number, public data: BellBonusModel) { } }



export const initBellBonusRepo = () => {
    return [    
        new BellBonusBase(0, <BellBonusModel>{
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
            "index": 0,
            "description": new GameText("+{%_BUCKET|FILL_RATE"),
            "value": 10
        }),
        new BellBonusBase(1, <BellBonusModel>{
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
            "index": 1,
            "description": new GameText("+{%_ALL|VILLAGER_EXP"),
            "value": 0.5
        }),
        new BellBonusBase(2, <BellBonusModel>{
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
            "index": 2,
            "description": new GameText("+{%_HARP|NOTE_GAINS"),
            "value": 10
        }),
        new BellBonusBase(3, <BellBonusModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 3,
            "description": new GameText("+{%_DAILY|LAMP_WISHES"),
            "value": 0.3
        }),
        new BellBonusBase(4, <BellBonusModel>{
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
            "index": 4,
            "description": new GameText("+{%_EXTRA|RUPIE_CHANCE"),
            "value": 0.5
        }),
        new BellBonusBase(5, <BellBonusModel>{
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
            "index": 5,
            "description": new GameText("+{%_DOUBLE|TORCH_CHANCE"),
            "value": 2
        }),
        new BellBonusBase(6, <BellBonusModel>{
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
            "index": 6,
            "description": new GameText("+{%_COINS|FROM_FOUNTAIN"),
            "value": 0.2
        })    
]
}
