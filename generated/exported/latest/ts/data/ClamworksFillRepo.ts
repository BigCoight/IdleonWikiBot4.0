import { ClamworksFillModel } from '../model/clamworksFillModel';
import { LevelCurveModel } from '../model/levelCurveModel';

export class ClamworksFillBase { constructor(public index: number, public data: ClamworksFillModel) { } }



export const initClamworksFillRepo = () => {
    return [    
        new ClamworksFillBase(0, <ClamworksFillModel>{
            "key": "0:0",
            "place": 0,
            "page": 0,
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
            "formula": undefined
        }),
        new ClamworksFillBase(1, <ClamworksFillModel>{
            "key": "0:1",
            "place": 0,
            "page": 1,
            "curve": undefined,
            "shows": "the players on the map",
            "formula": undefined
        }),
        new ClamworksFillBase(2, <ClamworksFillModel>{
            "key": "1:0",
            "place": 1,
            "page": 0,
            "curve": undefined,
            "shows": undefined,
            "formula": "floor(min(25, 2 + L))"
        }),
        new ClamworksFillBase(3, <ClamworksFillModel>{
            "key": "2:0",
            "place": 2,
            "page": 0,
            "curve": {
                "kind": "cheaper",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "formula": undefined
        }),
        new ClamworksFillBase(4, <ClamworksFillModel>{
            "key": "2:1",
            "place": 2,
            "page": 1,
            "curve": {
                "kind": "power",
                "per": 100,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "formula": undefined
        }),
        new ClamworksFillBase(5, <ClamworksFillModel>{
            "key": "3:1",
            "place": 3,
            "page": 1,
            "curve": {
                "kind": "cheaper",
                "per": 25,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "formula": undefined
        }),
        new ClamworksFillBase(6, <ClamworksFillModel>{
            "key": "4:0",
            "place": 4,
            "page": 0,
            "curve": {
                "kind": "cheaper",
                "per": 12,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "formula": undefined
        }),
        new ClamworksFillBase(7, <ClamworksFillModel>{
            "key": "5:0",
            "place": 5,
            "page": 0,
            "curve": {
                "kind": "add",
                "per": 50,
                "base": 50,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "formula": undefined
        }),
        new ClamworksFillBase(8, <ClamworksFillModel>{
            "key": "6:1",
            "place": 6,
            "page": 1,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 75,
                "x2": 25,
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "formula": undefined
        }),
        new ClamworksFillBase(9, <ClamworksFillModel>{
            "key": "7:1",
            "place": 7,
            "page": 1,
            "curve": undefined,
            "shows": "the players on the map",
            "formula": undefined
        })    
]
}
