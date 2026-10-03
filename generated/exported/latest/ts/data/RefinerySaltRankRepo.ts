import { RefinerySaltRankModel } from '../model/refinerySaltRankModel';

export class RefinerySaltRankBase { constructor(public index: number, public data: RefinerySaltRankModel) { } }



export const initRefinerySaltRankRepo = () => {
    return [    
        new RefinerySaltRankBase(0, <RefinerySaltRankModel>{
            "rank": 1,
            "costMultiplier": 1,
            "costMultiplierWithMerit": 1,
            "powerPerCycle": 1,
            "powerCap": 50
        }),
        new RefinerySaltRankBase(1, <RefinerySaltRankModel>{
            "rank": 2,
            "costMultiplier": 2,
            "costMultiplierWithMerit": 2,
            "powerPerCycle": 2,
            "powerCap": 200
        }),
        new RefinerySaltRankBase(2, <RefinerySaltRankModel>{
            "rank": 3,
            "costMultiplier": 5,
            "costMultiplierWithMerit": 4,
            "powerPerCycle": 4,
            "powerCap": 800
        }),
        new RefinerySaltRankBase(3, <RefinerySaltRankModel>{
            "rank": 4,
            "costMultiplier": 8,
            "costMultiplierWithMerit": 6,
            "powerPerCycle": 6,
            "powerCap": 3000
        }),
        new RefinerySaltRankBase(4, <RefinerySaltRankModel>{
            "rank": 5,
            "costMultiplier": 11,
            "costMultiplierWithMerit": 8,
            "powerPerCycle": 8,
            "powerCap": 8000
        }),
        new RefinerySaltRankBase(5, <RefinerySaltRankModel>{
            "rank": 6,
            "costMultiplier": 14,
            "costMultiplierWithMerit": 10,
            "powerPerCycle": 10,
            "powerCap": 14000
        }),
        new RefinerySaltRankBase(6, <RefinerySaltRankModel>{
            "rank": 7,
            "costMultiplier": 18,
            "costMultiplierWithMerit": 12,
            "powerPerCycle": 12,
            "powerCap": 20000
        }),
        new RefinerySaltRankBase(7, <RefinerySaltRankModel>{
            "rank": 8,
            "costMultiplier": 22,
            "costMultiplierWithMerit": 14,
            "powerPerCycle": 14,
            "powerCap": 30000
        }),
        new RefinerySaltRankBase(8, <RefinerySaltRankModel>{
            "rank": 9,
            "costMultiplier": 27,
            "costMultiplierWithMerit": 17,
            "powerPerCycle": 17,
            "powerCap": 40000
        }),
        new RefinerySaltRankBase(9, <RefinerySaltRankModel>{
            "rank": 10,
            "costMultiplier": 31,
            "costMultiplierWithMerit": 19,
            "powerPerCycle": 19,
            "powerCap": 50000
        }),
        new RefinerySaltRankBase(10, <RefinerySaltRankModel>{
            "rank": 11,
            "costMultiplier": 36,
            "costMultiplierWithMerit": 22,
            "powerPerCycle": 22,
            "powerCap": 65000
        }),
        new RefinerySaltRankBase(11, <RefinerySaltRankModel>{
            "rank": 12,
            "costMultiplier": 41,
            "costMultiplierWithMerit": 25,
            "powerPerCycle": 25,
            "powerCap": 80000
        }),
        new RefinerySaltRankBase(12, <RefinerySaltRankModel>{
            "rank": 13,
            "costMultiplier": 46,
            "costMultiplierWithMerit": 28,
            "powerPerCycle": 28,
            "powerCap": 100000
        }),
        new RefinerySaltRankBase(13, <RefinerySaltRankModel>{
            "rank": 14,
            "costMultiplier": 52,
            "costMultiplierWithMerit": 30,
            "powerPerCycle": 30,
            "powerCap": 200000
        }),
        new RefinerySaltRankBase(14, <RefinerySaltRankModel>{
            "rank": 15,
            "costMultiplier": 58,
            "costMultiplierWithMerit": 33,
            "powerPerCycle": 33,
            "powerCap": 300000
        }),
        new RefinerySaltRankBase(15, <RefinerySaltRankModel>{
            "rank": 16,
            "costMultiplier": 64,
            "costMultiplierWithMerit": 36,
            "powerPerCycle": 36,
            "powerCap": 400000
        }),
        new RefinerySaltRankBase(16, <RefinerySaltRankModel>{
            "rank": 17,
            "costMultiplier": 70,
            "costMultiplierWithMerit": 39,
            "powerPerCycle": 39,
            "powerCap": 500000
        }),
        new RefinerySaltRankBase(17, <RefinerySaltRankModel>{
            "rank": 18,
            "costMultiplier": 76,
            "costMultiplierWithMerit": 42,
            "powerPerCycle": 42,
            "powerCap": 600000
        }),
        new RefinerySaltRankBase(18, <RefinerySaltRankModel>{
            "rank": 19,
            "costMultiplier": 82,
            "costMultiplierWithMerit": 45,
            "powerPerCycle": 45,
            "powerCap": 700000
        }),
        new RefinerySaltRankBase(19, <RefinerySaltRankModel>{
            "rank": 20,
            "costMultiplier": 89,
            "costMultiplierWithMerit": 49,
            "powerPerCycle": 49,
            "powerCap": 800000
        }),
        new RefinerySaltRankBase(20, <RefinerySaltRankModel>{
            "rank": 21,
            "costMultiplier": 96,
            "costMultiplierWithMerit": 52,
            "powerPerCycle": 52,
            "powerCap": 900000
        }),
        new RefinerySaltRankBase(21, <RefinerySaltRankModel>{
            "rank": 22,
            "costMultiplier": 103,
            "costMultiplierWithMerit": 55,
            "powerPerCycle": 55,
            "powerCap": 1000000
        }),
        new RefinerySaltRankBase(22, <RefinerySaltRankModel>{
            "rank": 23,
            "costMultiplier": 110,
            "costMultiplierWithMerit": 58,
            "powerPerCycle": 58,
            "powerCap": 1000000
        }),
        new RefinerySaltRankBase(23, <RefinerySaltRankModel>{
            "rank": 24,
            "costMultiplier": 117,
            "costMultiplierWithMerit": 62,
            "powerPerCycle": 62,
            "powerCap": 1000000
        })    
]
}
