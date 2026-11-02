import { LevelCurveModel } from '../model/levelCurveModel';
import { MineheadUpgradeFillModel } from '../model/mineheadUpgradeFillModel';

export class MineheadUpgradeFillBase { constructor(public index: number, public data: MineheadUpgradeFillModel) { } }



export const initMineheadUpgradeFillRepo = () => {
    return [    
        new MineheadUpgradeFillBase(0, <MineheadUpgradeFillModel>{
            "row": 1,
            "curve": undefined,
            "shows": undefined,
            "doubledBy": undefined,
            "words": [
                "1",
                "2",
                "3",
                "4",
                "5",
                "6",
                "7",
                "8",
                "9",
                "11",
                "12",
                "13",
                "14",
                "15",
                "16",
                "17",
                "18",
                "19"
            ],
            "unit": "",
            "sentence": undefined
        }),
        new MineheadUpgradeFillBase(1, <MineheadUpgradeFillModel>{
            "row": 2,
            "curve": undefined,
            "shows": undefined,
            "doubledBy": undefined,
            "words": [
                "3x3",
                "4x3",
                "5x3",
                "4x4",
                "6x3",
                "5x4",
                "6x4",
                "7x4",
                "6x5",
                "7x5",
                "8x5",
                "9x5",
                "10x5",
                "9x6",
                "10x6",
                "11x6",
                "12x6"
            ],
            "unit": "",
            "sentence": "Expands your grid to $ tiles"
        }),
        new MineheadUpgradeFillBase(2, <MineheadUpgradeFillModel>{
            "row": 12,
            "curve": undefined,
            "shows": undefined,
            "doubledBy": undefined,
            "words": [
                "1.0",
                "1.2",
                "1.4",
                "1.6",
                "2",
                "3",
                "4",
                "5",
                "6",
                "7",
                "8",
                "8",
                "8",
                "8"
            ],
            "unit": "x",
            "sentence": undefined
        }),
        new MineheadUpgradeFillBase(3, <MineheadUpgradeFillModel>{
            "row": 14,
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
            "doubledBy": "Minehead Upgrade Doublers",
            "words": undefined,
            "unit": "x",
            "sentence": undefined
        }),
        new MineheadUpgradeFillBase(4, <MineheadUpgradeFillModel>{
            "row": 17,
            "curve": undefined,
            "shows": undefined,
            "doubledBy": undefined,
            "words": [
                "0",
                "10",
                "20",
                "50",
                "100",
                "200",
                "500",
                "1000",
                "2000",
                "5000",
                "10000"
            ],
            "unit": "%",
            "sentence": undefined
        }),
        new MineheadUpgradeFillBase(5, <MineheadUpgradeFillModel>{
            "row": 23,
            "curve": undefined,
            "shows": undefined,
            "doubledBy": undefined,
            "words": undefined,
            "unit": "",
            "sentence": undefined
        }),
        new MineheadUpgradeFillBase(6, <MineheadUpgradeFillModel>{
            "row": 24,
            "curve": {
                "kind": "add",
                "per": 1,
                "base": 3,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "shows": undefined,
            "doubledBy": "Minehead Upgrade Doublers",
            "words": undefined,
            "unit": "",
            "sentence": undefined
        }),
        new MineheadUpgradeFillBase(7, <MineheadUpgradeFillModel>{
            "row": 26,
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
            "doubledBy": "Minehead Upgrade Doublers",
            "words": undefined,
            "unit": "",
            "sentence": undefined
        }),
        new MineheadUpgradeFillBase(8, <MineheadUpgradeFillModel>{
            "row": 28,
            "curve": undefined,
            "shows": undefined,
            "doubledBy": undefined,
            "words": undefined,
            "unit": "",
            "sentence": "+{% Mine Currency per POW 10 of your best ever hit"
        })    
]
}
