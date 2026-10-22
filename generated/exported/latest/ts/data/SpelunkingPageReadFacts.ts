import { PageReadLevelsModel } from '../model/pageReadLevelsModel';

export class PageReadLevelsBase { constructor(public index: number, public data: PageReadLevelsModel) { } }



export const initSpelunkingPageReadFacts = () => {
    return [    
        new PageReadLevelsBase(0, <PageReadLevelsModel>{
            "levels": 1,
            "canFrom": 100,
            "alwaysFrom": 100,
            "pastCap": false
        }),
        new PageReadLevelsBase(1, <PageReadLevelsModel>{
            "levels": 2,
            "canFrom": 101,
            "alwaysFrom": 144,
            "pastCap": false
        }),
        new PageReadLevelsBase(2, <PageReadLevelsModel>{
            "levels": 3,
            "canFrom": 144,
            "alwaysFrom": 208,
            "pastCap": false
        }),
        new PageReadLevelsBase(3, <PageReadLevelsModel>{
            "levels": 4,
            "canFrom": 208,
            "alwaysFrom": 299,
            "pastCap": false
        }),
        new PageReadLevelsBase(4, <PageReadLevelsModel>{
            "levels": 5,
            "canFrom": 299,
            "alwaysFrom": 430,
            "pastCap": false
        }),
        new PageReadLevelsBase(5, <PageReadLevelsModel>{
            "levels": 6,
            "canFrom": 430,
            "alwaysFrom": 618,
            "pastCap": false
        }),
        new PageReadLevelsBase(6, <PageReadLevelsModel>{
            "levels": 7,
            "canFrom": 618,
            "alwaysFrom": 890,
            "pastCap": false
        }),
        new PageReadLevelsBase(7, <PageReadLevelsModel>{
            "levels": 8,
            "canFrom": 890,
            "alwaysFrom": 1281,
            "pastCap": false
        }),
        new PageReadLevelsBase(8, <PageReadLevelsModel>{
            "levels": 9,
            "canFrom": 1281,
            "alwaysFrom": 1843,
            "pastCap": false
        }),
        new PageReadLevelsBase(9, <PageReadLevelsModel>{
            "levels": 10,
            "canFrom": 1843,
            "alwaysFrom": 2653,
            "pastCap": false
        }),
        new PageReadLevelsBase(10, <PageReadLevelsModel>{
            "levels": 11,
            "canFrom": 2653,
            "alwaysFrom": 3818,
            "pastCap": false
        }),
        new PageReadLevelsBase(11, <PageReadLevelsModel>{
            "levels": 12,
            "canFrom": 3818,
            "alwaysFrom": 5496,
            "pastCap": false
        }),
        new PageReadLevelsBase(12, <PageReadLevelsModel>{
            "levels": 13,
            "canFrom": 5496,
            "alwaysFrom": 7910,
            "pastCap": false
        }),
        new PageReadLevelsBase(13, <PageReadLevelsModel>{
            "levels": 14,
            "canFrom": 7910,
            "alwaysFrom": 11386,
            "pastCap": false
        }),
        new PageReadLevelsBase(14, <PageReadLevelsModel>{
            "levels": 15,
            "canFrom": 11386,
            "alwaysFrom": 16388,
            "pastCap": false
        }),
        new PageReadLevelsBase(15, <PageReadLevelsModel>{
            "levels": 16,
            "canFrom": 16388,
            "alwaysFrom": 23589,
            "pastCap": false
        }),
        new PageReadLevelsBase(16, <PageReadLevelsModel>{
            "levels": 17,
            "canFrom": 23589,
            "alwaysFrom": 33953,
            "pastCap": false
        }),
        new PageReadLevelsBase(17, <PageReadLevelsModel>{
            "levels": 18,
            "canFrom": 33953,
            "alwaysFrom": 48872,
            "pastCap": false
        }),
        new PageReadLevelsBase(18, <PageReadLevelsModel>{
            "levels": 19,
            "canFrom": 48872,
            "alwaysFrom": 70346,
            "pastCap": false
        }),
        new PageReadLevelsBase(19, <PageReadLevelsModel>{
            "levels": 20,
            "canFrom": 70346,
            "alwaysFrom": 101255,
            "pastCap": false
        }),
        new PageReadLevelsBase(20, <PageReadLevelsModel>{
            "levels": 21,
            "canFrom": 101255,
            "alwaysFrom": 145746,
            "pastCap": false
        }),
        new PageReadLevelsBase(21, <PageReadLevelsModel>{
            "levels": 22,
            "canFrom": 145746,
            "alwaysFrom": 209786,
            "pastCap": false
        }),
        new PageReadLevelsBase(22, <PageReadLevelsModel>{
            "levels": 23,
            "canFrom": 209786,
            "alwaysFrom": 301964,
            "pastCap": false
        }),
        new PageReadLevelsBase(23, <PageReadLevelsModel>{
            "levels": 24,
            "canFrom": 301964,
            "alwaysFrom": 434645,
            "pastCap": false
        }),
        new PageReadLevelsBase(24, <PageReadLevelsModel>{
            "levels": 25,
            "canFrom": 434645,
            "alwaysFrom": 625625,
            "pastCap": false
        }),
        new PageReadLevelsBase(25, <PageReadLevelsModel>{
            "levels": 26,
            "canFrom": 625625,
            "alwaysFrom": 900521,
            "pastCap": false
        }),
        new PageReadLevelsBase(26, <PageReadLevelsModel>{
            "levels": 27,
            "canFrom": 900521,
            "alwaysFrom": 1296205,
            "pastCap": false
        }),
        new PageReadLevelsBase(27, <PageReadLevelsModel>{
            "levels": 28,
            "canFrom": 1296205,
            "alwaysFrom": 1865750,
            "pastCap": false
        }),
        new PageReadLevelsBase(28, <PageReadLevelsModel>{
            "levels": 29,
            "canFrom": 1865750,
            "alwaysFrom": 2685549,
            "pastCap": false
        }),
        new PageReadLevelsBase(29, <PageReadLevelsModel>{
            "levels": 30,
            "canFrom": 2685549,
            "alwaysFrom": 3865564,
            "pastCap": false
        }),
        new PageReadLevelsBase(30, <PageReadLevelsModel>{
            "levels": 31,
            "canFrom": 3865564,
            "alwaysFrom": 5564070,
            "pastCap": false
        }),
        new PageReadLevelsBase(31, <PageReadLevelsModel>{
            "levels": 32,
            "canFrom": 5564070,
            "alwaysFrom": 8008890,
            "pastCap": false
        }),
        new PageReadLevelsBase(32, <PageReadLevelsModel>{
            "levels": 33,
            "canFrom": 8008890,
            "alwaysFrom": 11527949,
            "pastCap": false
        }),
        new PageReadLevelsBase(33, <PageReadLevelsModel>{
            "levels": 34,
            "canFrom": 11527949,
            "alwaysFrom": 16593263,
            "pastCap": false
        }),
        new PageReadLevelsBase(34, <PageReadLevelsModel>{
            "levels": 35,
            "canFrom": 16593263,
            "alwaysFrom": 23884246,
            "pastCap": false
        }),
        new PageReadLevelsBase(35, <PageReadLevelsModel>{
            "levels": 36,
            "canFrom": 23884246,
            "alwaysFrom": 34378845,
            "pastCap": false
        }),
        new PageReadLevelsBase(36, <PageReadLevelsModel>{
            "levels": 37,
            "canFrom": 34378845,
            "alwaysFrom": 49484711,
            "pastCap": false
        }),
        new PageReadLevelsBase(37, <PageReadLevelsModel>{
            "levels": 38,
            "canFrom": 49484711,
            "alwaysFrom": 71228006,
            "pastCap": false
        }),
        new PageReadLevelsBase(38, <PageReadLevelsModel>{
            "levels": 39,
            "canFrom": 71228006,
            "alwaysFrom": 102525179,
            "pastCap": false
        }),
        new PageReadLevelsBase(39, <PageReadLevelsModel>{
            "levels": 40,
            "canFrom": 102525179,
            "alwaysFrom": 147574149,
            "pastCap": false
        }),
        new PageReadLevelsBase(40, <PageReadLevelsModel>{
            "levels": 41,
            "canFrom": 147574149,
            "alwaysFrom": 212417375,
            "pastCap": false
        }),
        new PageReadLevelsBase(41, <PageReadLevelsModel>{
            "levels": 42,
            "canFrom": 212417375,
            "alwaysFrom": 305752339,
            "pastCap": false
        }),
        new PageReadLevelsBase(42, <PageReadLevelsModel>{
            "levels": 43,
            "canFrom": 305752339,
            "alwaysFrom": 440098145,
            "pastCap": false
        }),
        new PageReadLevelsBase(43, <PageReadLevelsModel>{
            "levels": 44,
            "canFrom": 440098145,
            "alwaysFrom": 633474721,
            "pastCap": false
        }),
        new PageReadLevelsBase(44, <PageReadLevelsModel>{
            "levels": 45,
            "canFrom": 633474721,
            "alwaysFrom": 911819845,
            "pastCap": false
        }),
        new PageReadLevelsBase(45, <PageReadLevelsModel>{
            "levels": 46,
            "canFrom": 911819845,
            "alwaysFrom": 1312468204,
            "pastCap": false
        }),
        new PageReadLevelsBase(46, <PageReadLevelsModel>{
            "levels": 47,
            "canFrom": 1312468204,
            "alwaysFrom": 1889159131,
            "pastCap": false
        }),
        new PageReadLevelsBase(47, <PageReadLevelsModel>{
            "levels": 48,
            "canFrom": 1889159131,
            "alwaysFrom": 2719244711,
            "pastCap": false
        }),
        new PageReadLevelsBase(48, <PageReadLevelsModel>{
            "levels": 49,
            "canFrom": 2719244711,
            "alwaysFrom": 3914065089,
            "pastCap": true
        }),
        new PageReadLevelsBase(49, <PageReadLevelsModel>{
            "levels": 50,
            "canFrom": 3914065089,
            "alwaysFrom": 5633882619,
            "pastCap": true
        }),
        new PageReadLevelsBase(50, <PageReadLevelsModel>{
            "levels": 51,
            "canFrom": 5633882619,
            "alwaysFrom": 8109378013,
            "pastCap": true
        }),
        new PageReadLevelsBase(51, <PageReadLevelsModel>{
            "levels": 52,
            "canFrom": 8109378013,
            "alwaysFrom": 11672591745,
            "pastCap": true
        }),
        new PageReadLevelsBase(52, <PageReadLevelsModel>{
            "levels": 53,
            "canFrom": 11672591745,
            "alwaysFrom": 16801460954,
            "pastCap": true
        }),
        new PageReadLevelsBase(53, <PageReadLevelsModel>{
            "levels": 54,
            "canFrom": 16801460954,
            "alwaysFrom": 24183925590,
            "pastCap": true
        }),
        new PageReadLevelsBase(54, <PageReadLevelsModel>{
            "levels": 55,
            "canFrom": 24183925590,
            "alwaysFrom": 34810202430,
            "pastCap": true
        }),
        new PageReadLevelsBase(55, <PageReadLevelsModel>{
            "levels": 56,
            "canFrom": 34810202430,
            "alwaysFrom": 50105603769,
            "pastCap": true
        }),
        new PageReadLevelsBase(56, <PageReadLevelsModel>{
            "levels": 57,
            "canFrom": 50105603769,
            "alwaysFrom": 72121715872,
            "pastCap": true
        }),
        new PageReadLevelsBase(57, <PageReadLevelsModel>{
            "levels": 58,
            "canFrom": 72121715872,
            "alwaysFrom": 103811580124,
            "pastCap": true
        }),
        new PageReadLevelsBase(58, <PageReadLevelsModel>{
            "levels": 59,
            "canFrom": 103811580124,
            "alwaysFrom": 149425787193,
            "pastCap": true
        }),
        new PageReadLevelsBase(59, <PageReadLevelsModel>{
            "levels": 60,
            "canFrom": 149425787193,
            "alwaysFrom": 215082612667,
            "pastCap": true
        }),
        new PageReadLevelsBase(60, <PageReadLevelsModel>{
            "levels": 61,
            "canFrom": 215082612667,
            "alwaysFrom": 309588666995,
            "pastCap": true
        }),
        new PageReadLevelsBase(61, <PageReadLevelsModel>{
            "levels": 62,
            "canFrom": 309588666995,
            "alwaysFrom": 445620134251,
            "pastCap": true
        }),
        new PageReadLevelsBase(62, <PageReadLevelsModel>{
            "levels": 63,
            "canFrom": 445620134251,
            "alwaysFrom": 641423040376,
            "pastCap": true
        }),
        new PageReadLevelsBase(63, <PageReadLevelsModel>{
            "levels": 64,
            "canFrom": 641423040376,
            "alwaysFrom": 923260609434,
            "pastCap": true
        }),
        new PageReadLevelsBase(64, <PageReadLevelsModel>{
            "levels": 65,
            "canFrom": 923260609435,
            "alwaysFrom": 1328935974040,
            "pastCap": true
        }),
        new PageReadLevelsBase(65, <PageReadLevelsModel>{
            "levels": 66,
            "canFrom": 1328935974040,
            "alwaysFrom": 1912862744333,
            "pastCap": true
        }),
        new PageReadLevelsBase(66, <PageReadLevelsModel>{
            "levels": 67,
            "canFrom": 1912862744334,
            "alwaysFrom": 2753363555609,
            "pastCap": true
        }),
        new PageReadLevelsBase(67, <PageReadLevelsModel>{
            "levels": 68,
            "canFrom": 2753363555610,
            "alwaysFrom": 3963175555492,
            "pastCap": true
        }),
        new PageReadLevelsBase(68, <PageReadLevelsModel>{
            "levels": 69,
            "canFrom": 3963175555494,
            "alwaysFrom": 5704571941347,
            "pastCap": true
        }),
        new PageReadLevelsBase(69, <PageReadLevelsModel>{
            "levels": 70,
            "canFrom": 5704571941349,
            "alwaysFrom": 8211127813630,
            "pastCap": true
        }),
        new PageReadLevelsBase(70, <PageReadLevelsModel>{
            "levels": 71,
            "canFrom": 8211127813633,
            "alwaysFrom": 11819049819162,
            "pastCap": true
        }),
        new PageReadLevelsBase(71, <PageReadLevelsModel>{
            "levels": 72,
            "canFrom": 11819049819166,
            "alwaysFrom": 17012271858191,
            "pastCap": true
        }),
        new PageReadLevelsBase(72, <PageReadLevelsModel>{
            "levels": 73,
            "canFrom": 17012271858198,
            "alwaysFrom": 24487365583973,
            "pastCap": true
        }),
        new PageReadLevelsBase(73, <PageReadLevelsModel>{
            "levels": 74,
            "canFrom": 24487365583982,
            "alwaysFrom": 35246972199921,
            "pastCap": true
        }),
        new PageReadLevelsBase(74, <PageReadLevelsModel>{
            "levels": 75,
            "canFrom": 35246972199934,
            "alwaysFrom": 50734287647304,
            "pastCap": true
        }),
        new PageReadLevelsBase(75, <PageReadLevelsModel>{
            "levels": 76,
            "canFrom": 50734287647322,
            "alwaysFrom": 73026639805536,
            "pastCap": true
        }),
        new PageReadLevelsBase(76, <PageReadLevelsModel>{
            "levels": 77,
            "canFrom": 73026639805562,
            "alwaysFrom": 105114122393140,
            "pastCap": true
        }),
        new PageReadLevelsBase(77, <PageReadLevelsModel>{
            "levels": 78,
            "canFrom": 105114122393178,
            "alwaysFrom": 151300658991057,
            "pastCap": true
        }),
        new PageReadLevelsBase(78, <PageReadLevelsModel>{
            "levels": 79,
            "canFrom": 151300658991111,
            "alwaysFrom": 217781292274976,
            "pastCap": true
        }),
        new PageReadLevelsBase(79, <PageReadLevelsModel>{
            "levels": 80,
            "canFrom": 217781292275055,
            "alwaysFrom": 313473130792919,
            "pastCap": true
        }),
        new PageReadLevelsBase(80, <PageReadLevelsModel>{
            "levels": 81,
            "canFrom": 313473130793032,
            "alwaysFrom": 451211408944358,
            "pastCap": true
        }),
        new PageReadLevelsBase(81, <PageReadLevelsModel>{
            "levels": 82,
            "canFrom": 451211408944521,
            "alwaysFrom": 649471088787016,
            "pastCap": true
        }),
        new PageReadLevelsBase(82, <PageReadLevelsModel>{
            "levels": 83,
            "canFrom": 649471088787252,
            "alwaysFrom": 934844923706726,
            "pastCap": true
        }),
        new PageReadLevelsBase(83, <PageReadLevelsModel>{
            "levels": 84,
            "canFrom": 934844923707065,
            "alwaysFrom": 1345610368911783,
            "pastCap": true
        }),
        new PageReadLevelsBase(84, <PageReadLevelsModel>{
            "levels": 85,
            "canFrom": 1345610368912276,
            "alwaysFrom": 1936863771740332,
            "pastCap": true
        }),
        new PageReadLevelsBase(85, <PageReadLevelsModel>{
            "levels": 86,
            "canFrom": 1936863771741034,
            "alwaysFrom": 2787910495453466,
            "pastCap": true
        }),
        new PageReadLevelsBase(86, <PageReadLevelsModel>{
            "levels": 87,
            "canFrom": 2787910495454476,
            "alwaysFrom": 4012902220622277,
            "pastCap": true
        }),
        new PageReadLevelsBase(87, <PageReadLevelsModel>{
            "levels": 88,
            "canFrom": 4012902220623718,
            "alwaysFrom": 5776148215136966,
            "pastCap": true
        }),
        new PageReadLevelsBase(88, <PageReadLevelsModel>{
            "levels": 89,
            "canFrom": 5776148215139059,
            "alwaysFrom": 8314154287580997,
            "pastCap": true
        }),
        new PageReadLevelsBase(89, <PageReadLevelsModel>{
            "levels": 90,
            "canFrom": 8314154287584009,
            "alwaysFrom": 11967345529076287,
            "pastCap": true
        }),
        new PageReadLevelsBase(90, <PageReadLevelsModel>{
            "levels": 91,
            "canFrom": 11967345529080623,
            "alwaysFrom": 17225727844169140,
            "pastCap": true
        }),
        new PageReadLevelsBase(91, <PageReadLevelsModel>{
            "levels": 92,
            "canFrom": 17225727844175380,
            "alwaysFrom": 24794612893932802,
            "pastCap": true
        }),
        new PageReadLevelsBase(92, <PageReadLevelsModel>{
            "levels": 93,
            "canFrom": 24794612893941786,
            "alwaysFrom": 35689222198415129,
            "pastCap": true
        }),
        new PageReadLevelsBase(93, <PageReadLevelsModel>{
            "levels": 94,
            "canFrom": 35689222198428060,
            "alwaysFrom": 51370859733790166,
            "pastCap": true
        }),
        new PageReadLevelsBase(94, <PageReadLevelsModel>{
            "levels": 95,
            "canFrom": 51370859733809147,
            "alwaysFrom": 73942917980038032,
            "pastCap": true
        }),
        new PageReadLevelsBase(95, <PageReadLevelsModel>{
            "levels": 96,
            "canFrom": 73942917980064832,
            "alwaysFrom": 106433007890779069,
            "pastCap": true
        }),
        new PageReadLevelsBase(96, <PageReadLevelsModel>{
            "levels": 97,
            "canFrom": 106433007890817632,
            "alwaysFrom": 153199055137867213,
            "pastCap": true
        }),
        new PageReadLevelsBase(97, <PageReadLevelsModel>{
            "levels": 98,
            "canFrom": 153199055137922713,
            "alwaysFrom": 220513832693895138,
            "pastCap": true
        }),
        new PageReadLevelsBase(98, <PageReadLevelsModel>{
            "levels": 99,
            "canFrom": 220513832693975063,
            "alwaysFrom": 317406333646061026,
            "pastCap": true
        }),
        new PageReadLevelsBase(99, <PageReadLevelsModel>{
            "levels": 100,
            "canFrom": 317406333646176026,
            "alwaysFrom": 456872838351531451,
            "pastCap": true
        }),
        new PageReadLevelsBase(100, <PageReadLevelsModel>{
            "levels": 101,
            "canFrom": 456872838351697051,
            "alwaysFrom": 657620117486828350,
            "pastCap": true
        }),
        new PageReadLevelsBase(101, <PageReadLevelsModel>{
            "levels": 102,
            "canFrom": 657620117487061950,
            "alwaysFrom": 946574588421106901,
            "pastCap": true
        }),
        new PageReadLevelsBase(102, <PageReadLevelsModel>{
            "levels": 103,
            "canFrom": 946574588421456501,
            "alwaysFrom": undefined,
            "pastCap": true
        })    
]
}
