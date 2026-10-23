import { StatueFlairModel } from '../model/statueFlairModel';
import { StatueFlairTierModel } from '../model/statueFlairTierModel';

export class StatueFlairBase { constructor(public index: number, public data: StatueFlairModel) { } }



export const initStatueFlairRepo = () => {
    return [    
        new StatueFlairBase(0, <StatueFlairModel>{
            "statue": 0,
            "marble": "RGshard0",
            "unlockedBy": "Statue Flair",
            "obtainable": true,
            "tiers": [
                {
                    "tier": 1,
                    "cost": 10,
                    "expMulti": 7
                },
                {
                    "tier": 2,
                    "cost": 50,
                    "expMulti": 15
                },
                {
                    "tier": 3,
                    "cost": 250,
                    "expMulti": 25
                },
                {
                    "tier": 4,
                    "cost": 1250,
                    "expMulti": 33
                }
            ]
        }),
        new StatueFlairBase(1, <StatueFlairModel>{
            "statue": 1,
            "marble": "RGshard0",
            "unlockedBy": "Statue Flair",
            "obtainable": true,
            "tiers": [
                {
                    "tier": 1,
                    "cost": 20,
                    "expMulti": 7
                },
                {
                    "tier": 2,
                    "cost": 100,
                    "expMulti": 15
                },
                {
                    "tier": 3,
                    "cost": 500,
                    "expMulti": 25
                },
                {
                    "tier": 4,
                    "cost": 2500,
                    "expMulti": 33
                }
            ]
        }),
        new StatueFlairBase(2, <StatueFlairModel>{
            "statue": 2,
            "marble": "RGshard0",
            "unlockedBy": "Statue Flair",
            "obtainable": true,
            "tiers": [
                {
                    "tier": 1,
                    "cost": 30,
                    "expMulti": 7
                },
                {
                    "tier": 2,
                    "cost": 150,
                    "expMulti": 15
                },
                {
                    "tier": 3,
                    "cost": 750,
                    "expMulti": 25
                },
                {
                    "tier": 4,
                    "cost": 3750,
                    "expMulti": 33
                }
            ]
        }),
        new StatueFlairBase(3, <StatueFlairModel>{
            "statue": 3,
            "marble": "RGshard0",
            "unlockedBy": "Statue Flair",
            "obtainable": true,
            "tiers": [
                {
                    "tier": 1,
                    "cost": 40,
                    "expMulti": 7
                },
                {
                    "tier": 2,
                    "cost": 200,
                    "expMulti": 15
                },
                {
                    "tier": 3,
                    "cost": 1000,
                    "expMulti": 25
                },
                {
                    "tier": 4,
                    "cost": 5000,
                    "expMulti": 33
                }
            ]
        }),
        new StatueFlairBase(4, <StatueFlairModel>{
            "statue": 4,
            "marble": "RGshard0",
            "unlockedBy": "Statue Flair",
            "obtainable": true,
            "tiers": [
                {
                    "tier": 1,
                    "cost": 50,
                    "expMulti": 7
                },
                {
                    "tier": 2,
                    "cost": 250,
                    "expMulti": 15
                },
                {
                    "tier": 3,
                    "cost": 1250,
                    "expMulti": 25
                },
                {
                    "tier": 4,
                    "cost": 6250,
                    "expMulti": 33
                }
            ]
        }),
        new StatueFlairBase(5, <StatueFlairModel>{
            "statue": 5,
            "marble": "RGshard1",
            "unlockedBy": "Statue Flair",
            "obtainable": true,
            "tiers": [
                {
                    "tier": 1,
                    "cost": 60,
                    "expMulti": 7
                },
                {
                    "tier": 2,
                    "cost": 300,
                    "expMulti": 15
                },
                {
                    "tier": 3,
                    "cost": 1500,
                    "expMulti": 25
                },
                {
                    "tier": 4,
                    "cost": 7500,
                    "expMulti": 33
                }
            ]
        }),
        new StatueFlairBase(6, <StatueFlairModel>{
            "statue": 6,
            "marble": "RGshard0",
            "unlockedBy": "Statue Flair",
            "obtainable": true,
            "tiers": [
                {
                    "tier": 1,
                    "cost": 70,
                    "expMulti": 7
                },
                {
                    "tier": 2,
                    "cost": 350,
                    "expMulti": 15
                },
                {
                    "tier": 3,
                    "cost": 1750,
                    "expMulti": 25
                },
                {
                    "tier": 4,
                    "cost": 8750,
                    "expMulti": 33
                }
            ]
        }),
        new StatueFlairBase(7, <StatueFlairModel>{
            "statue": 7,
            "marble": "RGshard0",
            "unlockedBy": "Statue Flair",
            "obtainable": true,
            "tiers": [
                {
                    "tier": 1,
                    "cost": 80,
                    "expMulti": 7
                },
                {
                    "tier": 2,
                    "cost": 400,
                    "expMulti": 15
                },
                {
                    "tier": 3,
                    "cost": 2000,
                    "expMulti": 25
                },
                {
                    "tier": 4,
                    "cost": 10000,
                    "expMulti": 33
                }
            ]
        }),
        new StatueFlairBase(8, <StatueFlairModel>{
            "statue": 8,
            "marble": "RGshard1",
            "unlockedBy": "Statue Flair",
            "obtainable": true,
            "tiers": [
                {
                    "tier": 1,
                    "cost": 90,
                    "expMulti": 7
                },
                {
                    "tier": 2,
                    "cost": 450,
                    "expMulti": 15
                },
                {
                    "tier": 3,
                    "cost": 2250,
                    "expMulti": 25
                },
                {
                    "tier": 4,
                    "cost": 11250,
                    "expMulti": 33
                }
            ]
        }),
        new StatueFlairBase(9, <StatueFlairModel>{
            "statue": 9,
            "marble": "RGshard1",
            "unlockedBy": "Statue Flair",
            "obtainable": true,
            "tiers": [
                {
                    "tier": 1,
                    "cost": 100,
                    "expMulti": 7
                },
                {
                    "tier": 2,
                    "cost": 500,
                    "expMulti": 15
                },
                {
                    "tier": 3,
                    "cost": 2500,
                    "expMulti": 25
                },
                {
                    "tier": 4,
                    "cost": 12500,
                    "expMulti": 33
                }
            ]
        }),
        new StatueFlairBase(10, <StatueFlairModel>{
            "statue": 10,
            "marble": "RGshard1",
            "unlockedBy": "Statue Flair",
            "obtainable": true,
            "tiers": [
                {
                    "tier": 1,
                    "cost": 110,
                    "expMulti": 7
                },
                {
                    "tier": 2,
                    "cost": 550,
                    "expMulti": 15
                },
                {
                    "tier": 3,
                    "cost": 2750,
                    "expMulti": 25
                },
                {
                    "tier": 4,
                    "cost": 13750,
                    "expMulti": 33
                }
            ]
        }),
        new StatueFlairBase(11, <StatueFlairModel>{
            "statue": 11,
            "marble": "RGshard0",
            "unlockedBy": "Statue Flair",
            "obtainable": true,
            "tiers": [
                {
                    "tier": 1,
                    "cost": 120,
                    "expMulti": 7
                },
                {
                    "tier": 2,
                    "cost": 600,
                    "expMulti": 15
                },
                {
                    "tier": 3,
                    "cost": 3000,
                    "expMulti": 25
                },
                {
                    "tier": 4,
                    "cost": 15000,
                    "expMulti": 33
                }
            ]
        }),
        new StatueFlairBase(12, <StatueFlairModel>{
            "statue": 12,
            "marble": "RGshard1",
            "unlockedBy": "Statue Flair",
            "obtainable": true,
            "tiers": [
                {
                    "tier": 1,
                    "cost": 130,
                    "expMulti": 7
                },
                {
                    "tier": 2,
                    "cost": 650,
                    "expMulti": 15
                },
                {
                    "tier": 3,
                    "cost": 3250,
                    "expMulti": 25
                },
                {
                    "tier": 4,
                    "cost": 16250,
                    "expMulti": 33
                }
            ]
        }),
        new StatueFlairBase(13, <StatueFlairModel>{
            "statue": 13,
            "marble": "RGshard1",
            "unlockedBy": "Statue Flair",
            "obtainable": true,
            "tiers": [
                {
                    "tier": 1,
                    "cost": 140,
                    "expMulti": 7
                },
                {
                    "tier": 2,
                    "cost": 700,
                    "expMulti": 15
                },
                {
                    "tier": 3,
                    "cost": 3500,
                    "expMulti": 25
                },
                {
                    "tier": 4,
                    "cost": 17500,
                    "expMulti": 33
                }
            ]
        }),
        new StatueFlairBase(14, <StatueFlairModel>{
            "statue": 14,
            "marble": "RGshard1",
            "unlockedBy": "Statue Flair",
            "obtainable": true,
            "tiers": [
                {
                    "tier": 1,
                    "cost": 150,
                    "expMulti": 7
                },
                {
                    "tier": 2,
                    "cost": 750,
                    "expMulti": 15
                },
                {
                    "tier": 3,
                    "cost": 3750,
                    "expMulti": 25
                },
                {
                    "tier": 4,
                    "cost": 18750,
                    "expMulti": 33
                }
            ]
        }),
        new StatueFlairBase(15, <StatueFlairModel>{
            "statue": 15,
            "marble": "RGshard2",
            "unlockedBy": "Statue Flair",
            "obtainable": true,
            "tiers": [
                {
                    "tier": 1,
                    "cost": 160,
                    "expMulti": 7
                },
                {
                    "tier": 2,
                    "cost": 800,
                    "expMulti": 15
                },
                {
                    "tier": 3,
                    "cost": 4000,
                    "expMulti": 25
                },
                {
                    "tier": 4,
                    "cost": 20000,
                    "expMulti": 33
                }
            ]
        }),
        new StatueFlairBase(16, <StatueFlairModel>{
            "statue": 16,
            "marble": "RGshard2",
            "unlockedBy": "Statue Flair",
            "obtainable": true,
            "tiers": [
                {
                    "tier": 1,
                    "cost": 170,
                    "expMulti": 7
                },
                {
                    "tier": 2,
                    "cost": 850,
                    "expMulti": 15
                },
                {
                    "tier": 3,
                    "cost": 4250,
                    "expMulti": 25
                },
                {
                    "tier": 4,
                    "cost": 21250,
                    "expMulti": 33
                }
            ]
        }),
        new StatueFlairBase(17, <StatueFlairModel>{
            "statue": 17,
            "marble": "RGshard2",
            "unlockedBy": "Statue Flair",
            "obtainable": true,
            "tiers": [
                {
                    "tier": 1,
                    "cost": 180,
                    "expMulti": 7
                },
                {
                    "tier": 2,
                    "cost": 900,
                    "expMulti": 15
                },
                {
                    "tier": 3,
                    "cost": 4500,
                    "expMulti": 25
                },
                {
                    "tier": 4,
                    "cost": 22500,
                    "expMulti": 33
                }
            ]
        }),
        new StatueFlairBase(18, <StatueFlairModel>{
            "statue": 18,
            "marble": "RGshard2",
            "unlockedBy": "Statue Flair",
            "obtainable": true,
            "tiers": [
                {
                    "tier": 1,
                    "cost": 190,
                    "expMulti": 7
                },
                {
                    "tier": 2,
                    "cost": 950,
                    "expMulti": 15
                },
                {
                    "tier": 3,
                    "cost": 4750,
                    "expMulti": 25
                },
                {
                    "tier": 4,
                    "cost": 23750,
                    "expMulti": 33
                }
            ]
        }),
        new StatueFlairBase(19, <StatueFlairModel>{
            "statue": 19,
            "marble": "RGshard1",
            "unlockedBy": "Statue Flair",
            "obtainable": true,
            "tiers": [
                {
                    "tier": 1,
                    "cost": 200,
                    "expMulti": 7
                },
                {
                    "tier": 2,
                    "cost": 1000,
                    "expMulti": 15
                },
                {
                    "tier": 3,
                    "cost": 5000,
                    "expMulti": 25
                },
                {
                    "tier": 4,
                    "cost": 25000,
                    "expMulti": 33
                }
            ]
        }),
        new StatueFlairBase(20, <StatueFlairModel>{
            "statue": 20,
            "marble": "RGshard3",
            "unlockedBy": "Statue Flair",
            "obtainable": true,
            "tiers": [
                {
                    "tier": 1,
                    "cost": 210,
                    "expMulti": 7
                },
                {
                    "tier": 2,
                    "cost": 1050,
                    "expMulti": 15
                },
                {
                    "tier": 3,
                    "cost": 5250,
                    "expMulti": 25
                },
                {
                    "tier": 4,
                    "cost": 26250,
                    "expMulti": 33
                }
            ]
        }),
        new StatueFlairBase(21, <StatueFlairModel>{
            "statue": 21,
            "marble": "RGshard3",
            "unlockedBy": "Statue Flair",
            "obtainable": true,
            "tiers": [
                {
                    "tier": 1,
                    "cost": 220,
                    "expMulti": 7
                },
                {
                    "tier": 2,
                    "cost": 1100,
                    "expMulti": 15
                },
                {
                    "tier": 3,
                    "cost": 5500,
                    "expMulti": 25
                },
                {
                    "tier": 4,
                    "cost": 27500,
                    "expMulti": 33
                }
            ]
        }),
        new StatueFlairBase(22, <StatueFlairModel>{
            "statue": 22,
            "marble": "RGshard0",
            "unlockedBy": "Statue Flair",
            "obtainable": true,
            "tiers": [
                {
                    "tier": 1,
                    "cost": 230,
                    "expMulti": 7
                },
                {
                    "tier": 2,
                    "cost": 1150,
                    "expMulti": 15
                },
                {
                    "tier": 3,
                    "cost": 5750,
                    "expMulti": 25
                },
                {
                    "tier": 4,
                    "cost": 28750,
                    "expMulti": 33
                }
            ]
        }),
        new StatueFlairBase(23, <StatueFlairModel>{
            "statue": 23,
            "marble": "RGshard4",
            "unlockedBy": "Statue Flair",
            "obtainable": false,
            "tiers": [
                {
                    "tier": 1,
                    "cost": 240,
                    "expMulti": 7
                },
                {
                    "tier": 2,
                    "cost": 1200,
                    "expMulti": 15
                },
                {
                    "tier": 3,
                    "cost": 6000,
                    "expMulti": 25
                },
                {
                    "tier": 4,
                    "cost": 30000,
                    "expMulti": 33
                }
            ]
        }),
        new StatueFlairBase(24, <StatueFlairModel>{
            "statue": 24,
            "marble": "RGshard4",
            "unlockedBy": "Statue Flair",
            "obtainable": false,
            "tiers": [
                {
                    "tier": 1,
                    "cost": 250,
                    "expMulti": 7
                },
                {
                    "tier": 2,
                    "cost": 1250,
                    "expMulti": 15
                },
                {
                    "tier": 3,
                    "cost": 6250,
                    "expMulti": 25
                },
                {
                    "tier": 4,
                    "cost": 31250,
                    "expMulti": 33
                }
            ]
        }),
        new StatueFlairBase(25, <StatueFlairModel>{
            "statue": 25,
            "marble": "RGshard5",
            "unlockedBy": "Statue Flair",
            "obtainable": false,
            "tiers": [
                {
                    "tier": 1,
                    "cost": 260,
                    "expMulti": 7
                },
                {
                    "tier": 2,
                    "cost": 1300,
                    "expMulti": 15
                },
                {
                    "tier": 3,
                    "cost": 6500,
                    "expMulti": 25
                },
                {
                    "tier": 4,
                    "cost": 32500,
                    "expMulti": 33
                }
            ]
        }),
        new StatueFlairBase(26, <StatueFlairModel>{
            "statue": 26,
            "marble": "RGshard5",
            "unlockedBy": "Statue Flair",
            "obtainable": false,
            "tiers": [
                {
                    "tier": 1,
                    "cost": 270,
                    "expMulti": 7
                },
                {
                    "tier": 2,
                    "cost": 1350,
                    "expMulti": 15
                },
                {
                    "tier": 3,
                    "cost": 6750,
                    "expMulti": 25
                },
                {
                    "tier": 4,
                    "cost": 33750,
                    "expMulti": 33
                }
            ]
        }),
        new StatueFlairBase(27, <StatueFlairModel>{
            "statue": 27,
            "marble": "RGshard5",
            "unlockedBy": "Statue Flair",
            "obtainable": false,
            "tiers": [
                {
                    "tier": 1,
                    "cost": 280,
                    "expMulti": 7
                },
                {
                    "tier": 2,
                    "cost": 1400,
                    "expMulti": 15
                },
                {
                    "tier": 3,
                    "cost": 7000,
                    "expMulti": 25
                },
                {
                    "tier": 4,
                    "cost": 35000,
                    "expMulti": 33
                }
            ]
        }),
        new StatueFlairBase(28, <StatueFlairModel>{
            "statue": 28,
            "marble": "RGshard4",
            "unlockedBy": "Statue Flair",
            "obtainable": false,
            "tiers": [
                {
                    "tier": 1,
                    "cost": 290,
                    "expMulti": 7
                },
                {
                    "tier": 2,
                    "cost": 1450,
                    "expMulti": 15
                },
                {
                    "tier": 3,
                    "cost": 7250,
                    "expMulti": 25
                },
                {
                    "tier": 4,
                    "cost": 36250,
                    "expMulti": 33
                }
            ]
        }),
        new StatueFlairBase(29, <StatueFlairModel>{
            "statue": 29,
            "marble": "RGshard3",
            "unlockedBy": "Statue Flair",
            "obtainable": true,
            "tiers": [
                {
                    "tier": 1,
                    "cost": 300,
                    "expMulti": 7
                },
                {
                    "tier": 2,
                    "cost": 1500,
                    "expMulti": 15
                },
                {
                    "tier": 3,
                    "cost": 7500,
                    "expMulti": 25
                },
                {
                    "tier": 4,
                    "cost": 37500,
                    "expMulti": 33
                }
            ]
        }),
        new StatueFlairBase(30, <StatueFlairModel>{
            "statue": 30,
            "marble": "RGshard6",
            "unlockedBy": "Statue Flair",
            "obtainable": false,
            "tiers": [
                {
                    "tier": 1,
                    "cost": 310,
                    "expMulti": 7
                },
                {
                    "tier": 2,
                    "cost": 1550,
                    "expMulti": 15
                },
                {
                    "tier": 3,
                    "cost": 7750,
                    "expMulti": 25
                },
                {
                    "tier": 4,
                    "cost": 38750,
                    "expMulti": 33
                }
            ]
        }),
        new StatueFlairBase(31, <StatueFlairModel>{
            "statue": 31,
            "marble": "RGshard6",
            "unlockedBy": "Statue Flair",
            "obtainable": false,
            "tiers": [
                {
                    "tier": 1,
                    "cost": 320,
                    "expMulti": 7
                },
                {
                    "tier": 2,
                    "cost": 1600,
                    "expMulti": 15
                },
                {
                    "tier": 3,
                    "cost": 8000,
                    "expMulti": 25
                },
                {
                    "tier": 4,
                    "cost": 40000,
                    "expMulti": 33
                }
            ]
        })    
]
}
