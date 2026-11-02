import { LevelCurveModel } from '../model/levelCurveModel';
import { SushiUpgradeFillModel } from '../model/sushiUpgradeFillModel';

export class SushiUpgradeFillBase { constructor(public index: number, public data: SushiUpgradeFillModel) { } }



export const initSushiUpgradeFillsRepo = () => {
    return [    
        new SushiUpgradeFillBase(0, <SushiUpgradeFillModel>{
            "row": 1,
            "curve": undefined,
            "shows": "the station's fuel cap",
            "doubledBy": undefined
        }),
        new SushiUpgradeFillBase(1, <SushiUpgradeFillModel>{
            "row": 2,
            "curve": {
                "kind": "add",
                "per": 0.01,
                "base": 1,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "doubledBy": undefined
        }),
        new SushiUpgradeFillBase(2, <SushiUpgradeFillModel>{
            "row": 3,
            "curve": {
                "kind": "add",
                "per": 0.01,
                "base": 1,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "doubledBy": undefined
        }),
        new SushiUpgradeFillBase(3, <SushiUpgradeFillModel>{
            "row": 4,
            "curve": {
                "kind": "add",
                "per": 0.01,
                "base": 1,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "doubledBy": undefined
        }),
        new SushiUpgradeFillBase(4, <SushiUpgradeFillModel>{
            "row": 5,
            "curve": {
                "kind": "add",
                "per": 0.01,
                "base": 1,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "doubledBy": undefined
        }),
        new SushiUpgradeFillBase(5, <SushiUpgradeFillModel>{
            "row": 6,
            "curve": {
                "kind": "add",
                "per": 1,
                "base": 1,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "doubledBy": "Sushi Station Upgrade Doublers"
        }),
        new SushiUpgradeFillBase(6, <SushiUpgradeFillModel>{
            "row": 8,
            "curve": undefined,
            "shows": "the station's fuel made an hour",
            "doubledBy": undefined
        }),
        new SushiUpgradeFillBase(7, <SushiUpgradeFillModel>{
            "row": 9,
            "curve": {
                "kind": "add",
                "per": 0.01,
                "base": 1,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "doubledBy": undefined
        }),
        new SushiUpgradeFillBase(8, <SushiUpgradeFillModel>{
            "row": 10,
            "curve": {
                "kind": "add",
                "per": 0.01,
                "base": 1,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "doubledBy": undefined
        }),
        new SushiUpgradeFillBase(9, <SushiUpgradeFillModel>{
            "row": 11,
            "curve": {
                "kind": "add",
                "per": 0.01,
                "base": 1,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "doubledBy": undefined
        }),
        new SushiUpgradeFillBase(10, <SushiUpgradeFillModel>{
            "row": 12,
            "curve": {
                "kind": "add",
                "per": 0.01,
                "base": 1,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "doubledBy": undefined
        }),
        new SushiUpgradeFillBase(11, <SushiUpgradeFillModel>{
            "row": 14,
            "curve": {
                "kind": "constant",
                "per": 0,
                "base": 1.5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "doubledBy": undefined
        }),
        new SushiUpgradeFillBase(12, <SushiUpgradeFillModel>{
            "row": 15,
            "curve": {
                "kind": "constant",
                "per": 0,
                "base": 0.2,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "doubledBy": undefined
        }),
        new SushiUpgradeFillBase(13, <SushiUpgradeFillModel>{
            "row": 16,
            "curve": {
                "kind": "constant",
                "per": 0,
                "base": 1,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "doubledBy": undefined
        }),
        new SushiUpgradeFillBase(14, <SushiUpgradeFillModel>{
            "row": 22,
            "curve": {
                "kind": "add",
                "per": 1,
                "base": 1,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "doubledBy": "Sushi Station Upgrade Doublers"
        }),
        new SushiUpgradeFillBase(15, <SushiUpgradeFillModel>{
            "row": 25,
            "curve": undefined,
            "shows": "the station's own count",
            "doubledBy": undefined
        }),
        new SushiUpgradeFillBase(16, <SushiUpgradeFillModel>{
            "row": 26,
            "curve": {
                "kind": "constant",
                "per": 0,
                "base": 2,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "doubledBy": undefined
        }),
        new SushiUpgradeFillBase(17, <SushiUpgradeFillModel>{
            "row": 27,
            "curve": {
                "kind": "constant",
                "per": 0,
                "base": 2.5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "doubledBy": undefined
        }),
        new SushiUpgradeFillBase(18, <SushiUpgradeFillModel>{
            "row": 28,
            "curve": undefined,
            "shows": "the station's own count",
            "doubledBy": undefined
        }),
        new SushiUpgradeFillBase(19, <SushiUpgradeFillModel>{
            "row": 29,
            "curve": undefined,
            "shows": "how many sushi the station has found",
            "doubledBy": undefined
        }),
        new SushiUpgradeFillBase(20, <SushiUpgradeFillModel>{
            "row": 36,
            "curve": {
                "kind": "cheaper",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "doubledBy": "Sushi Station Upgrade Doublers"
        }),
        new SushiUpgradeFillBase(21, <SushiUpgradeFillModel>{
            "row": 37,
            "curve": {
                "kind": "add",
                "per": 0.1,
                "base": 1,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "doubledBy": "Sushi Station Upgrade Doublers"
        })    
]
}
