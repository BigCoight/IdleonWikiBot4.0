import { JellyUpgradeFillModel } from '../model/jellyUpgradeFillModel';
import { LevelCurveModel } from '../model/levelCurveModel';

export class JellyUpgradeFillBase { constructor(public index: number, public data: JellyUpgradeFillModel) { } }



export const initJellyUpgradeFillRepo = () => {
    return [    
        new JellyUpgradeFillBase(0, <JellyUpgradeFillModel>{
            "row": 9,
            "curve": undefined
        }),
        new JellyUpgradeFillBase(1, <JellyUpgradeFillModel>{
            "row": 10,
            "curve": undefined
        }),
        new JellyUpgradeFillBase(2, <JellyUpgradeFillModel>{
            "row": 15,
            "curve": {
                "kind": "add",
                "per": 1,
                "base": 1,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            }
        }),
        new JellyUpgradeFillBase(3, <JellyUpgradeFillModel>{
            "row": 17,
            "curve": {
                "kind": "add",
                "per": 1,
                "base": 1,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            }
        }),
        new JellyUpgradeFillBase(4, <JellyUpgradeFillModel>{
            "row": 23,
            "curve": undefined
        }),
        new JellyUpgradeFillBase(5, <JellyUpgradeFillModel>{
            "row": 29,
            "curve": {
                "kind": "add",
                "per": 0.01,
                "base": 1.5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            }
        }),
        new JellyUpgradeFillBase(6, <JellyUpgradeFillModel>{
            "row": 32,
            "curve": undefined
        }),
        new JellyUpgradeFillBase(7, <JellyUpgradeFillModel>{
            "row": 33,
            "curve": undefined
        }),
        new JellyUpgradeFillBase(8, <JellyUpgradeFillModel>{
            "row": 34,
            "curve": {
                "kind": "cheaper",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": ""
            }
        }),
        new JellyUpgradeFillBase(9, <JellyUpgradeFillModel>{
            "row": 38,
            "curve": undefined
        })    
]
}
