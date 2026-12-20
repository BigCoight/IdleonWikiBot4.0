import { RoyalResourceModel } from '../model/royalResourceModel';

export class RoyalResourceBase { constructor(public index: number, public data: RoyalResourceModel) { } }



export const initRoyalResourceRepo = () => {
    return [    
        new RoyalResourceBase(0, <RoyalResourceModel>{
            "index": 0,
            "mapX": 93,
            "mapY": 361,
            "baseCapacity": 1000000,
            "resourceType": 5
        }),
        new RoyalResourceBase(1, <RoyalResourceModel>{
            "index": 1,
            "mapX": 197,
            "mapY": 151,
            "baseCapacity": 15000,
            "resourceType": 3
        }),
        new RoyalResourceBase(2, <RoyalResourceModel>{
            "index": 2,
            "mapX": 327,
            "mapY": 115,
            "baseCapacity": 1500,
            "resourceType": 3
        }),
        new RoyalResourceBase(3, <RoyalResourceModel>{
            "index": 3,
            "mapX": 352,
            "mapY": 301,
            "baseCapacity": 50000,
            "resourceType": 3
        }),
        new RoyalResourceBase(4, <RoyalResourceModel>{
            "index": 4,
            "mapX": 467,
            "mapY": 403,
            "baseCapacity": 50000,
            "resourceType": 5
        }),
        new RoyalResourceBase(5, <RoyalResourceModel>{
            "index": 5,
            "mapX": 415,
            "mapY": 193,
            "baseCapacity": 30000,
            "resourceType": 0
        }),
        new RoyalResourceBase(6, <RoyalResourceModel>{
            "index": 6,
            "mapX": 466,
            "mapY": 333,
            "baseCapacity": 70000,
            "resourceType": 4
        }),
        new RoyalResourceBase(7, <RoyalResourceModel>{
            "index": 7,
            "mapX": 563,
            "mapY": 226,
            "baseCapacity": 2000,
            "resourceType": 0
        }),
        new RoyalResourceBase(8, <RoyalResourceModel>{
            "index": 8,
            "mapX": 478,
            "mapY": 247,
            "baseCapacity": 10000,
            "resourceType": 0
        }),
        new RoyalResourceBase(9, <RoyalResourceModel>{
            "index": 9,
            "mapX": 603,
            "mapY": 346,
            "baseCapacity": 20000,
            "resourceType": 4
        }),
        new RoyalResourceBase(10, <RoyalResourceModel>{
            "index": 10,
            "mapX": 705,
            "mapY": 305,
            "baseCapacity": 5000,
            "resourceType": 4
        }),
        new RoyalResourceBase(11, <RoyalResourceModel>{
            "index": 11,
            "mapX": 812,
            "mapY": 266,
            "baseCapacity": 4000,
            "resourceType": 2
        }),
        new RoyalResourceBase(12, <RoyalResourceModel>{
            "index": 12,
            "mapX": 816,
            "mapY": 173,
            "baseCapacity": 40000,
            "resourceType": 2
        }),
        new RoyalResourceBase(13, <RoyalResourceModel>{
            "index": 13,
            "mapX": 714,
            "mapY": 118,
            "baseCapacity": 12000,
            "resourceType": 2
        }),
        new RoyalResourceBase(14, <RoyalResourceModel>{
            "index": 14,
            "mapX": 811,
            "mapY": 43,
            "baseCapacity": 200000,
            "resourceType": 5
        }),
        new RoyalResourceBase(15, <RoyalResourceModel>{
            "index": 15,
            "mapX": 606,
            "mapY": 106,
            "baseCapacity": 5000,
            "resourceType": 1
        }),
        new RoyalResourceBase(16, <RoyalResourceModel>{
            "index": 16,
            "mapX": 0,
            "mapY": 0,
            "baseCapacity": 0,
            "resourceType": -1
        }),
        new RoyalResourceBase(17, <RoyalResourceModel>{
            "index": 17,
            "mapX": 0,
            "mapY": 0,
            "baseCapacity": 0,
            "resourceType": -1
        }),
        new RoyalResourceBase(18, <RoyalResourceModel>{
            "index": 18,
            "mapX": 0,
            "mapY": 0,
            "baseCapacity": 0,
            "resourceType": -1
        }),
        new RoyalResourceBase(19, <RoyalResourceModel>{
            "index": 19,
            "mapX": 0,
            "mapY": 0,
            "baseCapacity": 0,
            "resourceType": -1
        }),
        new RoyalResourceBase(20, <RoyalResourceModel>{
            "index": 20,
            "mapX": 123,
            "mapY": 126,
            "baseCapacity": 3000,
            "resourceType": 13
        }),
        new RoyalResourceBase(21, <RoyalResourceModel>{
            "index": 21,
            "mapX": 93,
            "mapY": 362,
            "baseCapacity": 3000000,
            "resourceType": 15
        }),
        new RoyalResourceBase(22, <RoyalResourceModel>{
            "index": 22,
            "mapX": 173,
            "mapY": 255,
            "baseCapacity": 50000,
            "resourceType": 13
        }),
        new RoyalResourceBase(23, <RoyalResourceModel>{
            "index": 23,
            "mapX": 271,
            "mapY": 185,
            "baseCapacity": 6000,
            "resourceType": 10
        }),
        new RoyalResourceBase(24, <RoyalResourceModel>{
            "index": 24,
            "mapX": 254,
            "mapY": 314,
            "baseCapacity": 750000,
            "resourceType": 13
        }),
        new RoyalResourceBase(25, <RoyalResourceModel>{
            "index": 25,
            "mapX": 365,
            "mapY": 132,
            "baseCapacity": 250,
            "resourceType": 10
        }),
        new RoyalResourceBase(26, <RoyalResourceModel>{
            "index": 26,
            "mapX": 353,
            "mapY": 228,
            "baseCapacity": 1000,
            "resourceType": 10
        }),
        new RoyalResourceBase(27, <RoyalResourceModel>{
            "index": 27,
            "mapX": 396,
            "mapY": 322,
            "baseCapacity": 2000,
            "resourceType": 11
        }),
        new RoyalResourceBase(28, <RoyalResourceModel>{
            "index": 28,
            "mapX": 450,
            "mapY": 72,
            "baseCapacity": 80000,
            "resourceType": 12
        }),
        new RoyalResourceBase(29, <RoyalResourceModel>{
            "index": 29,
            "mapX": 565,
            "mapY": 323,
            "baseCapacity": 5000,
            "resourceType": 11
        }),
        new RoyalResourceBase(30, <RoyalResourceModel>{
            "index": 30,
            "mapX": 567,
            "mapY": 169,
            "baseCapacity": 25000,
            "resourceType": 12
        }),
        new RoyalResourceBase(31, <RoyalResourceModel>{
            "index": 31,
            "mapX": 637,
            "mapY": 226,
            "baseCapacity": 10000,
            "resourceType": 12
        }),
        new RoyalResourceBase(32, <RoyalResourceModel>{
            "index": 32,
            "mapX": 598,
            "mapY": 54,
            "baseCapacity": 150000,
            "resourceType": 14
        }),
        new RoyalResourceBase(33, <RoyalResourceModel>{
            "index": 33,
            "mapX": 793,
            "mapY": 41,
            "baseCapacity": 1500000,
            "resourceType": 15
        }),
        new RoyalResourceBase(34, <RoyalResourceModel>{
            "index": 34,
            "mapX": 765,
            "mapY": 132,
            "baseCapacity": 300000,
            "resourceType": 14
        }),
        new RoyalResourceBase(35, <RoyalResourceModel>{
            "index": 35,
            "mapX": 804,
            "mapY": 251,
            "baseCapacity": 500000,
            "resourceType": 14
        }),
        new RoyalResourceBase(36, <RoyalResourceModel>{
            "index": 36,
            "mapX": 810,
            "mapY": 336,
            "baseCapacity": 1000000,
            "resourceType": 11
        }),
        new RoyalResourceBase(37, <RoyalResourceModel>{
            "index": 37,
            "mapX": 0,
            "mapY": 0,
            "baseCapacity": 0,
            "resourceType": -1
        }),
        new RoyalResourceBase(38, <RoyalResourceModel>{
            "index": 38,
            "mapX": 0,
            "mapY": 0,
            "baseCapacity": 0,
            "resourceType": -1
        }),
        new RoyalResourceBase(39, <RoyalResourceModel>{
            "index": 39,
            "mapX": 0,
            "mapY": 0,
            "baseCapacity": 0,
            "resourceType": -1
        }),
        new RoyalResourceBase(40, <RoyalResourceModel>{
            "index": 40,
            "mapX": 87,
            "mapY": 137,
            "baseCapacity": 1000000,
            "resourceType": 25
        }),
        new RoyalResourceBase(41, <RoyalResourceModel>{
            "index": 41,
            "mapX": 158,
            "mapY": 44,
            "baseCapacity": 500000,
            "resourceType": 24
        }),
        new RoyalResourceBase(42, <RoyalResourceModel>{
            "index": 42,
            "mapX": 199,
            "mapY": 197,
            "baseCapacity": 750,
            "resourceType": 20
        }),
        new RoyalResourceBase(43, <RoyalResourceModel>{
            "index": 43,
            "mapX": 179,
            "mapY": 314,
            "baseCapacity": 1250,
            "resourceType": 20
        }),
        new RoyalResourceBase(44, <RoyalResourceModel>{
            "index": 44,
            "mapX": 365,
            "mapY": 347,
            "baseCapacity": 2000,
            "resourceType": 20
        }),
        new RoyalResourceBase(45, <RoyalResourceModel>{
            "index": 45,
            "mapX": 357,
            "mapY": 265,
            "baseCapacity": 300,
            "resourceType": 20
        }),
        new RoyalResourceBase(46, <RoyalResourceModel>{
            "index": 46,
            "mapX": 382,
            "mapY": 55,
            "baseCapacity": 200000,
            "resourceType": 24
        }),
        new RoyalResourceBase(47, <RoyalResourceModel>{
            "index": 47,
            "mapX": 436,
            "mapY": 148,
            "baseCapacity": 5000,
            "resourceType": 21
        }),
        new RoyalResourceBase(48, <RoyalResourceModel>{
            "index": 48,
            "mapX": 493,
            "mapY": 286,
            "baseCapacity": 10000,
            "resourceType": 21
        }),
        new RoyalResourceBase(49, <RoyalResourceModel>{
            "index": 49,
            "mapX": 476,
            "mapY": 394,
            "baseCapacity": 800000,
            "resourceType": 21
        }),
        new RoyalResourceBase(50, <RoyalResourceModel>{
            "index": 50,
            "mapX": 509,
            "mapY": 44,
            "baseCapacity": 3000000,
            "resourceType": 25
        }),
        new RoyalResourceBase(51, <RoyalResourceModel>{
            "index": 51,
            "mapX": 560,
            "mapY": 186,
            "baseCapacity": 30000,
            "resourceType": 21
        }),
        new RoyalResourceBase(52, <RoyalResourceModel>{
            "index": 52,
            "mapX": 632,
            "mapY": 55,
            "baseCapacity": 320000,
            "resourceType": 23
        }),
        new RoyalResourceBase(53, <RoyalResourceModel>{
            "index": 53,
            "mapX": 811,
            "mapY": 47,
            "baseCapacity": 5000000,
            "resourceType": 26
        }),
        new RoyalResourceBase(54, <RoyalResourceModel>{
            "index": 54,
            "mapX": 736,
            "mapY": 151,
            "baseCapacity": 100000,
            "resourceType": 23
        }),
        new RoyalResourceBase(55, <RoyalResourceModel>{
            "index": 55,
            "mapX": 741,
            "mapY": 249,
            "baseCapacity": 75000,
            "resourceType": 22
        }),
        new RoyalResourceBase(56, <RoyalResourceModel>{
            "index": 56,
            "mapX": 698,
            "mapY": 334,
            "baseCapacity": 50000,
            "resourceType": 22
        }),
        new RoyalResourceBase(57, <RoyalResourceModel>{
            "index": 57,
            "mapX": 807,
            "mapY": 333,
            "baseCapacity": 500000,
            "resourceType": 22
        }),
        new RoyalResourceBase(58, <RoyalResourceModel>{
            "index": 58,
            "mapX": 0,
            "mapY": 0,
            "baseCapacity": 0,
            "resourceType": -1
        }),
        new RoyalResourceBase(59, <RoyalResourceModel>{
            "index": 59,
            "mapX": 0,
            "mapY": 0,
            "baseCapacity": 0,
            "resourceType": -1
        }),
        new RoyalResourceBase(60, <RoyalResourceModel>{
            "index": 60,
            "mapX": 98,
            "mapY": 49,
            "baseCapacity": 4000000,
            "resourceType": 35
        }),
        new RoyalResourceBase(61, <RoyalResourceModel>{
            "index": 61,
            "mapX": 91,
            "mapY": 358,
            "baseCapacity": 2500000,
            "resourceType": 34
        }),
        new RoyalResourceBase(62, <RoyalResourceModel>{
            "index": 62,
            "mapX": 141,
            "mapY": 195,
            "baseCapacity": 150000,
            "resourceType": 31
        }),
        new RoyalResourceBase(63, <RoyalResourceModel>{
            "index": 63,
            "mapX": 237,
            "mapY": 95,
            "baseCapacity": 300000,
            "resourceType": 31
        }),
        new RoyalResourceBase(64, <RoyalResourceModel>{
            "index": 64,
            "mapX": 202,
            "mapY": 264,
            "baseCapacity": 50000,
            "resourceType": 31
        }),
        new RoyalResourceBase(65, <RoyalResourceModel>{
            "index": 65,
            "mapX": 371,
            "mapY": 40,
            "baseCapacity": 6000000,
            "resourceType": 36
        }),
        new RoyalResourceBase(66, <RoyalResourceModel>{
            "index": 66,
            "mapX": 395,
            "mapY": 212,
            "baseCapacity": 10000,
            "resourceType": 32
        }),
        new RoyalResourceBase(67, <RoyalResourceModel>{
            "index": 67,
            "mapX": 369,
            "mapY": 398,
            "baseCapacity": 1000000,
            "resourceType": 34
        }),
        new RoyalResourceBase(68, <RoyalResourceModel>{
            "index": 68,
            "mapX": 460,
            "mapY": 321,
            "baseCapacity": 100000,
            "resourceType": 30
        }),
        new RoyalResourceBase(69, <RoyalResourceModel>{
            "index": 69,
            "mapX": 511,
            "mapY": 398,
            "baseCapacity": 25000,
            "resourceType": 30
        }),
        new RoyalResourceBase(70, <RoyalResourceModel>{
            "index": 70,
            "mapX": 573,
            "mapY": 256,
            "baseCapacity": 5000,
            "resourceType": 30
        }),
        new RoyalResourceBase(71, <RoyalResourceModel>{
            "index": 71,
            "mapX": 704,
            "mapY": 179,
            "baseCapacity": 1000,
            "resourceType": 30
        }),
        new RoyalResourceBase(72, <RoyalResourceModel>{
            "index": 72,
            "mapX": 682,
            "mapY": 343,
            "baseCapacity": 3000,
            "resourceType": 30
        }),
        new RoyalResourceBase(73, <RoyalResourceModel>{
            "index": 73,
            "mapX": 476,
            "mapY": 81,
            "baseCapacity": 500000,
            "resourceType": 33
        }),
        new RoyalResourceBase(74, <RoyalResourceModel>{
            "index": 74,
            "mapX": 644,
            "mapY": 52,
            "baseCapacity": 1000000,
            "resourceType": 33
        }),
        new RoyalResourceBase(75, <RoyalResourceModel>{
            "index": 75,
            "mapX": 588,
            "mapY": 176,
            "baseCapacity": 1500000,
            "resourceType": 33
        }),
        new RoyalResourceBase(76, <RoyalResourceModel>{
            "index": 76,
            "mapX": 813,
            "mapY": 99,
            "baseCapacity": 10000000,
            "resourceType": 37
        }),
        new RoyalResourceBase(77, <RoyalResourceModel>{
            "index": 77,
            "mapX": 0,
            "mapY": 0,
            "baseCapacity": 0,
            "resourceType": -1
        }),
        new RoyalResourceBase(78, <RoyalResourceModel>{
            "index": 78,
            "mapX": 0,
            "mapY": 0,
            "baseCapacity": 0,
            "resourceType": -1
        }),
        new RoyalResourceBase(79, <RoyalResourceModel>{
            "index": 79,
            "mapX": 0,
            "mapY": 0,
            "baseCapacity": 0,
            "resourceType": -1
        })    
]
}
