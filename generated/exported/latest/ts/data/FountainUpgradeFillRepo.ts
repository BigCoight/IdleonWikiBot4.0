import { FountainUpgradeFillModel } from '../model/fountainUpgradeFillModel';
import { LevelCurveModel } from '../model/levelCurveModel';

export class FountainUpgradeFillBase { constructor(public index: number, public data: FountainUpgradeFillModel) { } }



export const initFountainUpgradeFillRepo = () => {
    return [    
        new FountainUpgradeFillBase(0, <FountainUpgradeFillModel>{
            "water": 0,
            "index": 8,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 10,
                "every": 0,
                "x1": 50,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "shows": undefined
        }),
        new FountainUpgradeFillBase(1, <FountainUpgradeFillModel>{
            "water": 0,
            "index": 9,
            "curve": undefined,
            "shows": "what the fountain's bar needs"
        }),
        new FountainUpgradeFillBase(2, <FountainUpgradeFillModel>{
            "water": 0,
            "index": 10,
            "curve": undefined,
            "shows": undefined
        }),
        new FountainUpgradeFillBase(3, <FountainUpgradeFillModel>{
            "water": 0,
            "index": 11,
            "curve": undefined,
            "shows": undefined
        }),
        new FountainUpgradeFillBase(4, <FountainUpgradeFillModel>{
            "water": 0,
            "index": 12,
            "curve": {
                "kind": "add",
                "per": 0.1,
                "base": 5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined
        }),
        new FountainUpgradeFillBase(5, <FountainUpgradeFillModel>{
            "water": 0,
            "index": 19,
            "curve": undefined,
            "shows": "the fountain's own save and screen figures"
        }),
        new FountainUpgradeFillBase(6, <FountainUpgradeFillModel>{
            "water": 1,
            "index": 8,
            "curve": undefined,
            "shows": "the fountain's royal chance"
        }),
        new FountainUpgradeFillBase(7, <FountainUpgradeFillModel>{
            "water": 1,
            "index": 9,
            "curve": {
                "kind": "add",
                "per": 0.1,
                "base": 5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined
        }),
        new FountainUpgradeFillBase(8, <FountainUpgradeFillModel>{
            "water": 1,
            "index": 10,
            "curve": {
                "kind": "add",
                "per": 5,
                "base": 100,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined
        }),
        new FountainUpgradeFillBase(9, <FountainUpgradeFillModel>{
            "water": 1,
            "index": 19,
            "curve": undefined,
            "shows": "the fountain's own save and screen figures"
        }),
        new FountainUpgradeFillBase(10, <FountainUpgradeFillModel>{
            "water": 2,
            "index": 2,
            "curve": undefined,
            "shows": "the fountain's own save and screen figures"
        }),
        new FountainUpgradeFillBase(11, <FountainUpgradeFillModel>{
            "water": 2,
            "index": 3,
            "curve": undefined,
            "shows": "the fountain's own save and screen figures"
        }),
        new FountainUpgradeFillBase(12, <FountainUpgradeFillModel>{
            "water": 2,
            "index": 4,
            "curve": undefined,
            "shows": "the fountain's own save and screen figures"
        }),
        new FountainUpgradeFillBase(13, <FountainUpgradeFillModel>{
            "water": 2,
            "index": 8,
            "curve": undefined,
            "shows": "the fountain's lucky coin chance"
        }),
        new FountainUpgradeFillBase(14, <FountainUpgradeFillModel>{
            "water": 2,
            "index": 9,
            "curve": {
                "kind": "add",
                "per": 1,
                "base": 25,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined
        }),
        new FountainUpgradeFillBase(15, <FountainUpgradeFillModel>{
            "water": 2,
            "index": 11,
            "curve": undefined,
            "shows": "the fountain's duck multiplier"
        }),
        new FountainUpgradeFillBase(16, <FountainUpgradeFillModel>{
            "water": 2,
            "index": 12,
            "curve": undefined,
            "shows": "the fountain's duck chance"
        })    
]
}
