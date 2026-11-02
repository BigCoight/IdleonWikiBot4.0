import { JellyUpgradeFillModel } from '../model/jellyUpgradeFillModel';
import { LevelCurveModel } from '../model/levelCurveModel';

export class JellyUpgradeFillBase { constructor(public index: number, public data: JellyUpgradeFillModel) { } }



export const initJellyUpgradeFillRepo = () => {
    return [    
        new JellyUpgradeFillBase(0, <JellyUpgradeFillModel>{
            "row": 9,
            "curve": undefined,
            "shows": "the slots the operation has left to buy",
            "doubledBy": undefined
        }),
        new JellyUpgradeFillBase(1, <JellyUpgradeFillModel>{
            "row": 10,
            "curve": undefined,
            "shows": "the operation's EXP multiplier",
            "doubledBy": undefined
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
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "doubledBy": "Jelly Operator Upgrade Doublers"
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
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "doubledBy": "Jelly Operator Upgrade Doublers"
        }),
        new JellyUpgradeFillBase(4, <JellyUpgradeFillModel>{
            "row": 23,
            "curve": undefined,
            "shows": "the operation's currency multiplier",
            "doubledBy": undefined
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
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "doubledBy": "Jelly Operator Upgrade Doublers"
        }),
        new JellyUpgradeFillBase(6, <JellyUpgradeFillModel>{
            "row": 32,
            "curve": undefined,
            "shows": "the operation's cell levels added up",
            "doubledBy": undefined
        }),
        new JellyUpgradeFillBase(7, <JellyUpgradeFillModel>{
            "row": 33,
            "curve": undefined,
            "shows": "the operation's cell levels added up",
            "doubledBy": undefined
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
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "doubledBy": "Jelly Operator Upgrade Doublers"
        }),
        new JellyUpgradeFillBase(9, <JellyUpgradeFillModel>{
            "row": 38,
            "curve": undefined,
            "shows": "the blood cells the operation gains a day",
            "doubledBy": undefined
        })    
]
}
