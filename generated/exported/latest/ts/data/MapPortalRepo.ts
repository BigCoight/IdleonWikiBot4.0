import { MapInfoModel } from '../model/mapInfoModel';

export class MapInfoBase { constructor(public index: number, public data: MapInfoModel) { } }



export const initMapPortalRepo = () => {
    return [    
        new MapInfoBase(0, <MapInfoModel>{
            "id": 0,
            "portalRequirements": [
                1,
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": 562,
            "worldMapLabelY": 167,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(1, <MapInfoModel>{
            "id": 1,
            "portalRequirements": [
                21
            ],
            "maxOnScreen": 15,
            "worldMapLabelX": 603,
            "worldMapLabelY": 190,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(2, <MapInfoModel>{
            "id": 2,
            "portalRequirements": [
                25
            ],
            "maxOnScreen": 34,
            "worldMapLabelX": 519,
            "worldMapLabelY": 211,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(3, <MapInfoModel>{
            "id": 3,
            "portalRequirements": [
                150,
                10
            ],
            "maxOnScreen": 34,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(4, <MapInfoModel>{
            "id": 4,
            "portalRequirements": [
                150
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(5, <MapInfoModel>{
            "id": 5,
            "portalRequirements": [
                150
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(6, <MapInfoModel>{
            "id": 6,
            "portalRequirements": [
                10
            ],
            "maxOnScreen": 11,
            "worldMapLabelX": 393,
            "worldMapLabelY": 154,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(7, <MapInfoModel>{
            "id": 7,
            "portalRequirements": [
                25,
                81
            ],
            "maxOnScreen": 20,
            "worldMapLabelX": 293,
            "worldMapLabelY": 165,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(8, <MapInfoModel>{
            "id": 8,
            "portalRequirements": [
                20000
            ],
            "maxOnScreen": 28,
            "worldMapLabelX": 532,
            "worldMapLabelY": 142,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(9, <MapInfoModel>{
            "id": 9,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 7,
            "worldMapLabelX": 470,
            "worldMapLabelY": 130,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(10, <MapInfoModel>{
            "id": 10,
            "portalRequirements": [
                40
            ],
            "maxOnScreen": 18,
            "worldMapLabelX": 345,
            "worldMapLabelY": 180,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(11, <MapInfoModel>{
            "id": 11,
            "portalRequirements": [
                50,
                60
            ],
            "maxOnScreen": 29,
            "worldMapLabelX": 356,
            "worldMapLabelY": 208,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(12, <MapInfoModel>{
            "id": 12,
            "portalRequirements": [
                60
            ],
            "maxOnScreen": 16,
            "worldMapLabelX": 254,
            "worldMapLabelY": 223,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(13, <MapInfoModel>{
            "id": 13,
            "portalRequirements": [
                2500,
                50000
            ],
            "maxOnScreen": 25,
            "worldMapLabelX": 754,
            "worldMapLabelY": 204,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(14, <MapInfoModel>{
            "id": 14,
            "portalRequirements": [
                50,
                2000
            ],
            "maxOnScreen": 22,
            "worldMapLabelX": 637,
            "worldMapLabelY": 220,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(15, <MapInfoModel>{
            "id": 15,
            "portalRequirements": [
                35000
            ],
            "maxOnScreen": 25,
            "worldMapLabelX": 501,
            "worldMapLabelY": 136,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(16, <MapInfoModel>{
            "id": 16,
            "portalRequirements": [
                60,
                3000
            ],
            "maxOnScreen": 25,
            "worldMapLabelX": 707,
            "worldMapLabelY": 236,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(17, <MapInfoModel>{
            "id": 17,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 15,
            "worldMapLabelX": 672,
            "worldMapLabelY": 170,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(18, <MapInfoModel>{
            "id": 18,
            "portalRequirements": [
                5000
            ],
            "maxOnScreen": 25,
            "worldMapLabelX": 765,
            "worldMapLabelY": 169,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(19, <MapInfoModel>{
            "id": 19,
            "portalRequirements": [
                90
            ],
            "maxOnScreen": 17,
            "worldMapLabelX": 755,
            "worldMapLabelY": 256,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(20, <MapInfoModel>{
            "id": 20,
            "portalRequirements": [
                7
            ],
            "maxOnScreen": 7,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(21, <MapInfoModel>{
            "id": 21,
            "portalRequirements": [
                5
            ],
            "maxOnScreen": 6,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(22, <MapInfoModel>{
            "id": 22,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(23, <MapInfoModel>{
            "id": 23,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(24, <MapInfoModel>{
            "id": 24,
            "portalRequirements": [
                120,
                2000
            ],
            "maxOnScreen": 16,
            "worldMapLabelX": 670,
            "worldMapLabelY": 269,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(25, <MapInfoModel>{
            "id": 25,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(26, <MapInfoModel>{
            "id": 26,
            "portalRequirements": [
                130
            ],
            "maxOnScreen": 21,
            "worldMapLabelX": 627,
            "worldMapLabelY": 299,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(27, <MapInfoModel>{
            "id": 27,
            "portalRequirements": [
                30,
                4200
            ],
            "maxOnScreen": 17,
            "worldMapLabelX": 545,
            "worldMapLabelY": 333,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(28, <MapInfoModel>{
            "id": 28,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 16,
            "worldMapLabelX": 530,
            "worldMapLabelY": 379,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(29, <MapInfoModel>{
            "id": 29,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(30, <MapInfoModel>{
            "id": 30,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 1,
            "worldMapLabelX": 793,
            "worldMapLabelY": 227,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(31, <MapInfoModel>{
            "id": 31,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 7,
            "worldMapLabelX": 793,
            "worldMapLabelY": 130,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(32, <MapInfoModel>{
            "id": 32,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 15,
            "worldMapLabelX": 318,
            "worldMapLabelY": 231,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(33, <MapInfoModel>{
            "id": 33,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(34, <MapInfoModel>{
            "id": 34,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(35, <MapInfoModel>{
            "id": 35,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(36, <MapInfoModel>{
            "id": 36,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": 635,
            "worldMapLabelY": 164,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(37, <MapInfoModel>{
            "id": 37,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 10,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(38, <MapInfoModel>{
            "id": 38,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 30,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(39, <MapInfoModel>{
            "id": 39,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 5,
            "worldMapLabelX": 488,
            "worldMapLabelY": 195,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(40, <MapInfoModel>{
            "id": 40,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 1,
            "worldMapLabelX": 518,
            "worldMapLabelY": 182,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(41, <MapInfoModel>{
            "id": 41,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": 600,
            "worldMapLabelY": 152,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(42, <MapInfoModel>{
            "id": 42,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 1,
            "worldMapLabelX": 662,
            "worldMapLabelY": 135,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(43, <MapInfoModel>{
            "id": 43,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 15,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(44, <MapInfoModel>{
            "id": 44,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(45, <MapInfoModel>{
            "id": 45,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(46, <MapInfoModel>{
            "id": 46,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(47, <MapInfoModel>{
            "id": 47,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(48, <MapInfoModel>{
            "id": 48,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(49, <MapInfoModel>{
            "id": 49,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(50, <MapInfoModel>{
            "id": 50,
            "portalRequirements": [
                1,
                0,
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": 315,
            "worldMapLabelY": 152,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(51, <MapInfoModel>{
            "id": 51,
            "portalRequirements": [
                100
            ],
            "maxOnScreen": 17,
            "worldMapLabelX": 388,
            "worldMapLabelY": 188,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(52, <MapInfoModel>{
            "id": 52,
            "portalRequirements": [
                120,
                1000
            ],
            "maxOnScreen": 21,
            "worldMapLabelX": 429,
            "worldMapLabelY": 263,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(53, <MapInfoModel>{
            "id": 53,
            "portalRequirements": [
                150
            ],
            "maxOnScreen": 18,
            "worldMapLabelX": 505,
            "worldMapLabelY": 277,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(54, <MapInfoModel>{
            "id": 54,
            "portalRequirements": [
                15
            ],
            "maxOnScreen": 2,
            "worldMapLabelX": 230,
            "worldMapLabelY": 157,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(55, <MapInfoModel>{
            "id": 55,
            "portalRequirements": [
                30
            ],
            "maxOnScreen": 3,
            "worldMapLabelX": 197,
            "worldMapLabelY": 185,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(56, <MapInfoModel>{
            "id": 56,
            "portalRequirements": [
                30
            ],
            "maxOnScreen": 3,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(57, <MapInfoModel>{
            "id": 57,
            "portalRequirements": [
                200
            ],
            "maxOnScreen": 15,
            "worldMapLabelX": 608,
            "worldMapLabelY": 273,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(58, <MapInfoModel>{
            "id": 58,
            "portalRequirements": [
                250
            ],
            "maxOnScreen": 18,
            "worldMapLabelX": 552,
            "worldMapLabelY": 233,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(59, <MapInfoModel>{
            "id": 59,
            "portalRequirements": [
                300
            ],
            "maxOnScreen": 14,
            "worldMapLabelX": 510,
            "worldMapLabelY": 192,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(60, <MapInfoModel>{
            "id": 60,
            "portalRequirements": [
                500,
                0
            ],
            "maxOnScreen": 17,
            "worldMapLabelX": 490,
            "worldMapLabelY": 125,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(61, <MapInfoModel>{
            "id": 61,
            "portalRequirements": [
                30
            ],
            "maxOnScreen": 3,
            "worldMapLabelX": 227,
            "worldMapLabelY": 215,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(62, <MapInfoModel>{
            "id": 62,
            "portalRequirements": [
                1000
            ],
            "maxOnScreen": 17,
            "worldMapLabelX": 566,
            "worldMapLabelY": 130,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(63, <MapInfoModel>{
            "id": 63,
            "portalRequirements": [
                2000
            ],
            "maxOnScreen": 15,
            "worldMapLabelX": 661,
            "worldMapLabelY": 129,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(64, <MapInfoModel>{
            "id": 64,
            "portalRequirements": [
                3000
            ],
            "maxOnScreen": 27,
            "worldMapLabelX": 740,
            "worldMapLabelY": 181,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(65, <MapInfoModel>{
            "id": 65,
            "portalRequirements": [
                1
            ],
            "maxOnScreen": 13,
            "worldMapLabelX": 732,
            "worldMapLabelY": 259,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(66, <MapInfoModel>{
            "id": 66,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": 802,
            "worldMapLabelY": 221,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(67, <MapInfoModel>{
            "id": 67,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 2,
            "worldMapLabelX": 479,
            "worldMapLabelY": 327,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(68, <MapInfoModel>{
            "id": 68,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": 375,
            "worldMapLabelY": 274,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(69, <MapInfoModel>{
            "id": 69,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 1,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(70, <MapInfoModel>{
            "id": 70,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 1,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(71, <MapInfoModel>{
            "id": 71,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 1,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(72, <MapInfoModel>{
            "id": 72,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 1,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(73, <MapInfoModel>{
            "id": 73,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 1,
            "worldMapLabelX": 442,
            "worldMapLabelY": 208,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(74, <MapInfoModel>{
            "id": 74,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(75, <MapInfoModel>{
            "id": 75,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(76, <MapInfoModel>{
            "id": 76,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(77, <MapInfoModel>{
            "id": 77,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(78, <MapInfoModel>{
            "id": 78,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(79, <MapInfoModel>{
            "id": 79,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(80, <MapInfoModel>{
            "id": 80,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(81, <MapInfoModel>{
            "id": 81,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(82, <MapInfoModel>{
            "id": 82,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(83, <MapInfoModel>{
            "id": 83,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(84, <MapInfoModel>{
            "id": 84,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(85, <MapInfoModel>{
            "id": 85,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(86, <MapInfoModel>{
            "id": 86,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(87, <MapInfoModel>{
            "id": 87,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(88, <MapInfoModel>{
            "id": 88,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(89, <MapInfoModel>{
            "id": 89,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(90, <MapInfoModel>{
            "id": 90,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(91, <MapInfoModel>{
            "id": 91,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(92, <MapInfoModel>{
            "id": 92,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(93, <MapInfoModel>{
            "id": 93,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(94, <MapInfoModel>{
            "id": 94,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(95, <MapInfoModel>{
            "id": 95,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(96, <MapInfoModel>{
            "id": 96,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(97, <MapInfoModel>{
            "id": 97,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(98, <MapInfoModel>{
            "id": 98,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(99, <MapInfoModel>{
            "id": 99,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(100, <MapInfoModel>{
            "id": 100,
            "portalRequirements": [
                1,
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": 263,
            "worldMapLabelY": 327,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(101, <MapInfoModel>{
            "id": 101,
            "portalRequirements": [
                1000
            ],
            "maxOnScreen": 16,
            "worldMapLabelX": 283,
            "worldMapLabelY": 275,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(102, <MapInfoModel>{
            "id": 102,
            "portalRequirements": [
                4000
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": 199,
            "worldMapLabelY": 265,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(103, <MapInfoModel>{
            "id": 103,
            "portalRequirements": [
                2000
            ],
            "maxOnScreen": 14,
            "worldMapLabelX": 294,
            "worldMapLabelY": 227,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(104, <MapInfoModel>{
            "id": 104,
            "portalRequirements": [
                3000,
                100000
            ],
            "maxOnScreen": 21,
            "worldMapLabelX": 363,
            "worldMapLabelY": 191,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(105, <MapInfoModel>{
            "id": 105,
            "portalRequirements": [
                4000
            ],
            "maxOnScreen": 19,
            "worldMapLabelX": 426,
            "worldMapLabelY": 224,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(106, <MapInfoModel>{
            "id": 106,
            "portalRequirements": [
                6000
            ],
            "maxOnScreen": 21,
            "worldMapLabelX": 484,
            "worldMapLabelY": 239,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(107, <MapInfoModel>{
            "id": 107,
            "portalRequirements": [
                8000
            ],
            "maxOnScreen": 19,
            "worldMapLabelX": 567,
            "worldMapLabelY": 259,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(108, <MapInfoModel>{
            "id": 108,
            "portalRequirements": [
                11000
            ],
            "maxOnScreen": 13,
            "worldMapLabelX": 683,
            "worldMapLabelY": 285,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(109, <MapInfoModel>{
            "id": 109,
            "portalRequirements": [
                15000
            ],
            "maxOnScreen": 18,
            "worldMapLabelX": 684,
            "worldMapLabelY": 245,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(110, <MapInfoModel>{
            "id": 110,
            "portalRequirements": [
                18000
            ],
            "maxOnScreen": 20,
            "worldMapLabelX": 698,
            "worldMapLabelY": 208,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(111, <MapInfoModel>{
            "id": 111,
            "portalRequirements": [
                22000
            ],
            "maxOnScreen": 20,
            "worldMapLabelX": 661,
            "worldMapLabelY": 167,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(112, <MapInfoModel>{
            "id": 112,
            "portalRequirements": [
                35000
            ],
            "maxOnScreen": 18,
            "worldMapLabelX": 611,
            "worldMapLabelY": 136,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(113, <MapInfoModel>{
            "id": 113,
            "portalRequirements": [
                120000
            ],
            "maxOnScreen": 22,
            "worldMapLabelX": 670,
            "worldMapLabelY": 121,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(114, <MapInfoModel>{
            "id": 114,
            "portalRequirements": [
                1000
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": 749,
            "worldMapLabelY": 126,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(115, <MapInfoModel>{
            "id": 115,
            "portalRequirements": [
                1000
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(116, <MapInfoModel>{
            "id": 116,
            "portalRequirements": [
                250000
            ],
            "maxOnScreen": 20,
            "worldMapLabelX": 353,
            "worldMapLabelY": 135,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(117, <MapInfoModel>{
            "id": 117,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 17,
            "worldMapLabelX": 287,
            "worldMapLabelY": 114,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(118, <MapInfoModel>{
            "id": 118,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 5,
            "worldMapLabelX": 294,
            "worldMapLabelY": 348,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(119, <MapInfoModel>{
            "id": 119,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 3,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(120, <MapInfoModel>{
            "id": 120,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 1,
            "worldMapLabelX": 310,
            "worldMapLabelY": 87,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(121, <MapInfoModel>{
            "id": 121,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(122, <MapInfoModel>{
            "id": 122,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(123, <MapInfoModel>{
            "id": 123,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(124, <MapInfoModel>{
            "id": 124,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(125, <MapInfoModel>{
            "id": 125,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(126, <MapInfoModel>{
            "id": 126,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(127, <MapInfoModel>{
            "id": 127,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(128, <MapInfoModel>{
            "id": 128,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(129, <MapInfoModel>{
            "id": 129,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(130, <MapInfoModel>{
            "id": 130,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(131, <MapInfoModel>{
            "id": 131,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(132, <MapInfoModel>{
            "id": 132,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(133, <MapInfoModel>{
            "id": 133,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(134, <MapInfoModel>{
            "id": 134,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(135, <MapInfoModel>{
            "id": 135,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(136, <MapInfoModel>{
            "id": 136,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(137, <MapInfoModel>{
            "id": 137,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(138, <MapInfoModel>{
            "id": 138,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(139, <MapInfoModel>{
            "id": 139,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(140, <MapInfoModel>{
            "id": 140,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(141, <MapInfoModel>{
            "id": 141,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(142, <MapInfoModel>{
            "id": 142,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(143, <MapInfoModel>{
            "id": 143,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(144, <MapInfoModel>{
            "id": 144,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(145, <MapInfoModel>{
            "id": 145,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(146, <MapInfoModel>{
            "id": 146,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(147, <MapInfoModel>{
            "id": 147,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(148, <MapInfoModel>{
            "id": 148,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(149, <MapInfoModel>{
            "id": 149,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(150, <MapInfoModel>{
            "id": 150,
            "portalRequirements": [
                1,
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": 760,
            "worldMapLabelY": 309,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(151, <MapInfoModel>{
            "id": 151,
            "portalRequirements": [
                5000
            ],
            "maxOnScreen": 13,
            "worldMapLabelX": 717,
            "worldMapLabelY": 243,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(152, <MapInfoModel>{
            "id": 152,
            "portalRequirements": [
                12000
            ],
            "maxOnScreen": 20,
            "worldMapLabelX": 651,
            "worldMapLabelY": 292,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(153, <MapInfoModel>{
            "id": 153,
            "portalRequirements": [
                18000
            ],
            "maxOnScreen": 17,
            "worldMapLabelX": 587,
            "worldMapLabelY": 344,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(154, <MapInfoModel>{
            "id": 154,
            "portalRequirements": [
                25000
            ],
            "maxOnScreen": 16,
            "worldMapLabelX": 514,
            "worldMapLabelY": 272,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(155, <MapInfoModel>{
            "id": 155,
            "portalRequirements": [
                40000
            ],
            "maxOnScreen": 26,
            "worldMapLabelX": 394,
            "worldMapLabelY": 298,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(156, <MapInfoModel>{
            "id": 156,
            "portalRequirements": [
                60000
            ],
            "maxOnScreen": 22,
            "worldMapLabelX": 287,
            "worldMapLabelY": 321,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(157, <MapInfoModel>{
            "id": 157,
            "portalRequirements": [
                90000
            ],
            "maxOnScreen": 20,
            "worldMapLabelX": 281,
            "worldMapLabelY": 234,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(158, <MapInfoModel>{
            "id": 158,
            "portalRequirements": [
                120000
            ],
            "maxOnScreen": 18,
            "worldMapLabelX": 216,
            "worldMapLabelY": 158,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(159, <MapInfoModel>{
            "id": 159,
            "portalRequirements": [
                150000
            ],
            "maxOnScreen": 16,
            "worldMapLabelX": 314,
            "worldMapLabelY": 151,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(160, <MapInfoModel>{
            "id": 160,
            "portalRequirements": [
                190000
            ],
            "maxOnScreen": 22,
            "worldMapLabelX": 446,
            "worldMapLabelY": 149,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(161, <MapInfoModel>{
            "id": 161,
            "portalRequirements": [
                250000
            ],
            "maxOnScreen": 19,
            "worldMapLabelX": 545,
            "worldMapLabelY": 142,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(162, <MapInfoModel>{
            "id": 162,
            "portalRequirements": [
                300000
            ],
            "maxOnScreen": 26,
            "worldMapLabelX": 582,
            "worldMapLabelY": 70,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(163, <MapInfoModel>{
            "id": 163,
            "portalRequirements": [
                350000
            ],
            "maxOnScreen": 14,
            "worldMapLabelX": 686,
            "worldMapLabelY": 107,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(164, <MapInfoModel>{
            "id": 164,
            "portalRequirements": [
                250
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(165, <MapInfoModel>{
            "id": 165,
            "portalRequirements": [
                700
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": 648,
            "worldMapLabelY": 173,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(166, <MapInfoModel>{
            "id": 166,
            "portalRequirements": [
                100
            ],
            "maxOnScreen": 40,
            "worldMapLabelX": 818,
            "worldMapLabelY": 50,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(167, <MapInfoModel>{
            "id": 167,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(168, <MapInfoModel>{
            "id": 168,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(169, <MapInfoModel>{
            "id": 169,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(170, <MapInfoModel>{
            "id": 170,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(171, <MapInfoModel>{
            "id": 171,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(172, <MapInfoModel>{
            "id": 172,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(173, <MapInfoModel>{
            "id": 173,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(174, <MapInfoModel>{
            "id": 174,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(175, <MapInfoModel>{
            "id": 175,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(176, <MapInfoModel>{
            "id": 176,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(177, <MapInfoModel>{
            "id": 177,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(178, <MapInfoModel>{
            "id": 178,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(179, <MapInfoModel>{
            "id": 179,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(180, <MapInfoModel>{
            "id": 180,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(181, <MapInfoModel>{
            "id": 181,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(182, <MapInfoModel>{
            "id": 182,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(183, <MapInfoModel>{
            "id": 183,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(184, <MapInfoModel>{
            "id": 184,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(185, <MapInfoModel>{
            "id": 185,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(186, <MapInfoModel>{
            "id": 186,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(187, <MapInfoModel>{
            "id": 187,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(188, <MapInfoModel>{
            "id": 188,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(189, <MapInfoModel>{
            "id": 189,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(190, <MapInfoModel>{
            "id": 190,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(191, <MapInfoModel>{
            "id": 191,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(192, <MapInfoModel>{
            "id": 192,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(193, <MapInfoModel>{
            "id": 193,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(194, <MapInfoModel>{
            "id": 194,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(195, <MapInfoModel>{
            "id": 195,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(196, <MapInfoModel>{
            "id": 196,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(197, <MapInfoModel>{
            "id": 197,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(198, <MapInfoModel>{
            "id": 198,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(199, <MapInfoModel>{
            "id": 199,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(200, <MapInfoModel>{
            "id": 200,
            "portalRequirements": [
                1,
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": 737,
            "worldMapLabelY": 109,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(201, <MapInfoModel>{
            "id": 201,
            "portalRequirements": [
                15000
            ],
            "maxOnScreen": 16,
            "worldMapLabelX": 691,
            "worldMapLabelY": 177,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(202, <MapInfoModel>{
            "id": 202,
            "portalRequirements": [
                25000
            ],
            "maxOnScreen": 25,
            "worldMapLabelX": 631,
            "worldMapLabelY": 210,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(203, <MapInfoModel>{
            "id": 203,
            "portalRequirements": [
                40000
            ],
            "maxOnScreen": 25,
            "worldMapLabelX": 647,
            "worldMapLabelY": 263,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(204, <MapInfoModel>{
            "id": 204,
            "portalRequirements": [
                50000
            ],
            "maxOnScreen": 25,
            "worldMapLabelX": 610,
            "worldMapLabelY": 297,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(205, <MapInfoModel>{
            "id": 205,
            "portalRequirements": [
                75000
            ],
            "maxOnScreen": 30,
            "worldMapLabelX": 541,
            "worldMapLabelY": 292,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(206, <MapInfoModel>{
            "id": 206,
            "portalRequirements": [
                100000
            ],
            "maxOnScreen": 21,
            "worldMapLabelX": 473,
            "worldMapLabelY": 268,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(207, <MapInfoModel>{
            "id": 207,
            "portalRequirements": [
                200000
            ],
            "maxOnScreen": 26,
            "worldMapLabelX": 418,
            "worldMapLabelY": 280,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(208, <MapInfoModel>{
            "id": 208,
            "portalRequirements": [
                300000
            ],
            "maxOnScreen": 27,
            "worldMapLabelX": 400,
            "worldMapLabelY": 243,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(209, <MapInfoModel>{
            "id": 209,
            "portalRequirements": [
                450000
            ],
            "maxOnScreen": 19,
            "worldMapLabelX": 341,
            "worldMapLabelY": 264,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(210, <MapInfoModel>{
            "id": 210,
            "portalRequirements": [
                600000
            ],
            "maxOnScreen": 23,
            "worldMapLabelX": 290,
            "worldMapLabelY": 249,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(211, <MapInfoModel>{
            "id": 211,
            "portalRequirements": [
                1000000
            ],
            "maxOnScreen": 22,
            "worldMapLabelX": 221,
            "worldMapLabelY": 265,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(212, <MapInfoModel>{
            "id": 212,
            "portalRequirements": [
                3000000
            ],
            "maxOnScreen": 27,
            "worldMapLabelX": 321,
            "worldMapLabelY": 357,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(213, <MapInfoModel>{
            "id": 213,
            "portalRequirements": [
                60000
            ],
            "maxOnScreen": 35,
            "worldMapLabelX": 429,
            "worldMapLabelY": 377,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(214, <MapInfoModel>{
            "id": 214,
            "portalRequirements": [
                100
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": 159,
            "worldMapLabelY": 272,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(215, <MapInfoModel>{
            "id": 215,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": 617,
            "worldMapLabelY": 197,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(216, <MapInfoModel>{
            "id": 216,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 30,
            "worldMapLabelX": 819,
            "worldMapLabelY": 288,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(217, <MapInfoModel>{
            "id": 217,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(218, <MapInfoModel>{
            "id": 218,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(219, <MapInfoModel>{
            "id": 219,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(220, <MapInfoModel>{
            "id": 220,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(221, <MapInfoModel>{
            "id": 221,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(222, <MapInfoModel>{
            "id": 222,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(223, <MapInfoModel>{
            "id": 223,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(224, <MapInfoModel>{
            "id": 224,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(225, <MapInfoModel>{
            "id": 225,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(226, <MapInfoModel>{
            "id": 226,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(227, <MapInfoModel>{
            "id": 227,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(228, <MapInfoModel>{
            "id": 228,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(229, <MapInfoModel>{
            "id": 229,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(230, <MapInfoModel>{
            "id": 230,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(231, <MapInfoModel>{
            "id": 231,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(232, <MapInfoModel>{
            "id": 232,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(233, <MapInfoModel>{
            "id": 233,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(234, <MapInfoModel>{
            "id": 234,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(235, <MapInfoModel>{
            "id": 235,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(236, <MapInfoModel>{
            "id": 236,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(237, <MapInfoModel>{
            "id": 237,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(238, <MapInfoModel>{
            "id": 238,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(239, <MapInfoModel>{
            "id": 239,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(240, <MapInfoModel>{
            "id": 240,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(241, <MapInfoModel>{
            "id": 241,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(242, <MapInfoModel>{
            "id": 242,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(243, <MapInfoModel>{
            "id": 243,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(244, <MapInfoModel>{
            "id": 244,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(245, <MapInfoModel>{
            "id": 245,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(246, <MapInfoModel>{
            "id": 246,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(247, <MapInfoModel>{
            "id": 247,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(248, <MapInfoModel>{
            "id": 248,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(249, <MapInfoModel>{
            "id": 249,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(250, <MapInfoModel>{
            "id": 250,
            "portalRequirements": [
                1,
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": 672,
            "worldMapLabelY": 364,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(251, <MapInfoModel>{
            "id": 251,
            "portalRequirements": [
                30000
            ],
            "maxOnScreen": 16,
            "worldMapLabelX": 634,
            "worldMapLabelY": 354,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(252, <MapInfoModel>{
            "id": 252,
            "portalRequirements": [
                50000
            ],
            "maxOnScreen": 18,
            "worldMapLabelX": 571,
            "worldMapLabelY": 357,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(253, <MapInfoModel>{
            "id": 253,
            "portalRequirements": [
                100000
            ],
            "maxOnScreen": 19,
            "worldMapLabelX": 540,
            "worldMapLabelY": 382,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(254, <MapInfoModel>{
            "id": 254,
            "portalRequirements": [
                250000
            ],
            "maxOnScreen": 21,
            "worldMapLabelX": 476,
            "worldMapLabelY": 385,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(255, <MapInfoModel>{
            "id": 255,
            "portalRequirements": [
                400000
            ],
            "maxOnScreen": 22,
            "worldMapLabelX": 401,
            "worldMapLabelY": 383,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(256, <MapInfoModel>{
            "id": 256,
            "portalRequirements": [
                1100000
            ],
            "maxOnScreen": 20,
            "worldMapLabelX": 245,
            "worldMapLabelY": 360,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(257, <MapInfoModel>{
            "id": 257,
            "portalRequirements": [
                3200000
            ],
            "maxOnScreen": 21,
            "worldMapLabelX": 329,
            "worldMapLabelY": 293,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(258, <MapInfoModel>{
            "id": 258,
            "portalRequirements": [
                8000000
            ],
            "maxOnScreen": 25,
            "worldMapLabelX": 549,
            "worldMapLabelY": 217,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(259, <MapInfoModel>{
            "id": 259,
            "portalRequirements": [
                12000000
            ],
            "maxOnScreen": 26,
            "worldMapLabelX": 656,
            "worldMapLabelY": 130,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(260, <MapInfoModel>{
            "id": 260,
            "portalRequirements": [
                25000000
            ],
            "maxOnScreen": 22,
            "worldMapLabelX": 457,
            "worldMapLabelY": 153,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(261, <MapInfoModel>{
            "id": 261,
            "portalRequirements": [
                70000000
            ],
            "maxOnScreen": 24,
            "worldMapLabelX": 323,
            "worldMapLabelY": 179,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(262, <MapInfoModel>{
            "id": 262,
            "portalRequirements": [
                100000000
            ],
            "maxOnScreen": 27,
            "worldMapLabelX": 218,
            "worldMapLabelY": 189,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(263, <MapInfoModel>{
            "id": 263,
            "portalRequirements": [
                150000000
            ],
            "maxOnScreen": 31,
            "worldMapLabelX": 165,
            "worldMapLabelY": 124,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(264, <MapInfoModel>{
            "id": 264,
            "portalRequirements": [
                100
            ],
            "maxOnScreen": 36,
            "worldMapLabelX": 200,
            "worldMapLabelY": 103,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(265, <MapInfoModel>{
            "id": 265,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(266, <MapInfoModel>{
            "id": 266,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": 238,
            "worldMapLabelY": 101,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(267, <MapInfoModel>{
            "id": 267,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(268, <MapInfoModel>{
            "id": 268,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(269, <MapInfoModel>{
            "id": 269,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(270, <MapInfoModel>{
            "id": 270,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(271, <MapInfoModel>{
            "id": 271,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(272, <MapInfoModel>{
            "id": 272,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(273, <MapInfoModel>{
            "id": 273,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(274, <MapInfoModel>{
            "id": 274,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(275, <MapInfoModel>{
            "id": 275,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(276, <MapInfoModel>{
            "id": 276,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(277, <MapInfoModel>{
            "id": 277,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(278, <MapInfoModel>{
            "id": 278,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(279, <MapInfoModel>{
            "id": 279,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(280, <MapInfoModel>{
            "id": 280,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(281, <MapInfoModel>{
            "id": 281,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(282, <MapInfoModel>{
            "id": 282,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(283, <MapInfoModel>{
            "id": 283,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(284, <MapInfoModel>{
            "id": 284,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(285, <MapInfoModel>{
            "id": 285,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(286, <MapInfoModel>{
            "id": 286,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(287, <MapInfoModel>{
            "id": 287,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(288, <MapInfoModel>{
            "id": 288,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(289, <MapInfoModel>{
            "id": 289,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(290, <MapInfoModel>{
            "id": 290,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(291, <MapInfoModel>{
            "id": 291,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(292, <MapInfoModel>{
            "id": 292,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(293, <MapInfoModel>{
            "id": 293,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(294, <MapInfoModel>{
            "id": 294,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(295, <MapInfoModel>{
            "id": 295,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(296, <MapInfoModel>{
            "id": 296,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(297, <MapInfoModel>{
            "id": 297,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(298, <MapInfoModel>{
            "id": 298,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(299, <MapInfoModel>{
            "id": 299,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(300, <MapInfoModel>{
            "id": 300,
            "portalRequirements": [
                1,
                0
            ],
            "maxOnScreen": 0,
            "worldMapLabelX": 256,
            "worldMapLabelY": 72,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(301, <MapInfoModel>{
            "id": 301,
            "portalRequirements": [
                100000
            ],
            "maxOnScreen": 16,
            "worldMapLabelX": 293,
            "worldMapLabelY": 86,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(302, <MapInfoModel>{
            "id": 302,
            "portalRequirements": [
                250000
            ],
            "maxOnScreen": 19,
            "worldMapLabelX": 215,
            "worldMapLabelY": 96,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(303, <MapInfoModel>{
            "id": 303,
            "portalRequirements": [
                10000000,
                1500000
            ],
            "maxOnScreen": 19,
            "worldMapLabelX": 270,
            "worldMapLabelY": 142,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(304, <MapInfoModel>{
            "id": 304,
            "portalRequirements": [
                5000000
            ],
            "maxOnScreen": 15,
            "worldMapLabelX": 202,
            "worldMapLabelY": 141,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(305, <MapInfoModel>{
            "id": 305,
            "portalRequirements": [
                20000000,
                1000000
            ],
            "maxOnScreen": 29,
            "worldMapLabelX": 226,
            "worldMapLabelY": 203,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(306, <MapInfoModel>{
            "id": 306,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 25,
            "worldMapLabelX": 153,
            "worldMapLabelY": 162,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(307, <MapInfoModel>{
            "id": 307,
            "portalRequirements": [
                250000000,
                20000000
            ],
            "maxOnScreen": 20,
            "worldMapLabelX": 397,
            "worldMapLabelY": 148,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(308, <MapInfoModel>{
            "id": 308,
            "portalRequirements": [
                60000000
            ],
            "maxOnScreen": 19,
            "worldMapLabelX": 364,
            "worldMapLabelY": 118,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(309, <MapInfoModel>{
            "id": 309,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 16,
            "worldMapLabelX": 357,
            "worldMapLabelY": 77,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(310, <MapInfoModel>{
            "id": 310,
            "portalRequirements": [
                500000000,
                75000000
            ],
            "maxOnScreen": 25,
            "worldMapLabelX": 470,
            "worldMapLabelY": 105,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(311, <MapInfoModel>{
            "id": 311,
            "portalRequirements": [
                1000000000
            ],
            "maxOnScreen": 20,
            "worldMapLabelX": 435,
            "worldMapLabelY": 75,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(312, <MapInfoModel>{
            "id": 312,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 40,
            "worldMapLabelX": 401,
            "worldMapLabelY": 51,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(313, <MapInfoModel>{
            "id": 313,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 19,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(314, <MapInfoModel>{
            "id": 314,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 21,
            "worldMapLabelX": undefined,
            "worldMapLabelY": undefined,
            "worldMapUnlockOnly": true
        }),
        new MapInfoBase(315, <MapInfoModel>{
            "id": 315,
            "portalRequirements": [
                2000000
            ],
            "maxOnScreen": 17,
            "worldMapLabelX": 352,
            "worldMapLabelY": 261,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(316, <MapInfoModel>{
            "id": 316,
            "portalRequirements": [
                6000000
            ],
            "maxOnScreen": 18,
            "worldMapLabelX": 456,
            "worldMapLabelY": 241,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(317, <MapInfoModel>{
            "id": 317,
            "portalRequirements": [
                1000000000,
                40000000
            ],
            "maxOnScreen": 23,
            "worldMapLabelX": 560,
            "worldMapLabelY": 214,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(318, <MapInfoModel>{
            "id": 318,
            "portalRequirements": [
                60000000
            ],
            "maxOnScreen": 16,
            "worldMapLabelX": 619,
            "worldMapLabelY": 179,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(319, <MapInfoModel>{
            "id": 319,
            "portalRequirements": [
                125000000
            ],
            "maxOnScreen": 21,
            "worldMapLabelX": 677,
            "worldMapLabelY": 156,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(320, <MapInfoModel>{
            "id": 320,
            "portalRequirements": [
                250000000
            ],
            "maxOnScreen": 18,
            "worldMapLabelX": 720,
            "worldMapLabelY": 128,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(321, <MapInfoModel>{
            "id": 321,
            "portalRequirements": [
                350000000
            ],
            "maxOnScreen": 19,
            "worldMapLabelX": 792,
            "worldMapLabelY": 132,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(322, <MapInfoModel>{
            "id": 322,
            "portalRequirements": [
                500000000
            ],
            "maxOnScreen": 20,
            "worldMapLabelX": 776,
            "worldMapLabelY": 166,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(323, <MapInfoModel>{
            "id": 323,
            "portalRequirements": [
                750000000
            ],
            "maxOnScreen": 16,
            "worldMapLabelX": 744,
            "worldMapLabelY": 192,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(324, <MapInfoModel>{
            "id": 324,
            "portalRequirements": [
                1000000000
            ],
            "maxOnScreen": 22,
            "worldMapLabelX": 729,
            "worldMapLabelY": 213,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(325, <MapInfoModel>{
            "id": 325,
            "portalRequirements": [
                2000000000
            ],
            "maxOnScreen": 33,
            "worldMapLabelX": 523,
            "worldMapLabelY": 201,
            "worldMapUnlockOnly": false
        }),
        new MapInfoBase(326, <MapInfoModel>{
            "id": 326,
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 37,
            "worldMapLabelX": 591,
            "worldMapLabelY": 238,
            "worldMapUnlockOnly": false
        })    
]
}
