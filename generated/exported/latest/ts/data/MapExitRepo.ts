import { MapExitModel } from '../model/mapExitModel';

export class MapExitBase { constructor(public index: number, public data: MapExitModel) { } }



export const initMapExitRepo = () => {
    return [    
        new MapExitBase(0, <MapExitModel>{
            "map": 0,
            "exit": 0,
            "toMap": 6,
            "toScene": "MininggA",
            "x": 3,
            "y": 234,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(1, <MapExitModel>{
            "map": 0,
            "exit": 1,
            "toMap": 50,
            "toScene": "zDesertaTown",
            "x": 800,
            "y": 131,
            "portalId": 0,
            "requirement": 1
        }),
        new MapExitBase(2, <MapExitModel>{
            "map": 0,
            "exit": 2,
            "toMap": 1,
            "toScene": "GrasslandsA",
            "x": 906,
            "y": 344,
            "portalId": 1,
            "requirement": 0
        }),
        new MapExitBase(3, <MapExitModel>{
            "map": 1,
            "exit": 0,
            "toMap": 0,
            "toScene": "GrasslandaTown",
            "x": 8,
            "y": 291,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(4, <MapExitModel>{
            "map": 1,
            "exit": 1,
            "toMap": 2,
            "toScene": "GrasslandsB",
            "x": 900,
            "y": 291,
            "portalId": 0,
            "requirement": 21
        }),
        new MapExitBase(5, <MapExitModel>{
            "map": 2,
            "exit": 0,
            "toMap": 1,
            "toScene": "GrasslandsA",
            "x": 74,
            "y": 308,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(6, <MapExitModel>{
            "map": 2,
            "exit": 1,
            "toMap": 14,
            "toScene": "GrasslandsC",
            "x": 879,
            "y": 506,
            "portalId": 0,
            "requirement": 25
        }),
        new MapExitBase(7, <MapExitModel>{
            "map": 2,
            "exit": 2,
            "toMap": 39,
            "toScene": "GrasslandsE",
            "x": 232,
            "y": 836,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(8, <MapExitModel>{
            "map": 6,
            "exit": 0,
            "toMap": 0,
            "toScene": "GrasslandaTown",
            "x": 904,
            "y": 352,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(9, <MapExitModel>{
            "map": 6,
            "exit": 1,
            "toMap": 7,
            "toScene": "MininggB",
            "x": 22,
            "y": 346,
            "portalId": 0,
            "requirement": 10
        }),
        new MapExitBase(10, <MapExitModel>{
            "map": 7,
            "exit": 0,
            "toMap": 6,
            "toScene": "MininggA",
            "x": 902,
            "y": 102,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(11, <MapExitModel>{
            "map": 7,
            "exit": 1,
            "toMap": 10,
            "toScene": "MininggC",
            "x": 7,
            "y": 996,
            "portalId": 0,
            "requirement": 25
        }),
        new MapExitBase(12, <MapExitModel>{
            "map": 7,
            "exit": 2,
            "toMap": 43,
            "toScene": "GrasslandsH",
            "x": 872,
            "y": 1022,
            "portalId": 1,
            "requirement": 81
        }),
        new MapExitBase(13, <MapExitModel>{
            "map": 8,
            "exit": 0,
            "toMap": 0,
            "toScene": "GrasslandaTown",
            "x": 1625,
            "y": 55,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(14, <MapExitModel>{
            "map": 8,
            "exit": 1,
            "toMap": 15,
            "toScene": "SewerB",
            "x": 10,
            "y": 331,
            "portalId": 0,
            "requirement": 20000
        }),
        new MapExitBase(15, <MapExitModel>{
            "map": 9,
            "exit": 0,
            "toMap": 15,
            "toScene": "SewerB",
            "x": 900,
            "y": 351,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(16, <MapExitModel>{
            "map": 9,
            "exit": 1,
            "toMap": 38,
            "toScene": "SewerD",
            "x": 862,
            "y": 23,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(17, <MapExitModel>{
            "map": 10,
            "exit": 0,
            "toMap": 7,
            "toScene": "MininggB",
            "x": 1348,
            "y": 97,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(18, <MapExitModel>{
            "map": 10,
            "exit": 1,
            "toMap": 11,
            "toScene": "MininggD",
            "x": 171,
            "y": 331,
            "portalId": 0,
            "requirement": 40
        }),
        new MapExitBase(19, <MapExitModel>{
            "map": 11,
            "exit": 0,
            "toMap": 10,
            "toScene": "MininggC",
            "x": 242,
            "y": 70,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(20, <MapExitModel>{
            "map": 11,
            "exit": 1,
            "toMap": 35,
            "toScene": "Miningg2",
            "x": 1457,
            "y": 366,
            "portalId": 0,
            "requirement": 50
        }),
        new MapExitBase(21, <MapExitModel>{
            "map": 11,
            "exit": 2,
            "toMap": 12,
            "toScene": "MininggE",
            "x": 31,
            "y": 804,
            "portalId": 1,
            "requirement": 60
        }),
        new MapExitBase(22, <MapExitModel>{
            "map": 12,
            "exit": 0,
            "toMap": 11,
            "toScene": "MininggD",
            "x": 831,
            "y": 133,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(23, <MapExitModel>{
            "map": 12,
            "exit": 1,
            "toMap": 32,
            "toScene": "MininggF",
            "x": 464,
            "y": 593,
            "portalId": 0,
            "requirement": 60
        }),
        new MapExitBase(24, <MapExitModel>{
            "map": 13,
            "exit": 0,
            "toMap": 16,
            "toScene": "JungleA",
            "x": 642,
            "y": 692,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(25, <MapExitModel>{
            "map": 13,
            "exit": 1,
            "toMap": 18,
            "toScene": "TreeInteriorB",
            "x": 203,
            "y": 48,
            "portalId": 0,
            "requirement": 2500
        }),
        new MapExitBase(26, <MapExitModel>{
            "map": 13,
            "exit": 2,
            "toMap": 30,
            "toScene": "TreeInteriorD",
            "x": 735,
            "y": 968,
            "portalId": 1,
            "requirement": 50000
        }),
        new MapExitBase(27, <MapExitModel>{
            "map": 14,
            "exit": 0,
            "toMap": 2,
            "toScene": "GrasslandsB",
            "x": 316,
            "y": 521,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(28, <MapExitModel>{
            "map": 14,
            "exit": 1,
            "toMap": 16,
            "toScene": "JungleA",
            "x": 625,
            "y": 961,
            "portalId": 0,
            "requirement": 50
        }),
        new MapExitBase(29, <MapExitModel>{
            "map": 14,
            "exit": 2,
            "toMap": 17,
            "toScene": "GrasslandsD",
            "x": 74,
            "y": 909,
            "portalId": 1,
            "requirement": 2000
        }),
        new MapExitBase(30, <MapExitModel>{
            "map": 15,
            "exit": 0,
            "toMap": 8,
            "toScene": "SewerA",
            "x": 825,
            "y": 74,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(31, <MapExitModel>{
            "map": 15,
            "exit": 1,
            "toMap": 9,
            "toScene": "SewerC",
            "x": 34,
            "y": 944,
            "portalId": 0,
            "requirement": 35000
        }),
        new MapExitBase(32, <MapExitModel>{
            "map": 16,
            "exit": 0,
            "toMap": 14,
            "toScene": "GrasslandsC",
            "x": 529,
            "y": 354,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(33, <MapExitModel>{
            "map": 16,
            "exit": 1,
            "toMap": 19,
            "toScene": "JungleB",
            "x": 31,
            "y": 238,
            "portalId": 0,
            "requirement": 60
        }),
        new MapExitBase(34, <MapExitModel>{
            "map": 16,
            "exit": 2,
            "toMap": 13,
            "toScene": "TreeInteriorA",
            "x": 1468,
            "y": 89,
            "portalId": 1,
            "requirement": 3000
        }),
        new MapExitBase(35, <MapExitModel>{
            "map": 17,
            "exit": 0,
            "toMap": 14,
            "toScene": "GrasslandsC",
            "x": 817,
            "y": 244,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(36, <MapExitModel>{
            "map": 18,
            "exit": 0,
            "toMap": 13,
            "toScene": "TreeInteriorA",
            "x": 446,
            "y": 955,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(37, <MapExitModel>{
            "map": 18,
            "exit": 1,
            "toMap": 31,
            "toScene": "TreeInteriorC",
            "x": 498,
            "y": 52,
            "portalId": 0,
            "requirement": 5000
        }),
        new MapExitBase(38, <MapExitModel>{
            "map": 19,
            "exit": 0,
            "toMap": 16,
            "toScene": "JungleA",
            "x": 883,
            "y": 273,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(39, <MapExitModel>{
            "map": 19,
            "exit": 1,
            "toMap": 24,
            "toScene": "JungleC",
            "x": 87,
            "y": 597,
            "portalId": 0,
            "requirement": 90
        }),
        new MapExitBase(40, <MapExitModel>{
            "map": 20,
            "exit": 0,
            "toMap": 20,
            "toScene": "TutorialA",
            "x": 20,
            "y": 324,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(41, <MapExitModel>{
            "map": 20,
            "exit": 1,
            "toMap": 21,
            "toScene": "TutorialB",
            "x": 905,
            "y": 274,
            "portalId": 0,
            "requirement": 7
        }),
        new MapExitBase(42, <MapExitModel>{
            "map": 21,
            "exit": 0,
            "toMap": 20,
            "toScene": "TutorialA",
            "x": 18,
            "y": 211,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(43, <MapExitModel>{
            "map": 21,
            "exit": 1,
            "toMap": 22,
            "toScene": "TutorialC",
            "x": 905,
            "y": 319,
            "portalId": 0,
            "requirement": 5
        }),
        new MapExitBase(44, <MapExitModel>{
            "map": 22,
            "exit": 0,
            "toMap": 13,
            "toScene": "TreeInteriorA",
            "x": 10,
            "y": 318,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(45, <MapExitModel>{
            "map": 24,
            "exit": 0,
            "toMap": 19,
            "toScene": "JungleB",
            "x": 1440,
            "y": 352,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(46, <MapExitModel>{
            "map": 24,
            "exit": 1,
            "toMap": 26,
            "toScene": "ForestA",
            "x": 69,
            "y": 458,
            "portalId": 0,
            "requirement": 120
        }),
        new MapExitBase(47, <MapExitModel>{
            "map": 24,
            "exit": 2,
            "toMap": 37,
            "toScene": "JungleGAME",
            "x": 115,
            "y": 115,
            "portalId": 1,
            "requirement": 2000
        }),
        new MapExitBase(48, <MapExitModel>{
            "map": 26,
            "exit": 0,
            "toMap": 24,
            "toScene": "JungleC",
            "x": 477,
            "y": 44,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(49, <MapExitModel>{
            "map": 26,
            "exit": 1,
            "toMap": 27,
            "toScene": "ForestB",
            "x": 433,
            "y": 1135,
            "portalId": 0,
            "requirement": 130
        }),
        new MapExitBase(50, <MapExitModel>{
            "map": 27,
            "exit": 0,
            "toMap": 26,
            "toScene": "ForestA",
            "x": 231,
            "y": 61,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(51, <MapExitModel>{
            "map": 27,
            "exit": 1,
            "toMap": 37,
            "toScene": "JungleGAME",
            "x": 780,
            "y": 280,
            "portalId": 0,
            "requirement": 30
        }),
        new MapExitBase(52, <MapExitModel>{
            "map": 27,
            "exit": 2,
            "toMap": 28,
            "toScene": "ForestC",
            "x": 43,
            "y": 833,
            "portalId": 1,
            "requirement": 4200
        }),
        new MapExitBase(53, <MapExitModel>{
            "map": 28,
            "exit": 0,
            "toMap": 27,
            "toScene": "ForestB",
            "x": 820,
            "y": 69,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(54, <MapExitModel>{
            "map": 29,
            "exit": 0,
            "toMap": 27,
            "toScene": "ForestB",
            "x": 16,
            "y": 471,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(55, <MapExitModel>{
            "map": 30,
            "exit": 0,
            "toMap": 13,
            "toScene": "TreeInteriorA",
            "x": 514,
            "y": 90,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(56, <MapExitModel>{
            "map": 31,
            "exit": 0,
            "toMap": 18,
            "toScene": "TreeInteriorB",
            "x": 37,
            "y": 361,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(57, <MapExitModel>{
            "map": 32,
            "exit": 0,
            "toMap": 12,
            "toScene": "MininggE",
            "x": 152,
            "y": 89,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(58, <MapExitModel>{
            "map": 36,
            "exit": 0,
            "toMap": 2,
            "toScene": "GrasslandsB",
            "x": 718,
            "y": 288,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(59, <MapExitModel>{
            "map": 37,
            "exit": 0,
            "toMap": undefined,
            "toScene": "PREVIOUSMAP",
            "x": 426,
            "y": 582,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(60, <MapExitModel>{
            "map": 38,
            "exit": 0,
            "toMap": 9,
            "toScene": "SewerC",
            "x": 806,
            "y": 95,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(61, <MapExitModel>{
            "map": 39,
            "exit": 0,
            "toMap": 2,
            "toScene": "GrasslandsB",
            "x": 17,
            "y": 345,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(62, <MapExitModel>{
            "map": 42,
            "exit": 0,
            "toMap": 17,
            "toScene": "GrasslandsD",
            "x": 60,
            "y": 306,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(63, <MapExitModel>{
            "map": 43,
            "exit": 0,
            "toMap": undefined,
            "toScene": "PREVIOUSMAP",
            "x": 12,
            "y": 532,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(64, <MapExitModel>{
            "map": 50,
            "exit": 0,
            "toMap": 54,
            "toScene": "zFishingA",
            "x": 12,
            "y": 342,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(65, <MapExitModel>{
            "map": 50,
            "exit": 1,
            "toMap": 100,
            "toScene": "ySnowaTown",
            "x": 327,
            "y": 105,
            "portalId": 0,
            "requirement": 1
        }),
        new MapExitBase(66, <MapExitModel>{
            "map": 50,
            "exit": 2,
            "toMap": 51,
            "toScene": "zDesertCalmA",
            "x": 1019,
            "y": 341,
            "portalId": 1,
            "requirement": 0
        }),
        new MapExitBase(67, <MapExitModel>{
            "map": 50,
            "exit": 3,
            "toMap": 0,
            "toScene": "GrasslandaTown",
            "x": 640,
            "y": 341,
            "portalId": 2,
            "requirement": 0
        }),
        new MapExitBase(68, <MapExitModel>{
            "map": 51,
            "exit": 0,
            "toMap": 50,
            "toScene": "zDesertaTown",
            "x": 6,
            "y": 323,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(69, <MapExitModel>{
            "map": 51,
            "exit": 1,
            "toMap": 52,
            "toScene": "zDesertCalmB",
            "x": 1150,
            "y": 271,
            "portalId": 0,
            "requirement": 100
        }),
        new MapExitBase(70, <MapExitModel>{
            "map": 52,
            "exit": 0,
            "toMap": 51,
            "toScene": "zDesertCalmA",
            "x": 6,
            "y": 255,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(71, <MapExitModel>{
            "map": 52,
            "exit": 1,
            "toMap": 53,
            "toScene": "zDesertCalmC",
            "x": 905,
            "y": 254,
            "portalId": 0,
            "requirement": 120
        }),
        new MapExitBase(72, <MapExitModel>{
            "map": 52,
            "exit": 2,
            "toMap": 67,
            "toScene": "zDesertCavernA",
            "x": 425,
            "y": 927,
            "portalId": 1,
            "requirement": 1000
        }),
        new MapExitBase(73, <MapExitModel>{
            "map": 53,
            "exit": 0,
            "toMap": 52,
            "toScene": "zDesertCalmB",
            "x": 8,
            "y": 599,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(74, <MapExitModel>{
            "map": 53,
            "exit": 1,
            "toMap": 57,
            "toScene": "zDesertMildA",
            "x": 1059,
            "y": 232,
            "portalId": 0,
            "requirement": 150
        }),
        new MapExitBase(75, <MapExitModel>{
            "map": 54,
            "exit": 0,
            "toMap": 50,
            "toScene": "zDesertaTown",
            "x": 1191,
            "y": 220,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(76, <MapExitModel>{
            "map": 54,
            "exit": 1,
            "toMap": 55,
            "toScene": "zFishingB",
            "x": 5,
            "y": 301,
            "portalId": 0,
            "requirement": 15
        }),
        new MapExitBase(77, <MapExitModel>{
            "map": 55,
            "exit": 0,
            "toMap": 54,
            "toScene": "zFishingA",
            "x": 1482,
            "y": 299,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(78, <MapExitModel>{
            "map": 55,
            "exit": 1,
            "toMap": 61,
            "toScene": "zFishingC",
            "x": 13,
            "y": 302,
            "portalId": 0,
            "requirement": 30
        }),
        new MapExitBase(79, <MapExitModel>{
            "map": 57,
            "exit": 0,
            "toMap": 53,
            "toScene": "zDesertCalmC",
            "x": 1229,
            "y": 359,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(80, <MapExitModel>{
            "map": 57,
            "exit": 1,
            "toMap": 58,
            "toScene": "zDesertMildB",
            "x": 39,
            "y": 105,
            "portalId": 0,
            "requirement": 200
        }),
        new MapExitBase(81, <MapExitModel>{
            "map": 58,
            "exit": 0,
            "toMap": 57,
            "toScene": "zDesertMildA",
            "x": 896,
            "y": 515,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(82, <MapExitModel>{
            "map": 58,
            "exit": 1,
            "toMap": 59,
            "toScene": "zDesertMildC",
            "x": 18,
            "y": 196,
            "portalId": 0,
            "requirement": 250
        }),
        new MapExitBase(83, <MapExitModel>{
            "map": 59,
            "exit": 0,
            "toMap": 58,
            "toScene": "zDesertMildB",
            "x": 1228,
            "y": 597,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(84, <MapExitModel>{
            "map": 59,
            "exit": 1,
            "toMap": 60,
            "toScene": "zDesertMildD",
            "x": 10,
            "y": 203,
            "portalId": 0,
            "requirement": 300
        }),
        new MapExitBase(85, <MapExitModel>{
            "map": 60,
            "exit": 0,
            "toMap": 59,
            "toScene": "zDesertMildC",
            "x": 21,
            "y": 156,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(86, <MapExitModel>{
            "map": 60,
            "exit": 1,
            "toMap": 62,
            "toScene": "zDesertNightA",
            "x": 1725,
            "y": 117,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(87, <MapExitModel>{
            "map": 61,
            "exit": 0,
            "toMap": 55,
            "toScene": "zFishingB",
            "x": 1282,
            "y": 239,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(88, <MapExitModel>{
            "map": 62,
            "exit": 0,
            "toMap": 60,
            "toScene": "zDesertMildD",
            "x": 259,
            "y": 496,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(89, <MapExitModel>{
            "map": 62,
            "exit": 1,
            "toMap": 63,
            "toScene": "zDesertNightB",
            "x": 1277,
            "y": 462,
            "portalId": 0,
            "requirement": 1000
        }),
        new MapExitBase(90, <MapExitModel>{
            "map": 63,
            "exit": 0,
            "toMap": 62,
            "toScene": "zDesertNightA",
            "x": 19,
            "y": 105,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(91, <MapExitModel>{
            "map": 63,
            "exit": 1,
            "toMap": 64,
            "toScene": "zDesertNightC",
            "x": 1523,
            "y": 328,
            "portalId": 0,
            "requirement": 2000
        }),
        new MapExitBase(92, <MapExitModel>{
            "map": 64,
            "exit": 0,
            "toMap": 63,
            "toScene": "zDesertNightB",
            "x": 503,
            "y": 687,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(93, <MapExitModel>{
            "map": 64,
            "exit": 1,
            "toMap": 65,
            "toScene": "zDesertNightD",
            "x": 1170,
            "y": 894,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(94, <MapExitModel>{
            "map": 64,
            "exit": 2,
            "toMap": 69,
            "toScene": "zDesertMummy",
            "x": 236,
            "y": 538,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(95, <MapExitModel>{
            "map": 65,
            "exit": 0,
            "toMap": 64,
            "toScene": "zDesertNightC",
            "x": 432,
            "y": 196,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(96, <MapExitModel>{
            "map": 66,
            "exit": 0,
            "toMap": 65,
            "toScene": "zDesertNightD",
            "x": 1329,
            "y": 352,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(97, <MapExitModel>{
            "map": 67,
            "exit": 0,
            "toMap": 52,
            "toScene": "zDesertCalmB",
            "x": 565,
            "y": 337,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(98, <MapExitModel>{
            "map": 67,
            "exit": 1,
            "toMap": 70,
            "toScene": "zDesertCavernB",
            "x": 799,
            "y": 331,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(99, <MapExitModel>{
            "map": 68,
            "exit": 0,
            "toMap": 52,
            "toScene": "zDesertCalmB",
            "x": 840,
            "y": 130,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(100, <MapExitModel>{
            "map": 69,
            "exit": 0,
            "toMap": 64,
            "toScene": "zDesertNightC",
            "x": 195,
            "y": 72,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(101, <MapExitModel>{
            "map": 70,
            "exit": 0,
            "toMap": 67,
            "toScene": "zDesertCavernA",
            "x": 833,
            "y": 336,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(102, <MapExitModel>{
            "map": 71,
            "exit": 0,
            "toMap": 67,
            "toScene": "zDesertCavernA",
            "x": 1139,
            "y": 530,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(103, <MapExitModel>{
            "map": 72,
            "exit": 0,
            "toMap": 72,
            "toScene": "zFishingD",
            "x": 1211,
            "y": 184,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(104, <MapExitModel>{
            "map": 73,
            "exit": 0,
            "toMap": 53,
            "toScene": "zDesertCalmC",
            "x": 118,
            "y": 334,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(105, <MapExitModel>{
            "map": 100,
            "exit": 0,
            "toMap": 101,
            "toScene": "ySnowA1",
            "x": 1221,
            "y": 435,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(106, <MapExitModel>{
            "map": 100,
            "exit": 1,
            "toMap": 150,
            "toScene": "xSpaceaaTown",
            "x": 135,
            "y": 105,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(107, <MapExitModel>{
            "map": 100,
            "exit": 2,
            "toMap": 102,
            "toScene": "ySnowZ1",
            "x": 22,
            "y": 668,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(108, <MapExitModel>{
            "map": 100,
            "exit": 3,
            "toMap": 50,
            "toScene": "zDesertaTown",
            "x": 964,
            "y": 668,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(109, <MapExitModel>{
            "map": 100,
            "exit": 4,
            "toMap": 118,
            "toScene": "ySnowA4",
            "x": 598,
            "y": 599,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(110, <MapExitModel>{
            "map": 101,
            "exit": 0,
            "toMap": 100,
            "toScene": "ySnowaTown",
            "x": 557,
            "y": 601,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(111, <MapExitModel>{
            "map": 101,
            "exit": 1,
            "toMap": 103,
            "toScene": "ySnowA2",
            "x": 581,
            "y": 88,
            "portalId": 0,
            "requirement": 1000
        }),
        new MapExitBase(112, <MapExitModel>{
            "map": 102,
            "exit": 0,
            "toMap": 100,
            "toScene": "ySnowaTown",
            "x": 1284,
            "y": 534,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(113, <MapExitModel>{
            "map": 103,
            "exit": 0,
            "toMap": 101,
            "toScene": "ySnowA1",
            "x": 83,
            "y": 508,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(114, <MapExitModel>{
            "map": 103,
            "exit": 1,
            "toMap": 104,
            "toScene": "ySnowA3",
            "x": 891,
            "y": 144,
            "portalId": 0,
            "requirement": 2000
        }),
        new MapExitBase(115, <MapExitModel>{
            "map": 104,
            "exit": 0,
            "toMap": 103,
            "toScene": "ySnowA2",
            "x": 125,
            "y": 371,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(116, <MapExitModel>{
            "map": 104,
            "exit": 1,
            "toMap": 105,
            "toScene": "ySnowB1",
            "x": 1145,
            "y": 563,
            "portalId": 0,
            "requirement": 3000
        }),
        new MapExitBase(117, <MapExitModel>{
            "map": 104,
            "exit": 2,
            "toMap": 116,
            "toScene": "ySnowD1",
            "x": 645,
            "y": 59,
            "portalId": 1,
            "requirement": 100000
        }),
        new MapExitBase(118, <MapExitModel>{
            "map": 105,
            "exit": 0,
            "toMap": 104,
            "toScene": "ySnowA3",
            "x": 43,
            "y": 46,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(119, <MapExitModel>{
            "map": 105,
            "exit": 1,
            "toMap": 106,
            "toScene": "ySnowB2",
            "x": 890,
            "y": 265,
            "portalId": 0,
            "requirement": 4000
        }),
        new MapExitBase(120, <MapExitModel>{
            "map": 106,
            "exit": 0,
            "toMap": 105,
            "toScene": "ySnowB1",
            "x": 92,
            "y": 142,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(121, <MapExitModel>{
            "map": 106,
            "exit": 1,
            "toMap": 107,
            "toScene": "ySnowB3",
            "x": 833,
            "y": 482,
            "portalId": 0,
            "requirement": 6000
        }),
        new MapExitBase(122, <MapExitModel>{
            "map": 107,
            "exit": 0,
            "toMap": 106,
            "toScene": "ySnowB2",
            "x": 9,
            "y": 24,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(123, <MapExitModel>{
            "map": 107,
            "exit": 1,
            "toMap": 108,
            "toScene": "ySnowB4",
            "x": 1830,
            "y": 385,
            "portalId": 0,
            "requirement": 8000
        }),
        new MapExitBase(124, <MapExitModel>{
            "map": 108,
            "exit": 0,
            "toMap": 107,
            "toScene": "ySnowB3",
            "x": 12,
            "y": 351,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(125, <MapExitModel>{
            "map": 108,
            "exit": 1,
            "toMap": 109,
            "toScene": "ySnowB5",
            "x": 1166,
            "y": 87,
            "portalId": 0,
            "requirement": 11000
        }),
        new MapExitBase(126, <MapExitModel>{
            "map": 109,
            "exit": 0,
            "toMap": 108,
            "toScene": "ySnowB4",
            "x": 532,
            "y": 925,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(127, <MapExitModel>{
            "map": 109,
            "exit": 1,
            "toMap": 110,
            "toScene": "ySnowC1",
            "x": 648,
            "y": 112,
            "portalId": 0,
            "requirement": 15000
        }),
        new MapExitBase(128, <MapExitModel>{
            "map": 110,
            "exit": 0,
            "toMap": 109,
            "toScene": "ySnowB5",
            "x": 855,
            "y": 529,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(129, <MapExitModel>{
            "map": 110,
            "exit": 1,
            "toMap": 111,
            "toScene": "ySnowC2",
            "x": 40,
            "y": 50,
            "portalId": 0,
            "requirement": 18000
        }),
        new MapExitBase(130, <MapExitModel>{
            "map": 111,
            "exit": 0,
            "toMap": 110,
            "toScene": "ySnowC1",
            "x": 1139,
            "y": 530,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(131, <MapExitModel>{
            "map": 111,
            "exit": 1,
            "toMap": 112,
            "toScene": "ySnowC3",
            "x": 81,
            "y": 105,
            "portalId": 0,
            "requirement": 22000
        }),
        new MapExitBase(132, <MapExitModel>{
            "map": 112,
            "exit": 0,
            "toMap": 111,
            "toScene": "ySnowC2",
            "x": 800,
            "y": 773,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(133, <MapExitModel>{
            "map": 112,
            "exit": 1,
            "toMap": 113,
            "toScene": "ySnowC4",
            "x": 574,
            "y": 601,
            "portalId": 0,
            "requirement": 35000
        }),
        new MapExitBase(134, <MapExitModel>{
            "map": 113,
            "exit": 0,
            "toMap": 112,
            "toScene": "ySnowC3",
            "x": 269,
            "y": 443,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(135, <MapExitModel>{
            "map": 114,
            "exit": 0,
            "toMap": 113,
            "toScene": "ySnowC4",
            "x": 1336,
            "y": 464,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(136, <MapExitModel>{
            "map": 115,
            "exit": 0,
            "toMap": 103,
            "toScene": "ySnowA2",
            "x": 77,
            "y": 382,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(137, <MapExitModel>{
            "map": 116,
            "exit": 0,
            "toMap": 104,
            "toScene": "ySnowA3",
            "x": 732,
            "y": 638,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(138, <MapExitModel>{
            "map": 116,
            "exit": 1,
            "toMap": 117,
            "toScene": "ySnowD2",
            "x": 104,
            "y": 75,
            "portalId": 0,
            "requirement": 250000
        }),
        new MapExitBase(139, <MapExitModel>{
            "map": 117,
            "exit": 0,
            "toMap": 116,
            "toScene": "ySnowD1",
            "x": 314,
            "y": 368,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(140, <MapExitModel>{
            "map": 118,
            "exit": 0,
            "toMap": 100,
            "toScene": "ySnowaTown",
            "x": 900,
            "y": 348,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(141, <MapExitModel>{
            "map": 119,
            "exit": 0,
            "toMap": 118,
            "toScene": "ySnowA4",
            "x": 580,
            "y": 925,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(142, <MapExitModel>{
            "map": 120,
            "exit": 0,
            "toMap": 117,
            "toScene": "ySnowD2",
            "x": 522,
            "y": 377,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(143, <MapExitModel>{
            "map": 150,
            "exit": 0,
            "toMap": 100,
            "toScene": "ySnowaTown",
            "x": 1239,
            "y": 785,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(144, <MapExitModel>{
            "map": 150,
            "exit": 1,
            "toMap": 200,
            "toScene": "wLavaaTown",
            "x": 1867,
            "y": 343,
            "portalId": 0,
            "requirement": 1
        }),
        new MapExitBase(145, <MapExitModel>{
            "map": 150,
            "exit": 2,
            "toMap": 151,
            "toScene": "xSpaceA1",
            "x": 1235,
            "y": 307,
            "portalId": 1,
            "requirement": 0
        }),
        new MapExitBase(146, <MapExitModel>{
            "map": 151,
            "exit": 0,
            "toMap": 150,
            "toScene": "xSpaceaaTown",
            "x": 879,
            "y": 188,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(147, <MapExitModel>{
            "map": 151,
            "exit": 1,
            "toMap": 152,
            "toScene": "xSpaceA2",
            "x": 30,
            "y": 330,
            "portalId": 0,
            "requirement": 5000
        }),
        new MapExitBase(148, <MapExitModel>{
            "map": 152,
            "exit": 0,
            "toMap": 151,
            "toScene": "xSpaceA1",
            "x": 1139,
            "y": 132,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(149, <MapExitModel>{
            "map": 152,
            "exit": 1,
            "toMap": 153,
            "toScene": "xSpaceA3",
            "x": 468,
            "y": 570,
            "portalId": 0,
            "requirement": 12000
        }),
        new MapExitBase(150, <MapExitModel>{
            "map": 153,
            "exit": 0,
            "toMap": 152,
            "toScene": "xSpaceA2",
            "x": 830,
            "y": 530,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(151, <MapExitModel>{
            "map": 153,
            "exit": 1,
            "toMap": 154,
            "toScene": "xSpaceA4",
            "x": 30,
            "y": 240,
            "portalId": 0,
            "requirement": 18000
        }),
        new MapExitBase(152, <MapExitModel>{
            "map": 154,
            "exit": 0,
            "toMap": 153,
            "toScene": "xSpaceA3",
            "x": 1335,
            "y": 352,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(153, <MapExitModel>{
            "map": 154,
            "exit": 1,
            "toMap": 155,
            "toScene": "xSpaceB1",
            "x": 113,
            "y": 283,
            "portalId": 0,
            "requirement": 25000
        }),
        new MapExitBase(154, <MapExitModel>{
            "map": 155,
            "exit": 0,
            "toMap": 154,
            "toScene": "xSpaceA4",
            "x": 1044,
            "y": 194,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(155, <MapExitModel>{
            "map": 155,
            "exit": 1,
            "toMap": 156,
            "toScene": "xSpaceB2",
            "x": 44,
            "y": 307,
            "portalId": 0,
            "requirement": 40000
        }),
        new MapExitBase(156, <MapExitModel>{
            "map": 156,
            "exit": 0,
            "toMap": 155,
            "toScene": "xSpaceB1",
            "x": 611,
            "y": 452,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(157, <MapExitModel>{
            "map": 156,
            "exit": 1,
            "toMap": 157,
            "toScene": "xSpaceB3",
            "x": 522,
            "y": 146,
            "portalId": 0,
            "requirement": 60000
        }),
        new MapExitBase(158, <MapExitModel>{
            "map": 157,
            "exit": 0,
            "toMap": 156,
            "toScene": "xSpaceB2",
            "x": 1264,
            "y": 334,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(159, <MapExitModel>{
            "map": 157,
            "exit": 1,
            "toMap": 158,
            "toScene": "xSpaceB4",
            "x": 65,
            "y": 163,
            "portalId": 0,
            "requirement": 90000
        }),
        new MapExitBase(160, <MapExitModel>{
            "map": 158,
            "exit": 0,
            "toMap": 157,
            "toScene": "xSpaceB3",
            "x": 15,
            "y": 441,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(161, <MapExitModel>{
            "map": 158,
            "exit": 1,
            "toMap": 159,
            "toScene": "xSpaceB5",
            "x": 1323,
            "y": 392,
            "portalId": 0,
            "requirement": 120000
        }),
        new MapExitBase(162, <MapExitModel>{
            "map": 159,
            "exit": 0,
            "toMap": 158,
            "toScene": "xSpaceB4",
            "x": 52,
            "y": 363,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(163, <MapExitModel>{
            "map": 159,
            "exit": 1,
            "toMap": 160,
            "toScene": "xSpaceC1",
            "x": 1424,
            "y": 68,
            "portalId": 0,
            "requirement": 150000
        }),
        new MapExitBase(164, <MapExitModel>{
            "map": 160,
            "exit": 0,
            "toMap": 159,
            "toScene": "xSpaceB5",
            "x": 64,
            "y": 338,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(165, <MapExitModel>{
            "map": 160,
            "exit": 1,
            "toMap": 161,
            "toScene": "xSpaceC2",
            "x": 951,
            "y": 197,
            "portalId": 0,
            "requirement": 190000
        }),
        new MapExitBase(166, <MapExitModel>{
            "map": 161,
            "exit": 0,
            "toMap": 160,
            "toScene": "xSpaceC1",
            "x": 695,
            "y": 996,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(167, <MapExitModel>{
            "map": 161,
            "exit": 1,
            "toMap": 162,
            "toScene": "xSpaceC3",
            "x": 755,
            "y": 665,
            "portalId": 0,
            "requirement": 250000
        }),
        new MapExitBase(168, <MapExitModel>{
            "map": 162,
            "exit": 0,
            "toMap": 161,
            "toScene": "xSpaceC2",
            "x": 72,
            "y": 113,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(169, <MapExitModel>{
            "map": 162,
            "exit": 1,
            "toMap": 163,
            "toScene": "xSpaceC4",
            "x": 681,
            "y": 491,
            "portalId": 0,
            "requirement": 300000
        }),
        new MapExitBase(170, <MapExitModel>{
            "map": 163,
            "exit": 0,
            "toMap": 162,
            "toScene": "xSpaceC3",
            "x": 446,
            "y": 144,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(171, <MapExitModel>{
            "map": 164,
            "exit": 0,
            "toMap": 152,
            "toScene": "xSpaceA2",
            "x": 829,
            "y": 351,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(172, <MapExitModel>{
            "map": 165,
            "exit": 0,
            "toMap": 163,
            "toScene": "xSpaceC4",
            "x": 0,
            "y": 336,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(173, <MapExitModel>{
            "map": 166,
            "exit": 0,
            "toMap": 161,
            "toScene": "xSpaceC2",
            "x": 10,
            "y": 999,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(174, <MapExitModel>{
            "map": 200,
            "exit": 0,
            "toMap": 150,
            "toScene": "xSpaceaaTown",
            "x": 970,
            "y": 582,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(175, <MapExitModel>{
            "map": 200,
            "exit": 1,
            "toMap": 250,
            "toScene": "vSpiritaTown",
            "x": 1385,
            "y": 342,
            "portalId": 0,
            "requirement": 1
        }),
        new MapExitBase(176, <MapExitModel>{
            "map": 200,
            "exit": 2,
            "toMap": 201,
            "toScene": "wLavaA1",
            "x": 329,
            "y": 805,
            "portalId": 1,
            "requirement": 0
        }),
        new MapExitBase(177, <MapExitModel>{
            "map": 201,
            "exit": 0,
            "toMap": 200,
            "toScene": "wLavaaTown",
            "x": 859,
            "y": 166,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(178, <MapExitModel>{
            "map": 201,
            "exit": 1,
            "toMap": 202,
            "toScene": "wLavaA2",
            "x": 60,
            "y": 480,
            "portalId": 0,
            "requirement": 15000
        }),
        new MapExitBase(179, <MapExitModel>{
            "map": 202,
            "exit": 0,
            "toMap": 201,
            "toScene": "wLavaA1",
            "x": 350,
            "y": 215,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(180, <MapExitModel>{
            "map": 202,
            "exit": 1,
            "toMap": 203,
            "toScene": "wLavaA3",
            "x": 675,
            "y": 783,
            "portalId": 0,
            "requirement": 25000
        }),
        new MapExitBase(181, <MapExitModel>{
            "map": 203,
            "exit": 0,
            "toMap": 202,
            "toScene": "wLavaA2",
            "x": 168,
            "y": 195,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(182, <MapExitModel>{
            "map": 203,
            "exit": 1,
            "toMap": 204,
            "toScene": "wLavaA4",
            "x": 91,
            "y": 617,
            "portalId": 0,
            "requirement": 40000
        }),
        new MapExitBase(183, <MapExitModel>{
            "map": 203,
            "exit": 2,
            "toMap": 216,
            "toScene": "wLavaAhole",
            "x": 800,
            "y": 278,
            "portalId": 1,
            "requirement": undefined
        }),
        new MapExitBase(184, <MapExitModel>{
            "map": 204,
            "exit": 0,
            "toMap": 203,
            "toScene": "wLavaA3",
            "x": 891,
            "y": 274,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(185, <MapExitModel>{
            "map": 204,
            "exit": 1,
            "toMap": 205,
            "toScene": "wLavaA5",
            "x": 21,
            "y": 334,
            "portalId": 0,
            "requirement": 50000
        }),
        new MapExitBase(186, <MapExitModel>{
            "map": 205,
            "exit": 0,
            "toMap": 204,
            "toScene": "wLavaA4",
            "x": 1296,
            "y": 564,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(187, <MapExitModel>{
            "map": 205,
            "exit": 1,
            "toMap": 206,
            "toScene": "wLavaB1",
            "x": 77,
            "y": 631,
            "portalId": 0,
            "requirement": 75000
        }),
        new MapExitBase(188, <MapExitModel>{
            "map": 206,
            "exit": 0,
            "toMap": 205,
            "toScene": "wLavaA5",
            "x": 1186,
            "y": 222,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(189, <MapExitModel>{
            "map": 206,
            "exit": 1,
            "toMap": 207,
            "toScene": "wLavaB2",
            "x": 19,
            "y": 226,
            "portalId": 0,
            "requirement": 100000
        }),
        new MapExitBase(190, <MapExitModel>{
            "map": 207,
            "exit": 0,
            "toMap": 206,
            "toScene": "wLavaB1",
            "x": 886,
            "y": 567,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(191, <MapExitModel>{
            "map": 207,
            "exit": 1,
            "toMap": 208,
            "toScene": "wLavaB3",
            "x": 31,
            "y": 58,
            "portalId": 0,
            "requirement": 200000
        }),
        new MapExitBase(192, <MapExitModel>{
            "map": 208,
            "exit": 0,
            "toMap": 207,
            "toScene": "wLavaB2",
            "x": 1209,
            "y": 142,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(193, <MapExitModel>{
            "map": 208,
            "exit": 1,
            "toMap": 209,
            "toScene": "wLavaB4",
            "x": 75,
            "y": 332,
            "portalId": 0,
            "requirement": 300000
        }),
        new MapExitBase(194, <MapExitModel>{
            "map": 209,
            "exit": 0,
            "toMap": 208,
            "toScene": "wLavaB3",
            "x": 853,
            "y": 565,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(195, <MapExitModel>{
            "map": 209,
            "exit": 1,
            "toMap": 210,
            "toScene": "wLavaB5",
            "x": 17,
            "y": 521,
            "portalId": 0,
            "requirement": 450000
        }),
        new MapExitBase(196, <MapExitModel>{
            "map": 210,
            "exit": 0,
            "toMap": 209,
            "toScene": "wLavaB4",
            "x": 1330,
            "y": 310,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(197, <MapExitModel>{
            "map": 210,
            "exit": 1,
            "toMap": 211,
            "toScene": "wLavaB6",
            "x": 94,
            "y": 250,
            "portalId": 0,
            "requirement": 600000
        }),
        new MapExitBase(198, <MapExitModel>{
            "map": 211,
            "exit": 0,
            "toMap": 210,
            "toScene": "wLavaB5",
            "x": 1211,
            "y": 184,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(199, <MapExitModel>{
            "map": 211,
            "exit": 1,
            "toMap": 212,
            "toScene": "wLavaC1",
            "x": 1157,
            "y": 655,
            "portalId": 0,
            "requirement": 1000000
        }),
        new MapExitBase(200, <MapExitModel>{
            "map": 212,
            "exit": 0,
            "toMap": 211,
            "toScene": "wLavaB6",
            "x": 101,
            "y": 67,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(201, <MapExitModel>{
            "map": 212,
            "exit": 1,
            "toMap": 213,
            "toScene": "wLavaC2",
            "x": 1237,
            "y": 351,
            "portalId": 0,
            "requirement": 3000000
        }),
        new MapExitBase(202, <MapExitModel>{
            "map": 213,
            "exit": 0,
            "toMap": 212,
            "toScene": "wLavaC1",
            "x": 506,
            "y": 154,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(203, <MapExitModel>{
            "map": 214,
            "exit": 0,
            "toMap": 211,
            "toScene": "wLavaB6",
            "x": 140,
            "y": 586,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(204, <MapExitModel>{
            "map": 215,
            "exit": 0,
            "toMap": 202,
            "toScene": "wLavaA2",
            "x": 550,
            "y": 750,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(205, <MapExitModel>{
            "map": 216,
            "exit": 0,
            "toMap": 203,
            "toScene": "wLavaA3",
            "x": 905,
            "y": 297,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(206, <MapExitModel>{
            "map": 250,
            "exit": 0,
            "toMap": 200,
            "toScene": "wLavaaTown",
            "x": 1095,
            "y": 788,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(207, <MapExitModel>{
            "map": 250,
            "exit": 1,
            "toMap": 300,
            "toScene": "uAquaaTown",
            "x": 2164,
            "y": 818,
            "portalId": 0,
            "requirement": 1
        }),
        new MapExitBase(208, <MapExitModel>{
            "map": 250,
            "exit": 2,
            "toMap": 251,
            "toScene": "vSpiritA1",
            "x": 31,
            "y": 813,
            "portalId": 1,
            "requirement": 0
        }),
        new MapExitBase(209, <MapExitModel>{
            "map": 251,
            "exit": 0,
            "toMap": 250,
            "toScene": "vSpiritaTown",
            "x": 1315,
            "y": 430,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(210, <MapExitModel>{
            "map": 251,
            "exit": 1,
            "toMap": 252,
            "toScene": "vSpiritA2",
            "x": 23,
            "y": 400,
            "portalId": 0,
            "requirement": 30000
        }),
        new MapExitBase(211, <MapExitModel>{
            "map": 252,
            "exit": 0,
            "toMap": 251,
            "toScene": "vSpiritA1",
            "x": 1154,
            "y": 260,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(212, <MapExitModel>{
            "map": 252,
            "exit": 1,
            "toMap": 253,
            "toScene": "vSpiritA3",
            "x": 23,
            "y": 750,
            "portalId": 0,
            "requirement": 50000
        }),
        new MapExitBase(213, <MapExitModel>{
            "map": 253,
            "exit": 0,
            "toMap": 252,
            "toScene": "vSpiritA2",
            "x": 1345,
            "y": 461,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(214, <MapExitModel>{
            "map": 253,
            "exit": 1,
            "toMap": 254,
            "toScene": "vSpiritA4",
            "x": 23,
            "y": 458,
            "portalId": 0,
            "requirement": 100000
        }),
        new MapExitBase(215, <MapExitModel>{
            "map": 254,
            "exit": 0,
            "toMap": 253,
            "toScene": "vSpiritA3",
            "x": 1345,
            "y": 548,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(216, <MapExitModel>{
            "map": 254,
            "exit": 1,
            "toMap": 255,
            "toScene": "vSpiritA5",
            "x": 14,
            "y": 576,
            "portalId": 0,
            "requirement": 250000
        }),
        new MapExitBase(217, <MapExitModel>{
            "map": 255,
            "exit": 0,
            "toMap": 254,
            "toScene": "vSpiritA4",
            "x": 1358,
            "y": 470,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(218, <MapExitModel>{
            "map": 255,
            "exit": 1,
            "toMap": 256,
            "toScene": "vSpiritB1",
            "x": 51,
            "y": 204,
            "portalId": 0,
            "requirement": 400000
        }),
        new MapExitBase(219, <MapExitModel>{
            "map": 256,
            "exit": 0,
            "toMap": 255,
            "toScene": "vSpiritA5",
            "x": 834,
            "y": 950,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(220, <MapExitModel>{
            "map": 256,
            "exit": 1,
            "toMap": 257,
            "toScene": "vSpiritB2",
            "x": 869,
            "y": 386,
            "portalId": 0,
            "requirement": 1100000
        }),
        new MapExitBase(221, <MapExitModel>{
            "map": 257,
            "exit": 0,
            "toMap": 256,
            "toScene": "vSpiritB1",
            "x": 38,
            "y": 426,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(222, <MapExitModel>{
            "map": 257,
            "exit": 1,
            "toMap": 258,
            "toScene": "vSpiritB3",
            "x": 1357,
            "y": 426,
            "portalId": 0,
            "requirement": 3200000
        }),
        new MapExitBase(223, <MapExitModel>{
            "map": 258,
            "exit": 0,
            "toMap": 257,
            "toScene": "vSpiritB2",
            "x": 653,
            "y": 490,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(224, <MapExitModel>{
            "map": 258,
            "exit": 1,
            "toMap": 259,
            "toScene": "vSpiritB4",
            "x": 1126,
            "y": 143,
            "portalId": 0,
            "requirement": 8000000
        }),
        new MapExitBase(225, <MapExitModel>{
            "map": 259,
            "exit": 0,
            "toMap": 258,
            "toScene": "vSpiritB3",
            "x": 688,
            "y": 950,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(226, <MapExitModel>{
            "map": 259,
            "exit": 1,
            "toMap": 260,
            "toScene": "vSpiritC1",
            "x": 30,
            "y": 302,
            "portalId": 0,
            "requirement": 12000000
        }),
        new MapExitBase(227, <MapExitModel>{
            "map": 260,
            "exit": 0,
            "toMap": 259,
            "toScene": "vSpiritB4",
            "x": 1205,
            "y": 456,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(228, <MapExitModel>{
            "map": 260,
            "exit": 1,
            "toMap": 261,
            "toScene": "vSpiritC2",
            "x": 36,
            "y": 500,
            "portalId": 0,
            "requirement": 25000000
        }),
        new MapExitBase(229, <MapExitModel>{
            "map": 261,
            "exit": 0,
            "toMap": 260,
            "toScene": "vSpiritC1",
            "x": 1166,
            "y": 364,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(230, <MapExitModel>{
            "map": 261,
            "exit": 1,
            "toMap": 262,
            "toScene": "vSpiritD1",
            "x": 35,
            "y": 543,
            "portalId": 0,
            "requirement": 70000000
        }),
        new MapExitBase(231, <MapExitModel>{
            "map": 262,
            "exit": 0,
            "toMap": 261,
            "toScene": "vSpiritC2",
            "x": 894,
            "y": 711,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(232, <MapExitModel>{
            "map": 262,
            "exit": 1,
            "toMap": 263,
            "toScene": "vSpiritD2",
            "x": 311,
            "y": 78,
            "portalId": 0,
            "requirement": 100000000
        }),
        new MapExitBase(233, <MapExitModel>{
            "map": 263,
            "exit": 0,
            "toMap": 262,
            "toScene": "vSpiritD1",
            "x": 24,
            "y": 613,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(234, <MapExitModel>{
            "map": 263,
            "exit": 1,
            "toMap": 264,
            "toScene": "vSpiritD3",
            "x": 1201,
            "y": 402,
            "portalId": 0,
            "requirement": 150000000
        }),
        new MapExitBase(235, <MapExitModel>{
            "map": 264,
            "exit": 0,
            "toMap": 263,
            "toScene": "vSpiritD2",
            "x": 131,
            "y": 1099,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(236, <MapExitModel>{
            "map": 265,
            "exit": 0,
            "toMap": 252,
            "toScene": "vSpiritA2",
            "x": 433,
            "y": 584,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(237, <MapExitModel>{
            "map": 266,
            "exit": 0,
            "toMap": 264,
            "toScene": "vSpiritD3",
            "x": 6,
            "y": 580,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(238, <MapExitModel>{
            "map": 300,
            "exit": 0,
            "toMap": 250,
            "toScene": "vSpiritaTown",
            "x": 1248,
            "y": 794,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(239, <MapExitModel>{
            "map": 300,
            "exit": 1,
            "toMap": undefined,
            "toScene": "NEXTWORLD",
            "x": 1000,
            "y": 0,
            "portalId": 0,
            "requirement": 1
        }),
        new MapExitBase(240, <MapExitModel>{
            "map": 300,
            "exit": 2,
            "toMap": 301,
            "toScene": "uAquaA1",
            "x": 2745,
            "y": 808,
            "portalId": 1,
            "requirement": 0
        }),
        new MapExitBase(241, <MapExitModel>{
            "map": 301,
            "exit": 0,
            "toMap": 300,
            "toScene": "uAquaaTown",
            "x": 72,
            "y": 280,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(242, <MapExitModel>{
            "map": 301,
            "exit": 1,
            "toMap": 302,
            "toScene": "uAquaA2",
            "x": 100,
            "y": 602,
            "portalId": 0,
            "requirement": 100000
        }),
        new MapExitBase(243, <MapExitModel>{
            "map": 302,
            "exit": 0,
            "toMap": 301,
            "toScene": "uAquaA1",
            "x": 1222,
            "y": 369,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(244, <MapExitModel>{
            "map": 302,
            "exit": 1,
            "toMap": 303,
            "toScene": "uAquaA3",
            "x": 1349,
            "y": 1013,
            "portalId": 0,
            "requirement": 250000
        }),
        new MapExitBase(245, <MapExitModel>{
            "map": 303,
            "exit": 0,
            "toMap": 302,
            "toScene": "uAquaA2",
            "x": 415,
            "y": 371,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(246, <MapExitModel>{
            "map": 303,
            "exit": 1,
            "toMap": 307,
            "toScene": "uAquaA7",
            "x": 1743,
            "y": 587,
            "portalId": 0,
            "requirement": 10000000
        }),
        new MapExitBase(247, <MapExitModel>{
            "map": 303,
            "exit": 2,
            "toMap": 304,
            "toScene": "uAquaA4",
            "x": 49,
            "y": 581,
            "portalId": 1,
            "requirement": 1500000
        }),
        new MapExitBase(248, <MapExitModel>{
            "map": 304,
            "exit": 0,
            "toMap": 303,
            "toScene": "uAquaA3",
            "x": 831,
            "y": 247,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(249, <MapExitModel>{
            "map": 304,
            "exit": 1,
            "toMap": 305,
            "toScene": "uAquaA5",
            "x": 800,
            "y": 772,
            "portalId": 0,
            "requirement": 5000000
        }),
        new MapExitBase(250, <MapExitModel>{
            "map": 305,
            "exit": 0,
            "toMap": 304,
            "toScene": "uAquaA4",
            "x": 1238,
            "y": 309,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(251, <MapExitModel>{
            "map": 305,
            "exit": 1,
            "toMap": 315,
            "toScene": "uAquaB1",
            "x": 1177,
            "y": 1034,
            "portalId": 0,
            "requirement": 20000000
        }),
        new MapExitBase(252, <MapExitModel>{
            "map": 305,
            "exit": 2,
            "toMap": 306,
            "toScene": "uAquaA6",
            "x": 70,
            "y": 39,
            "portalId": 1,
            "requirement": 1000000
        }),
        new MapExitBase(253, <MapExitModel>{
            "map": 306,
            "exit": 0,
            "toMap": 305,
            "toScene": "uAquaA5",
            "x": 897,
            "y": 374,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(254, <MapExitModel>{
            "map": 307,
            "exit": 0,
            "toMap": 303,
            "toScene": "uAquaA3",
            "x": 24,
            "y": 482,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(255, <MapExitModel>{
            "map": 307,
            "exit": 1,
            "toMap": 310,
            "toScene": "uAquaA10",
            "x": 1275,
            "y": 388,
            "portalId": 0,
            "requirement": 250000000
        }),
        new MapExitBase(256, <MapExitModel>{
            "map": 307,
            "exit": 2,
            "toMap": 308,
            "toScene": "uAquaA8",
            "x": 187,
            "y": 70,
            "portalId": 1,
            "requirement": 20000000
        }),
        new MapExitBase(257, <MapExitModel>{
            "map": 308,
            "exit": 0,
            "toMap": 307,
            "toScene": "uAquaA7",
            "x": 805,
            "y": 735,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(258, <MapExitModel>{
            "map": 308,
            "exit": 1,
            "toMap": 309,
            "toScene": "uAquaA9",
            "x": 271,
            "y": 207,
            "portalId": 0,
            "requirement": 60000000
        }),
        new MapExitBase(259, <MapExitModel>{
            "map": 309,
            "exit": 0,
            "toMap": 308,
            "toScene": "uAquaA8",
            "x": 790,
            "y": 1027,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(260, <MapExitModel>{
            "map": 310,
            "exit": 0,
            "toMap": 307,
            "toScene": "uAquaA7",
            "x": 1065,
            "y": 502,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(261, <MapExitModel>{
            "map": 310,
            "exit": 1,
            "toMap": 311,
            "toScene": "uAquaA11",
            "x": 29,
            "y": 397,
            "portalId": 0,
            "requirement": 500000000
        }),
        new MapExitBase(262, <MapExitModel>{
            "map": 310,
            "exit": 2,
            "toMap": 310,
            "toScene": "uAquaA10",
            "x": 1970,
            "y": 460,
            "portalId": 1,
            "requirement": 75000000
        }),
        new MapExitBase(263, <MapExitModel>{
            "map": 311,
            "exit": 0,
            "toMap": 310,
            "toScene": "uAquaA10",
            "x": 1347,
            "y": 605,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(264, <MapExitModel>{
            "map": 311,
            "exit": 1,
            "toMap": 312,
            "toScene": "uAquaA12",
            "x": 714,
            "y": 322,
            "portalId": 0,
            "requirement": 1000000000
        }),
        new MapExitBase(265, <MapExitModel>{
            "map": 312,
            "exit": 0,
            "toMap": 311,
            "toScene": "uAquaA11",
            "x": 806,
            "y": 740,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(266, <MapExitModel>{
            "map": 315,
            "exit": 0,
            "toMap": 305,
            "toScene": "uAquaA5",
            "x": 96,
            "y": 245,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(267, <MapExitModel>{
            "map": 315,
            "exit": 1,
            "toMap": 316,
            "toScene": "uAquaB2",
            "x": 1149,
            "y": 1252,
            "portalId": 0,
            "requirement": 2000000
        }),
        new MapExitBase(268, <MapExitModel>{
            "map": 316,
            "exit": 0,
            "toMap": 315,
            "toScene": "uAquaB1",
            "x": 33,
            "y": 573,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(269, <MapExitModel>{
            "map": 316,
            "exit": 1,
            "toMap": 317,
            "toScene": "uAquaB3",
            "x": 1818,
            "y": 310,
            "portalId": 0,
            "requirement": 6000000
        }),
        new MapExitBase(270, <MapExitModel>{
            "map": 317,
            "exit": 0,
            "toMap": 316,
            "toScene": "uAquaB2",
            "x": 39,
            "y": 413,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(271, <MapExitModel>{
            "map": 317,
            "exit": 1,
            "toMap": 325,
            "toScene": "uAquaB11",
            "x": 518,
            "y": 787,
            "portalId": 0,
            "requirement": 1000000000
        }),
        new MapExitBase(272, <MapExitModel>{
            "map": 317,
            "exit": 2,
            "toMap": 318,
            "toScene": "uAquaB4",
            "x": 1233,
            "y": 430,
            "portalId": 1,
            "requirement": 40000000
        }),
        new MapExitBase(273, <MapExitModel>{
            "map": 318,
            "exit": 0,
            "toMap": 317,
            "toScene": "uAquaB3",
            "x": 25,
            "y": 692,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(274, <MapExitModel>{
            "map": 318,
            "exit": 1,
            "toMap": 319,
            "toScene": "uAquaB5",
            "x": 1526,
            "y": 535,
            "portalId": 0,
            "requirement": 60000000
        }),
        new MapExitBase(275, <MapExitModel>{
            "map": 319,
            "exit": 0,
            "toMap": 318,
            "toScene": "uAquaB4",
            "x": 10,
            "y": 685,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(276, <MapExitModel>{
            "map": 319,
            "exit": 1,
            "toMap": 320,
            "toScene": "uAquaB6",
            "x": 1466,
            "y": 136,
            "portalId": 0,
            "requirement": 125000000
        }),
        new MapExitBase(277, <MapExitModel>{
            "map": 320,
            "exit": 0,
            "toMap": 319,
            "toScene": "uAquaB5",
            "x": 77,
            "y": 540,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(278, <MapExitModel>{
            "map": 320,
            "exit": 1,
            "toMap": 321,
            "toScene": "uAquaB7",
            "x": 1425,
            "y": 657,
            "portalId": 0,
            "requirement": 250000000
        }),
        new MapExitBase(279, <MapExitModel>{
            "map": 321,
            "exit": 0,
            "toMap": 320,
            "toScene": "uAquaB6",
            "x": 146,
            "y": 302,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(280, <MapExitModel>{
            "map": 321,
            "exit": 1,
            "toMap": 322,
            "toScene": "uAquaB8",
            "x": 58,
            "y": 1022,
            "portalId": 0,
            "requirement": 350000000
        }),
        new MapExitBase(281, <MapExitModel>{
            "map": 322,
            "exit": 0,
            "toMap": 321,
            "toScene": "uAquaB7",
            "x": 1290,
            "y": 124,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(282, <MapExitModel>{
            "map": 322,
            "exit": 1,
            "toMap": 323,
            "toScene": "uAquaB9",
            "x": 92,
            "y": 812,
            "portalId": 0,
            "requirement": 500000000
        }),
        new MapExitBase(283, <MapExitModel>{
            "map": 323,
            "exit": 0,
            "toMap": 322,
            "toScene": "uAquaB8",
            "x": 1305,
            "y": 224,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(284, <MapExitModel>{
            "map": 323,
            "exit": 1,
            "toMap": 324,
            "toScene": "uAquaB10",
            "x": 514,
            "y": 588,
            "portalId": 0,
            "requirement": 750000000
        }),
        new MapExitBase(285, <MapExitModel>{
            "map": 324,
            "exit": 0,
            "toMap": 323,
            "toScene": "uAquaB9",
            "x": 820,
            "y": 337,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(286, <MapExitModel>{
            "map": 324,
            "exit": 1,
            "toMap": 324,
            "toScene": "uAquaB10",
            "x": 316,
            "y": 969,
            "portalId": 0,
            "requirement": 1000000000
        }),
        new MapExitBase(287, <MapExitModel>{
            "map": 325,
            "exit": 0,
            "toMap": 317,
            "toScene": "uAquaB3",
            "x": 991,
            "y": 99,
            "portalId": undefined,
            "requirement": undefined
        }),
        new MapExitBase(288, <MapExitModel>{
            "map": 325,
            "exit": 1,
            "toMap": 326,
            "toScene": "uAquaB12",
            "x": 1395,
            "y": 723,
            "portalId": 0,
            "requirement": 2000000000
        }),
        new MapExitBase(289, <MapExitModel>{
            "map": 326,
            "exit": 0,
            "toMap": 325,
            "toScene": "uAquaB11",
            "x": 42,
            "y": 256,
            "portalId": undefined,
            "requirement": undefined
        })    
]
}
