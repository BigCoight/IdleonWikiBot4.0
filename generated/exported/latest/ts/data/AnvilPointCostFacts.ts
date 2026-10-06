import { AnvilPointCostModel } from '../model/anvilPointCostModel';

export class AnvilPointCostBase { constructor(public index: number, public data: AnvilPointCostModel) { } }



export const initAnvilPointCostFacts = () => {
    return [    
        new AnvilPointCostBase(0, <AnvilPointCostModel>{
            "index": 0,
            "boughtFrom": 0,
            "boughtBelow": 5,
            "item": "Grasslands1",
            "lastPoint": 5,
            "total": 38
        }),
        new AnvilPointCostBase(1, <AnvilPointCostModel>{
            "index": 1,
            "boughtFrom": 5,
            "boughtBelow": 15,
            "item": "Grasslands2",
            "lastPoint": 15,
            "total": 446
        }),
        new AnvilPointCostBase(2, <AnvilPointCostModel>{
            "index": 2,
            "boughtFrom": 15,
            "boughtBelow": 25,
            "item": "Grasslands3",
            "lastPoint": 25,
            "total": 1129
        }),
        new AnvilPointCostBase(3, <AnvilPointCostModel>{
            "index": 3,
            "boughtFrom": 25,
            "boughtBelow": 40,
            "item": "Jungle1",
            "lastPoint": 40,
            "total": 3342
        }),
        new AnvilPointCostBase(4, <AnvilPointCostModel>{
            "index": 4,
            "boughtFrom": 40,
            "boughtBelow": 55,
            "item": "Jungle3",
            "lastPoint": 55,
            "total": 5710
        }),
        new AnvilPointCostBase(5, <AnvilPointCostModel>{
            "index": 5,
            "boughtFrom": 55,
            "boughtBelow": 70,
            "item": "Forest1",
            "lastPoint": 70,
            "total": 8443
        }),
        new AnvilPointCostBase(6, <AnvilPointCostModel>{
            "index": 6,
            "boughtFrom": 70,
            "boughtBelow": 85,
            "item": "Forest3",
            "lastPoint": 85,
            "total": 11503
        }),
        new AnvilPointCostBase(7, <AnvilPointCostModel>{
            "index": 7,
            "boughtFrom": 85,
            "boughtBelow": 100,
            "item": "DesertA1",
            "lastPoint": 100,
            "total": 14844
        }),
        new AnvilPointCostBase(8, <AnvilPointCostModel>{
            "index": 8,
            "boughtFrom": 100,
            "boughtBelow": 115,
            "item": "DesertA3",
            "lastPoint": 115,
            "total": 18449
        }),
        new AnvilPointCostBase(9, <AnvilPointCostModel>{
            "index": 9,
            "boughtFrom": 115,
            "boughtBelow": 130,
            "item": "DesertB1",
            "lastPoint": 130,
            "total": 22302
        }),
        new AnvilPointCostBase(10, <AnvilPointCostModel>{
            "index": 10,
            "boughtFrom": 130,
            "boughtBelow": 150,
            "item": "DesertB3",
            "lastPoint": 150,
            "total": 36119
        }),
        new AnvilPointCostBase(11, <AnvilPointCostModel>{
            "index": 11,
            "boughtFrom": 150,
            "boughtBelow": 175,
            "item": "DesertC1",
            "lastPoint": 175,
            "total": 56115
        }),
        new AnvilPointCostBase(12, <AnvilPointCostModel>{
            "index": 12,
            "boughtFrom": 175,
            "boughtBelow": 200,
            "item": "DesertC2",
            "lastPoint": 200,
            "total": 69153
        }),
        new AnvilPointCostBase(13, <AnvilPointCostModel>{
            "index": 13,
            "boughtFrom": 200,
            "boughtBelow": 225,
            "item": "DesertC4",
            "lastPoint": 225,
            "total": 83052
        }),
        new AnvilPointCostBase(14, <AnvilPointCostModel>{
            "index": 14,
            "boughtFrom": 225,
            "boughtBelow": 250,
            "item": "SnowA2",
            "lastPoint": 250,
            "total": 97751
        }),
        new AnvilPointCostBase(15, <AnvilPointCostModel>{
            "index": 15,
            "boughtFrom": 250,
            "boughtBelow": 280,
            "item": "SnowB1",
            "lastPoint": 280,
            "total": 137768
        }),
        new AnvilPointCostBase(16, <AnvilPointCostModel>{
            "index": 16,
            "boughtFrom": 280,
            "boughtBelow": 310,
            "item": "SnowB3",
            "lastPoint": 310,
            "total": 161274
        }),
        new AnvilPointCostBase(17, <AnvilPointCostModel>{
            "index": 17,
            "boughtFrom": 310,
            "boughtBelow": 350,
            "item": "SnowC1",
            "lastPoint": 350,
            "total": 253626
        }),
        new AnvilPointCostBase(18, <AnvilPointCostModel>{
            "index": 18,
            "boughtFrom": 350,
            "boughtBelow": 375,
            "item": "SnowA4",
            "lastPoint": 375,
            "total": 181978
        }),
        new AnvilPointCostBase(19, <AnvilPointCostModel>{
            "index": 19,
            "boughtFrom": 375,
            "boughtBelow": 410,
            "item": "GalaxyA1",
            "lastPoint": 410,
            "total": 286469
        }),
        new AnvilPointCostBase(20, <AnvilPointCostModel>{
            "index": 20,
            "boughtFrom": 410,
            "boughtBelow": 440,
            "item": "GalaxyA3",
            "lastPoint": 440,
            "total": 276091
        }),
        new AnvilPointCostBase(21, <AnvilPointCostModel>{
            "index": 21,
            "boughtFrom": 440,
            "boughtBelow": 470,
            "item": "GalaxyA4",
            "lastPoint": 470,
            "total": 305321
        }),
        new AnvilPointCostBase(22, <AnvilPointCostModel>{
            "index": 22,
            "boughtFrom": 470,
            "boughtBelow": 500,
            "item": "GalaxyB1",
            "lastPoint": 500,
            "total": 335497
        }),
        new AnvilPointCostBase(23, <AnvilPointCostModel>{
            "index": 23,
            "boughtFrom": 500,
            "boughtBelow": 540,
            "item": "GalaxyB3",
            "lastPoint": 540,
            "total": 495864
        }),
        new AnvilPointCostBase(24, <AnvilPointCostModel>{
            "index": 24,
            "boughtFrom": 540,
            "boughtBelow": 600,
            "item": "GalaxyC1",
            "lastPoint": 600,
            "total": 852041
        }),
        new AnvilPointCostBase(25, <AnvilPointCostModel>{
            "index": 25,
            "boughtFrom": 600,
            "boughtBelow": undefined,
            "item": "GalaxyC4",
            "lastPoint": 700,
            "total": 1725270
        })    
]
}
