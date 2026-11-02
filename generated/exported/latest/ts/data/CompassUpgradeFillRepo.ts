import { CompassUpgradeFillModel } from '../model/compassUpgradeFillModel';
import { LevelCurveModel } from '../model/levelCurveModel';

export class CompassUpgradeFillBase { constructor(public index: number, public data: CompassUpgradeFillModel) { } }



export const initCompassUpgradeFillRepo = () => {
    return [    
        new CompassUpgradeFillBase(0, <CompassUpgradeFillModel>{
            "index": 0,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(1, <CompassUpgradeFillModel>{
            "index": 1,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(2, <CompassUpgradeFillModel>{
            "index": 2,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": true,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(3, <CompassUpgradeFillModel>{
            "index": 3,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": true,
            "shows": "the player's chance to find a Tempest weapon"
        }),
        new CompassUpgradeFillBase(4, <CompassUpgradeFillModel>{
            "index": 4,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": true,
            "shows": "the player's chance to find a Tempest stone"
        }),
        new CompassUpgradeFillBase(5, <CompassUpgradeFillModel>{
            "index": 5,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": true,
            "shows": "the player's chance to find a Tempest medallion"
        }),
        new CompassUpgradeFillBase(6, <CompassUpgradeFillModel>{
            "index": 6,
            "bonus": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(7, <CompassUpgradeFillModel>{
            "index": 7,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": true,
            "shows": "the player's own stats and counters"
        }),
        new CompassUpgradeFillBase(8, <CompassUpgradeFillModel>{
            "index": 8,
            "bonus": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(9, <CompassUpgradeFillModel>{
            "index": 9,
            "bonus": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(10, <CompassUpgradeFillModel>{
            "index": 10,
            "bonus": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(11, <CompassUpgradeFillModel>{
            "index": 11,
            "bonus": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(12, <CompassUpgradeFillModel>{
            "index": 12,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": true,
            "shows": "the player's chance to find a Tempest ring"
        }),
        new CompassUpgradeFillBase(13, <CompassUpgradeFillModel>{
            "index": 13,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(14, <CompassUpgradeFillModel>{
            "index": 14,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(15, <CompassUpgradeFillModel>{
            "index": 15,
            "bonus": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(16, <CompassUpgradeFillModel>{
            "index": 16,
            "bonus": {
                "kind": "add",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(17, <CompassUpgradeFillModel>{
            "index": 17,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(18, <CompassUpgradeFillModel>{
            "index": 18,
            "bonus": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(19, <CompassUpgradeFillModel>{
            "index": 19,
            "bonus": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(20, <CompassUpgradeFillModel>{
            "index": 20,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(21, <CompassUpgradeFillModel>{
            "index": 21,
            "bonus": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(22, <CompassUpgradeFillModel>{
            "index": 22,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": true,
            "shows": "the player's own stats and counters"
        }),
        new CompassUpgradeFillBase(23, <CompassUpgradeFillModel>{
            "index": 23,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": true,
            "shows": "the player's own stats and counters"
        }),
        new CompassUpgradeFillBase(24, <CompassUpgradeFillModel>{
            "index": 24,
            "bonus": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(25, <CompassUpgradeFillModel>{
            "index": 25,
            "bonus": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(26, <CompassUpgradeFillModel>{
            "index": 26,
            "bonus": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": true,
            "shows": "the player's own stats and counters"
        }),
        new CompassUpgradeFillBase(27, <CompassUpgradeFillModel>{
            "index": 27,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(28, <CompassUpgradeFillModel>{
            "index": 28,
            "bonus": {
                "kind": "add",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(29, <CompassUpgradeFillModel>{
            "index": 29,
            "bonus": {
                "kind": "add",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(30, <CompassUpgradeFillModel>{
            "index": 30,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": true,
            "shows": "the player's own stats and counters"
        }),
        new CompassUpgradeFillBase(31, <CompassUpgradeFillModel>{
            "index": 31,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(32, <CompassUpgradeFillModel>{
            "index": 32,
            "bonus": {
                "kind": "add",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(33, <CompassUpgradeFillModel>{
            "index": 33,
            "bonus": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(34, <CompassUpgradeFillModel>{
            "index": 34,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": true,
            "shows": "the player's own stats and counters"
        }),
        new CompassUpgradeFillBase(35, <CompassUpgradeFillModel>{
            "index": 35,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(36, <CompassUpgradeFillModel>{
            "index": 36,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": {
                "kind": "cheaper",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(37, <CompassUpgradeFillModel>{
            "index": 37,
            "bonus": {
                "kind": "add",
                "per": 0.1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(38, <CompassUpgradeFillModel>{
            "index": 38,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(39, <CompassUpgradeFillModel>{
            "index": 39,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(40, <CompassUpgradeFillModel>{
            "index": 40,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(41, <CompassUpgradeFillModel>{
            "index": 41,
            "bonus": {
                "kind": "add",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(42, <CompassUpgradeFillModel>{
            "index": 42,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(43, <CompassUpgradeFillModel>{
            "index": 43,
            "bonus": {
                "kind": "add",
                "per": 0.02,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(44, <CompassUpgradeFillModel>{
            "index": 44,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(45, <CompassUpgradeFillModel>{
            "index": 45,
            "bonus": {
                "kind": "double",
                "per": 1,
                "base": 0,
                "every": 50,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(46, <CompassUpgradeFillModel>{
            "index": 46,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(47, <CompassUpgradeFillModel>{
            "index": 47,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(48, <CompassUpgradeFillModel>{
            "index": 48,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(49, <CompassUpgradeFillModel>{
            "index": 49,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(50, <CompassUpgradeFillModel>{
            "index": 50,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(51, <CompassUpgradeFillModel>{
            "index": 51,
            "bonus": {
                "kind": "add",
                "per": 15,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(52, <CompassUpgradeFillModel>{
            "index": 52,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(53, <CompassUpgradeFillModel>{
            "index": 53,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(54, <CompassUpgradeFillModel>{
            "index": 54,
            "bonus": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(55, <CompassUpgradeFillModel>{
            "index": 55,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(56, <CompassUpgradeFillModel>{
            "index": 56,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(57, <CompassUpgradeFillModel>{
            "index": 57,
            "bonus": {
                "kind": "add",
                "per": 0.2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(58, <CompassUpgradeFillModel>{
            "index": 58,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(59, <CompassUpgradeFillModel>{
            "index": 59,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(60, <CompassUpgradeFillModel>{
            "index": 60,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(61, <CompassUpgradeFillModel>{
            "index": 61,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(62, <CompassUpgradeFillModel>{
            "index": 62,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(63, <CompassUpgradeFillModel>{
            "index": 63,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(64, <CompassUpgradeFillModel>{
            "index": 64,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(65, <CompassUpgradeFillModel>{
            "index": 65,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(66, <CompassUpgradeFillModel>{
            "index": 66,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(67, <CompassUpgradeFillModel>{
            "index": 67,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(68, <CompassUpgradeFillModel>{
            "index": 68,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(69, <CompassUpgradeFillModel>{
            "index": 69,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(70, <CompassUpgradeFillModel>{
            "index": 70,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(71, <CompassUpgradeFillModel>{
            "index": 71,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(72, <CompassUpgradeFillModel>{
            "index": 72,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(73, <CompassUpgradeFillModel>{
            "index": 73,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(74, <CompassUpgradeFillModel>{
            "index": 74,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(75, <CompassUpgradeFillModel>{
            "index": 75,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(76, <CompassUpgradeFillModel>{
            "index": 76,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(77, <CompassUpgradeFillModel>{
            "index": 77,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(78, <CompassUpgradeFillModel>{
            "index": 78,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(79, <CompassUpgradeFillModel>{
            "index": 79,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(80, <CompassUpgradeFillModel>{
            "index": 80,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(81, <CompassUpgradeFillModel>{
            "index": 81,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(82, <CompassUpgradeFillModel>{
            "index": 82,
            "bonus": {
                "kind": "add",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(83, <CompassUpgradeFillModel>{
            "index": 83,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(84, <CompassUpgradeFillModel>{
            "index": 84,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(85, <CompassUpgradeFillModel>{
            "index": 85,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(86, <CompassUpgradeFillModel>{
            "index": 86,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(87, <CompassUpgradeFillModel>{
            "index": 87,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(88, <CompassUpgradeFillModel>{
            "index": 88,
            "bonus": {
                "kind": "add",
                "per": 0.1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(89, <CompassUpgradeFillModel>{
            "index": 89,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(90, <CompassUpgradeFillModel>{
            "index": 90,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(91, <CompassUpgradeFillModel>{
            "index": 91,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(92, <CompassUpgradeFillModel>{
            "index": 92,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(93, <CompassUpgradeFillModel>{
            "index": 93,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(94, <CompassUpgradeFillModel>{
            "index": 94,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(95, <CompassUpgradeFillModel>{
            "index": 95,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(96, <CompassUpgradeFillModel>{
            "index": 96,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(97, <CompassUpgradeFillModel>{
            "index": 97,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(98, <CompassUpgradeFillModel>{
            "index": 98,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(99, <CompassUpgradeFillModel>{
            "index": 99,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(100, <CompassUpgradeFillModel>{
            "index": 100,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(101, <CompassUpgradeFillModel>{
            "index": 101,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(102, <CompassUpgradeFillModel>{
            "index": 102,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(103, <CompassUpgradeFillModel>{
            "index": 103,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(104, <CompassUpgradeFillModel>{
            "index": 104,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(105, <CompassUpgradeFillModel>{
            "index": 105,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(106, <CompassUpgradeFillModel>{
            "index": 106,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(107, <CompassUpgradeFillModel>{
            "index": 107,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(108, <CompassUpgradeFillModel>{
            "index": 108,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(109, <CompassUpgradeFillModel>{
            "index": 109,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(110, <CompassUpgradeFillModel>{
            "index": 110,
            "bonus": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(111, <CompassUpgradeFillModel>{
            "index": 111,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(112, <CompassUpgradeFillModel>{
            "index": 112,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(113, <CompassUpgradeFillModel>{
            "index": 113,
            "bonus": {
                "kind": "add",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(114, <CompassUpgradeFillModel>{
            "index": 114,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(115, <CompassUpgradeFillModel>{
            "index": 115,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(116, <CompassUpgradeFillModel>{
            "index": 116,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(117, <CompassUpgradeFillModel>{
            "index": 117,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(118, <CompassUpgradeFillModel>{
            "index": 118,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(119, <CompassUpgradeFillModel>{
            "index": 119,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(120, <CompassUpgradeFillModel>{
            "index": 120,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(121, <CompassUpgradeFillModel>{
            "index": 121,
            "bonus": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": true,
            "shows": "the player's own stats and counters"
        }),
        new CompassUpgradeFillBase(122, <CompassUpgradeFillModel>{
            "index": 122,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(123, <CompassUpgradeFillModel>{
            "index": 123,
            "bonus": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(124, <CompassUpgradeFillModel>{
            "index": 124,
            "bonus": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(125, <CompassUpgradeFillModel>{
            "index": 125,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(126, <CompassUpgradeFillModel>{
            "index": 126,
            "bonus": {
                "kind": "add",
                "per": 6,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(127, <CompassUpgradeFillModel>{
            "index": 127,
            "bonus": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(128, <CompassUpgradeFillModel>{
            "index": 128,
            "bonus": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(129, <CompassUpgradeFillModel>{
            "index": 129,
            "bonus": {
                "kind": "add",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(130, <CompassUpgradeFillModel>{
            "index": 130,
            "bonus": {
                "kind": "add",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(131, <CompassUpgradeFillModel>{
            "index": 131,
            "bonus": {
                "kind": "add",
                "per": 6,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(132, <CompassUpgradeFillModel>{
            "index": 132,
            "bonus": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(133, <CompassUpgradeFillModel>{
            "index": 133,
            "bonus": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(134, <CompassUpgradeFillModel>{
            "index": 134,
            "bonus": {
                "kind": "add",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(135, <CompassUpgradeFillModel>{
            "index": 135,
            "bonus": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(136, <CompassUpgradeFillModel>{
            "index": 136,
            "bonus": {
                "kind": "add",
                "per": 7,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(137, <CompassUpgradeFillModel>{
            "index": 137,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(138, <CompassUpgradeFillModel>{
            "index": 138,
            "bonus": {
                "kind": "add",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(139, <CompassUpgradeFillModel>{
            "index": 139,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(140, <CompassUpgradeFillModel>{
            "index": 140,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(141, <CompassUpgradeFillModel>{
            "index": 141,
            "bonus": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(142, <CompassUpgradeFillModel>{
            "index": 142,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(143, <CompassUpgradeFillModel>{
            "index": 143,
            "bonus": {
                "kind": "add",
                "per": 6,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(144, <CompassUpgradeFillModel>{
            "index": 144,
            "bonus": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(145, <CompassUpgradeFillModel>{
            "index": 145,
            "bonus": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(146, <CompassUpgradeFillModel>{
            "index": 146,
            "bonus": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(147, <CompassUpgradeFillModel>{
            "index": 147,
            "bonus": {
                "kind": "add",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(148, <CompassUpgradeFillModel>{
            "index": 148,
            "bonus": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(149, <CompassUpgradeFillModel>{
            "index": 149,
            "bonus": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(150, <CompassUpgradeFillModel>{
            "index": 150,
            "bonus": {
                "kind": "add",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(151, <CompassUpgradeFillModel>{
            "index": 151,
            "bonus": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(152, <CompassUpgradeFillModel>{
            "index": 152,
            "bonus": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(153, <CompassUpgradeFillModel>{
            "index": 153,
            "bonus": {
                "kind": "add",
                "per": 20,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(154, <CompassUpgradeFillModel>{
            "index": 154,
            "bonus": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(155, <CompassUpgradeFillModel>{
            "index": 155,
            "bonus": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(156, <CompassUpgradeFillModel>{
            "index": 156,
            "bonus": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(157, <CompassUpgradeFillModel>{
            "index": 157,
            "bonus": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(158, <CompassUpgradeFillModel>{
            "index": 158,
            "bonus": {
                "kind": "add",
                "per": 15,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(159, <CompassUpgradeFillModel>{
            "index": 159,
            "bonus": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(160, <CompassUpgradeFillModel>{
            "index": 160,
            "bonus": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(161, <CompassUpgradeFillModel>{
            "index": 161,
            "bonus": {
                "kind": "add",
                "per": 15,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(162, <CompassUpgradeFillModel>{
            "index": 162,
            "bonus": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(163, <CompassUpgradeFillModel>{
            "index": 163,
            "bonus": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(164, <CompassUpgradeFillModel>{
            "index": 164,
            "bonus": {
                "kind": "add",
                "per": 15,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(165, <CompassUpgradeFillModel>{
            "index": 165,
            "bonus": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(166, <CompassUpgradeFillModel>{
            "index": 166,
            "bonus": {
                "kind": "add",
                "per": 20,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(167, <CompassUpgradeFillModel>{
            "index": 167,
            "bonus": {
                "kind": "add",
                "per": 25,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(168, <CompassUpgradeFillModel>{
            "index": 168,
            "bonus": {
                "kind": "add",
                "per": 20,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(169, <CompassUpgradeFillModel>{
            "index": 169,
            "bonus": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(170, <CompassUpgradeFillModel>{
            "index": 170,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(171, <CompassUpgradeFillModel>{
            "index": 171,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        }),
        new CompassUpgradeFillBase(172, <CompassUpgradeFillModel>{
            "index": 172,
            "bonus": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollar": undefined,
            "dollarReadsSave": false,
            "shows": undefined
        })    
]
}
