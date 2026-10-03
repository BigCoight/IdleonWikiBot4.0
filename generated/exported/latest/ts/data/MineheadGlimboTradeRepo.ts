import { MineheadGlimboTradeModel } from '../model/mineheadGlimboTradeModel';

export class MineheadGlimboTradeBase { constructor(public index: number, public data: MineheadGlimboTradeModel) { } }



export const initMineheadGlimboTradeRepo = () => {
    return [    
        new MineheadGlimboTradeBase(0, <MineheadGlimboTradeModel>{
            "index": 0,
            "item": "Coral3",
            "costGrowth": 1.06,
            "vaultUpgrade": 2,
            "vaultRaiseBoosted": true
        }),
        new MineheadGlimboTradeBase(1, <MineheadGlimboTradeModel>{
            "index": 1,
            "item": "Pearl6",
            "costGrowth": 1.005,
            "vaultUpgrade": 3,
            "vaultRaiseBoosted": true
        }),
        new MineheadGlimboTradeBase(2, <MineheadGlimboTradeModel>{
            "index": 2,
            "item": "Refinery3",
            "costGrowth": 1.2,
            "vaultUpgrade": 13,
            "vaultRaiseBoosted": false
        }),
        new MineheadGlimboTradeBase(3, <MineheadGlimboTradeModel>{
            "index": 3,
            "item": "Refinery4",
            "costGrowth": 1.1,
            "vaultUpgrade": 21,
            "vaultRaiseBoosted": true
        }),
        new MineheadGlimboTradeBase(4, <MineheadGlimboTradeModel>{
            "index": 4,
            "item": "w7B1b",
            "costGrowth": 1.4,
            "vaultUpgrade": 32,
            "vaultRaiseBoosted": false
        }),
        new MineheadGlimboTradeBase(5, <MineheadGlimboTradeModel>{
            "index": 5,
            "item": "Critter7A",
            "costGrowth": 1.06,
            "vaultUpgrade": 43,
            "vaultRaiseBoosted": false
        }),
        new MineheadGlimboTradeBase(6, <MineheadGlimboTradeModel>{
            "index": 6,
            "item": "Refinery5",
            "costGrowth": 1.1,
            "vaultUpgrade": 45,
            "vaultRaiseBoosted": true
        }),
        new MineheadGlimboTradeBase(7, <MineheadGlimboTradeModel>{
            "index": 7,
            "item": "Coral4",
            "costGrowth": 1.06,
            "vaultUpgrade": 50,
            "vaultRaiseBoosted": true
        }),
        new MineheadGlimboTradeBase(8, <MineheadGlimboTradeModel>{
            "index": 8,
            "item": "Refinery6",
            "costGrowth": 1.1,
            "vaultUpgrade": 54,
            "vaultRaiseBoosted": true
        }),
        new MineheadGlimboTradeBase(9, <MineheadGlimboTradeModel>{
            "index": 9,
            "item": "Critter9A",
            "costGrowth": 1.05,
            "vaultUpgrade": 56,
            "vaultRaiseBoosted": true
        }),
        new MineheadGlimboTradeBase(10, <MineheadGlimboTradeModel>{
            "index": 10,
            "item": "Timecandy5",
            "costGrowth": 1.01,
            "vaultUpgrade": 57,
            "vaultRaiseBoosted": false
        }),
        new MineheadGlimboTradeBase(11, <MineheadGlimboTradeModel>{
            "index": 11,
            "item": "Refinery7",
            "costGrowth": 1.1,
            "vaultUpgrade": 58,
            "vaultRaiseBoosted": true
        }),
        new MineheadGlimboTradeBase(12, <MineheadGlimboTradeModel>{
            "index": 12,
            "item": "Refinery8",
            "costGrowth": 1.3,
            "vaultUpgrade": 61,
            "vaultRaiseBoosted": false
        }),
        new MineheadGlimboTradeBase(13, <MineheadGlimboTradeModel>{
            "index": 13,
            "item": "Soul8",
            "costGrowth": 1.35,
            "vaultUpgrade": 63,
            "vaultRaiseBoosted": true
        }),
        new MineheadGlimboTradeBase(14, <MineheadGlimboTradeModel>{
            "index": 14,
            "item": "Quest110",
            "costGrowth": 1.35,
            "vaultUpgrade": 65,
            "vaultRaiseBoosted": true
        }),
        new MineheadGlimboTradeBase(15, <MineheadGlimboTradeModel>{
            "index": 15,
            "item": "w7B11b",
            "costGrowth": 1.25,
            "vaultUpgrade": 68,
            "vaultRaiseBoosted": true
        }),
        new MineheadGlimboTradeBase(16, <MineheadGlimboTradeModel>{
            "index": 16,
            "item": "Critter10A",
            "costGrowth": 1.07,
            "vaultUpgrade": 71,
            "vaultRaiseBoosted": true
        }),
        new MineheadGlimboTradeBase(17, <MineheadGlimboTradeModel>{
            "index": 17,
            "item": "Ladle",
            "costGrowth": 1.25,
            "vaultUpgrade": 75,
            "vaultRaiseBoosted": true
        }),
        new MineheadGlimboTradeBase(18, <MineheadGlimboTradeModel>{
            "index": 18,
            "item": "Critter11",
            "costGrowth": 1.2,
            "vaultUpgrade": 81,
            "vaultRaiseBoosted": true
        }),
        new MineheadGlimboTradeBase(19, <MineheadGlimboTradeModel>{
            "index": 19,
            "item": "Spelunking4",
            "costGrowth": 1.25,
            "vaultUpgrade": 85,
            "vaultRaiseBoosted": true
        }),
        new MineheadGlimboTradeBase(20, <MineheadGlimboTradeModel>{
            "index": 20,
            "item": "SilverPen",
            "costGrowth": 1.5,
            "vaultUpgrade": 87,
            "vaultRaiseBoosted": true
        }),
        new MineheadGlimboTradeBase(21, <MineheadGlimboTradeModel>{
            "index": 21,
            "item": "Refinery9",
            "costGrowth": 1.5,
            "vaultUpgrade": 89,
            "vaultRaiseBoosted": false
        })    
]
}
