import { MenagerieRankModel } from '../model/menagerieRankModel';

export class MenagerieRankBase { constructor(public index: number, public data: MenagerieRankModel) { } }



export const initMenagerieRankRepo = () => {
    return [    
        new MenagerieRankBase(0, <MenagerieRankModel>{
            "rank": 0,
            "shells": 1,
            "totalShells": 0,
            "unlocks": 0,
            "boosts": 0
        }),
        new MenagerieRankBase(1, <MenagerieRankModel>{
            "rank": 1,
            "shells": 2,
            "totalShells": 1,
            "unlocks": 1,
            "boosts": 1
        }),
        new MenagerieRankBase(2, <MenagerieRankModel>{
            "rank": 2,
            "shells": 2,
            "totalShells": 3,
            "unlocks": 2,
            "boosts": 2
        }),
        new MenagerieRankBase(3, <MenagerieRankModel>{
            "rank": 3,
            "shells": 3,
            "totalShells": 5,
            "unlocks": 3,
            "boosts": 3
        }),
        new MenagerieRankBase(4, <MenagerieRankModel>{
            "rank": 4,
            "shells": 3,
            "totalShells": 8,
            "unlocks": 4,
            "boosts": 4
        }),
        new MenagerieRankBase(5, <MenagerieRankModel>{
            "rank": 5,
            "shells": 3,
            "totalShells": 11,
            "unlocks": 5,
            "boosts": 5
        }),
        new MenagerieRankBase(6, <MenagerieRankModel>{
            "rank": 6,
            "shells": 3,
            "totalShells": 14,
            "unlocks": 6,
            "boosts": 6
        }),
        new MenagerieRankBase(7, <MenagerieRankModel>{
            "rank": 7,
            "shells": 3,
            "totalShells": 17,
            "unlocks": 7,
            "boosts": 6
        }),
        new MenagerieRankBase(8, <MenagerieRankModel>{
            "rank": 8,
            "shells": 4,
            "totalShells": 20,
            "unlocks": 7,
            "boosts": 7
        }),
        new MenagerieRankBase(9, <MenagerieRankModel>{
            "rank": 9,
            "shells": 4,
            "totalShells": 24,
            "unlocks": 8,
            "boosts": 7
        }),
        new MenagerieRankBase(10, <MenagerieRankModel>{
            "rank": 10,
            "shells": 5,
            "totalShells": 28,
            "unlocks": 8,
            "boosts": 8
        }),
        new MenagerieRankBase(11, <MenagerieRankModel>{
            "rank": 11,
            "shells": 5,
            "totalShells": 33,
            "unlocks": 9,
            "boosts": 8
        }),
        new MenagerieRankBase(12, <MenagerieRankModel>{
            "rank": 12,
            "shells": 5,
            "totalShells": 38,
            "unlocks": 9,
            "boosts": 9
        }),
        new MenagerieRankBase(13, <MenagerieRankModel>{
            "rank": 13,
            "shells": 5,
            "totalShells": 43,
            "unlocks": 10,
            "boosts": 9
        }),
        new MenagerieRankBase(14, <MenagerieRankModel>{
            "rank": 14,
            "shells": 5,
            "totalShells": 48,
            "unlocks": 10,
            "boosts": 10
        }),
        new MenagerieRankBase(15, <MenagerieRankModel>{
            "rank": 15,
            "shells": 6,
            "totalShells": 53,
            "unlocks": 11,
            "boosts": 10
        }),
        new MenagerieRankBase(16, <MenagerieRankModel>{
            "rank": 16,
            "shells": 6,
            "totalShells": 59,
            "unlocks": 11,
            "boosts": 11
        }),
        new MenagerieRankBase(17, <MenagerieRankModel>{
            "rank": 17,
            "shells": 6,
            "totalShells": 65,
            "unlocks": 12,
            "boosts": 11
        }),
        new MenagerieRankBase(18, <MenagerieRankModel>{
            "rank": 18,
            "shells": 6,
            "totalShells": 71,
            "unlocks": 12,
            "boosts": 12
        }),
        new MenagerieRankBase(19, <MenagerieRankModel>{
            "rank": 19,
            "shells": 6,
            "totalShells": 77,
            "unlocks": 13,
            "boosts": 12
        }),
        new MenagerieRankBase(20, <MenagerieRankModel>{
            "rank": 20,
            "shells": 7,
            "totalShells": 83,
            "unlocks": 13,
            "boosts": 13
        }),
        new MenagerieRankBase(21, <MenagerieRankModel>{
            "rank": 21,
            "shells": 7,
            "totalShells": 90,
            "unlocks": 14,
            "boosts": 13
        }),
        new MenagerieRankBase(22, <MenagerieRankModel>{
            "rank": 22,
            "shells": 8,
            "totalShells": 97,
            "unlocks": 14,
            "boosts": 14
        }),
        new MenagerieRankBase(23, <MenagerieRankModel>{
            "rank": 23,
            "shells": 8,
            "totalShells": 105,
            "unlocks": 15,
            "boosts": 14
        }),
        new MenagerieRankBase(24, <MenagerieRankModel>{
            "rank": 24,
            "shells": 8,
            "totalShells": 113,
            "unlocks": 15,
            "boosts": 15
        }),
        new MenagerieRankBase(25, <MenagerieRankModel>{
            "rank": 25,
            "shells": 9,
            "totalShells": 121,
            "unlocks": 16,
            "boosts": 15
        }),
        new MenagerieRankBase(26, <MenagerieRankModel>{
            "rank": 26,
            "shells": 9,
            "totalShells": 130,
            "unlocks": 16,
            "boosts": 16
        }),
        new MenagerieRankBase(27, <MenagerieRankModel>{
            "rank": 27,
            "shells": 9,
            "totalShells": 139,
            "unlocks": 17,
            "boosts": 16
        }),
        new MenagerieRankBase(28, <MenagerieRankModel>{
            "rank": 28,
            "shells": 9,
            "totalShells": 148,
            "unlocks": 17,
            "boosts": 17
        }),
        new MenagerieRankBase(29, <MenagerieRankModel>{
            "rank": 29,
            "shells": 9,
            "totalShells": 157,
            "unlocks": 18,
            "boosts": 17
        }),
        new MenagerieRankBase(30, <MenagerieRankModel>{
            "rank": 30,
            "shells": 10,
            "totalShells": 166,
            "unlocks": 18,
            "boosts": 18
        }),
        new MenagerieRankBase(31, <MenagerieRankModel>{
            "rank": 31,
            "shells": 10,
            "totalShells": 176,
            "unlocks": 19,
            "boosts": 18
        }),
        new MenagerieRankBase(32, <MenagerieRankModel>{
            "rank": 32,
            "shells": 10,
            "totalShells": 186,
            "unlocks": 19,
            "boosts": 19
        }),
        new MenagerieRankBase(33, <MenagerieRankModel>{
            "rank": 33,
            "shells": 10,
            "totalShells": 196,
            "unlocks": 20,
            "boosts": 19
        }),
        new MenagerieRankBase(34, <MenagerieRankModel>{
            "rank": 34,
            "shells": 10,
            "totalShells": 206,
            "unlocks": 20,
            "boosts": 20
        }),
        new MenagerieRankBase(35, <MenagerieRankModel>{
            "rank": 35,
            "shells": 11,
            "totalShells": 216,
            "unlocks": 21,
            "boosts": 20
        }),
        new MenagerieRankBase(36, <MenagerieRankModel>{
            "rank": 36,
            "shells": 11,
            "totalShells": 227,
            "unlocks": 21,
            "boosts": 21
        }),
        new MenagerieRankBase(37, <MenagerieRankModel>{
            "rank": 37,
            "shells": 11,
            "totalShells": 238,
            "unlocks": 22,
            "boosts": 21
        }),
        new MenagerieRankBase(38, <MenagerieRankModel>{
            "rank": 38,
            "shells": 11,
            "totalShells": 249,
            "unlocks": 22,
            "boosts": 22
        }),
        new MenagerieRankBase(39, <MenagerieRankModel>{
            "rank": 39,
            "shells": 11,
            "totalShells": 260,
            "unlocks": 23,
            "boosts": 22
        }),
        new MenagerieRankBase(40, <MenagerieRankModel>{
            "rank": 40,
            "shells": 12,
            "totalShells": 271,
            "unlocks": 23,
            "boosts": 23
        }),
        new MenagerieRankBase(41, <MenagerieRankModel>{
            "rank": 41,
            "shells": 12,
            "totalShells": 283,
            "unlocks": 24,
            "boosts": 23
        }),
        new MenagerieRankBase(42, <MenagerieRankModel>{
            "rank": 42,
            "shells": 12,
            "totalShells": 295,
            "unlocks": 24,
            "boosts": 24
        }),
        new MenagerieRankBase(43, <MenagerieRankModel>{
            "rank": 43,
            "shells": 12,
            "totalShells": 307,
            "unlocks": 25,
            "boosts": 24
        }),
        new MenagerieRankBase(44, <MenagerieRankModel>{
            "rank": 44,
            "shells": 13,
            "totalShells": 319,
            "unlocks": 25,
            "boosts": 25
        }),
        new MenagerieRankBase(45, <MenagerieRankModel>{
            "rank": 45,
            "shells": 14,
            "totalShells": 332,
            "unlocks": 25,
            "boosts": 25
        })    
]
}
