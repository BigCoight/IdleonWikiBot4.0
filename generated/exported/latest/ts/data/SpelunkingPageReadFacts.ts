import { PageReadLevelsModel } from '../model/pageReadLevelsModel';

export class PageReadLevelsBase { constructor(public index: number, public data: PageReadLevelsModel) { } }



export const initSpelunkingPageReadFacts = () => {
    return [    
        new PageReadLevelsBase(0, <PageReadLevelsModel>{
            "levels": 1,
            "canFrom": 100,
            "alwaysFrom": 100
        }),
        new PageReadLevelsBase(1, <PageReadLevelsModel>{
            "levels": 2,
            "canFrom": 101,
            "alwaysFrom": 144
        }),
        new PageReadLevelsBase(2, <PageReadLevelsModel>{
            "levels": 3,
            "canFrom": 144,
            "alwaysFrom": 208
        }),
        new PageReadLevelsBase(3, <PageReadLevelsModel>{
            "levels": 4,
            "canFrom": 208,
            "alwaysFrom": 299
        }),
        new PageReadLevelsBase(4, <PageReadLevelsModel>{
            "levels": 5,
            "canFrom": 299,
            "alwaysFrom": 430
        }),
        new PageReadLevelsBase(5, <PageReadLevelsModel>{
            "levels": 6,
            "canFrom": 430,
            "alwaysFrom": 618
        }),
        new PageReadLevelsBase(6, <PageReadLevelsModel>{
            "levels": 7,
            "canFrom": 618,
            "alwaysFrom": 890
        }),
        new PageReadLevelsBase(7, <PageReadLevelsModel>{
            "levels": 8,
            "canFrom": 890,
            "alwaysFrom": 1281
        }),
        new PageReadLevelsBase(8, <PageReadLevelsModel>{
            "levels": 9,
            "canFrom": 1281,
            "alwaysFrom": 1843
        }),
        new PageReadLevelsBase(9, <PageReadLevelsModel>{
            "levels": 10,
            "canFrom": 1843,
            "alwaysFrom": 2653
        }),
        new PageReadLevelsBase(10, <PageReadLevelsModel>{
            "levels": 11,
            "canFrom": 2653,
            "alwaysFrom": 3818
        }),
        new PageReadLevelsBase(11, <PageReadLevelsModel>{
            "levels": 12,
            "canFrom": 3818,
            "alwaysFrom": 5496
        }),
        new PageReadLevelsBase(12, <PageReadLevelsModel>{
            "levels": 13,
            "canFrom": 5496,
            "alwaysFrom": 7910
        }),
        new PageReadLevelsBase(13, <PageReadLevelsModel>{
            "levels": 14,
            "canFrom": 7910,
            "alwaysFrom": 11386
        }),
        new PageReadLevelsBase(14, <PageReadLevelsModel>{
            "levels": 15,
            "canFrom": 11386,
            "alwaysFrom": 16388
        }),
        new PageReadLevelsBase(15, <PageReadLevelsModel>{
            "levels": 16,
            "canFrom": 16388,
            "alwaysFrom": 23589
        }),
        new PageReadLevelsBase(16, <PageReadLevelsModel>{
            "levels": 17,
            "canFrom": 23589,
            "alwaysFrom": 33953
        }),
        new PageReadLevelsBase(17, <PageReadLevelsModel>{
            "levels": 18,
            "canFrom": 33953,
            "alwaysFrom": 48872
        }),
        new PageReadLevelsBase(18, <PageReadLevelsModel>{
            "levels": 19,
            "canFrom": 48872,
            "alwaysFrom": 70346
        }),
        new PageReadLevelsBase(19, <PageReadLevelsModel>{
            "levels": 20,
            "canFrom": 70346,
            "alwaysFrom": 101255
        }),
        new PageReadLevelsBase(20, <PageReadLevelsModel>{
            "levels": 21,
            "canFrom": 101255,
            "alwaysFrom": 145746
        }),
        new PageReadLevelsBase(21, <PageReadLevelsModel>{
            "levels": 22,
            "canFrom": 145746,
            "alwaysFrom": 209786
        }),
        new PageReadLevelsBase(22, <PageReadLevelsModel>{
            "levels": 23,
            "canFrom": 209786,
            "alwaysFrom": 301964
        }),
        new PageReadLevelsBase(23, <PageReadLevelsModel>{
            "levels": 24,
            "canFrom": 301964,
            "alwaysFrom": 434645
        }),
        new PageReadLevelsBase(24, <PageReadLevelsModel>{
            "levels": 25,
            "canFrom": 434645,
            "alwaysFrom": 625625
        }),
        new PageReadLevelsBase(25, <PageReadLevelsModel>{
            "levels": 26,
            "canFrom": 625625,
            "alwaysFrom": 900521
        }),
        new PageReadLevelsBase(26, <PageReadLevelsModel>{
            "levels": 27,
            "canFrom": 900521,
            "alwaysFrom": 1296205
        }),
        new PageReadLevelsBase(27, <PageReadLevelsModel>{
            "levels": 28,
            "canFrom": 1296205,
            "alwaysFrom": 1865750
        }),
        new PageReadLevelsBase(28, <PageReadLevelsModel>{
            "levels": 29,
            "canFrom": 1865750,
            "alwaysFrom": 2685549
        }),
        new PageReadLevelsBase(29, <PageReadLevelsModel>{
            "levels": 30,
            "canFrom": 2685549,
            "alwaysFrom": 3865564
        }),
        new PageReadLevelsBase(30, <PageReadLevelsModel>{
            "levels": 31,
            "canFrom": 3865564,
            "alwaysFrom": 5564070
        }),
        new PageReadLevelsBase(31, <PageReadLevelsModel>{
            "levels": 32,
            "canFrom": 5564070,
            "alwaysFrom": 8008890
        }),
        new PageReadLevelsBase(32, <PageReadLevelsModel>{
            "levels": 33,
            "canFrom": 8008890,
            "alwaysFrom": 11527949
        }),
        new PageReadLevelsBase(33, <PageReadLevelsModel>{
            "levels": 34,
            "canFrom": 11527949,
            "alwaysFrom": 16593263
        }),
        new PageReadLevelsBase(34, <PageReadLevelsModel>{
            "levels": 35,
            "canFrom": 16593263,
            "alwaysFrom": 23884246
        }),
        new PageReadLevelsBase(35, <PageReadLevelsModel>{
            "levels": 36,
            "canFrom": 23884246,
            "alwaysFrom": 34378845
        }),
        new PageReadLevelsBase(36, <PageReadLevelsModel>{
            "levels": 37,
            "canFrom": 34378845,
            "alwaysFrom": 49484711
        }),
        new PageReadLevelsBase(37, <PageReadLevelsModel>{
            "levels": 38,
            "canFrom": 49484711,
            "alwaysFrom": 71228006
        }),
        new PageReadLevelsBase(38, <PageReadLevelsModel>{
            "levels": 39,
            "canFrom": 71228006,
            "alwaysFrom": 102525179
        }),
        new PageReadLevelsBase(39, <PageReadLevelsModel>{
            "levels": 40,
            "canFrom": 102525179,
            "alwaysFrom": 147574149
        }),
        new PageReadLevelsBase(40, <PageReadLevelsModel>{
            "levels": 41,
            "canFrom": 147574149,
            "alwaysFrom": 212417375
        }),
        new PageReadLevelsBase(41, <PageReadLevelsModel>{
            "levels": 42,
            "canFrom": 212417375,
            "alwaysFrom": 305752339
        }),
        new PageReadLevelsBase(42, <PageReadLevelsModel>{
            "levels": 43,
            "canFrom": 305752339,
            "alwaysFrom": 440098145
        }),
        new PageReadLevelsBase(43, <PageReadLevelsModel>{
            "levels": 44,
            "canFrom": 440098145,
            "alwaysFrom": 633474721
        }),
        new PageReadLevelsBase(44, <PageReadLevelsModel>{
            "levels": 45,
            "canFrom": 633474721,
            "alwaysFrom": 911819845
        }),
        new PageReadLevelsBase(45, <PageReadLevelsModel>{
            "levels": 46,
            "canFrom": 911819845,
            "alwaysFrom": 1312468204
        }),
        new PageReadLevelsBase(46, <PageReadLevelsModel>{
            "levels": 47,
            "canFrom": 1312468204,
            "alwaysFrom": 1889159131
        }),
        new PageReadLevelsBase(47, <PageReadLevelsModel>{
            "levels": 48,
            "canFrom": 1889159131,
            "alwaysFrom": undefined
        })    
]
}
