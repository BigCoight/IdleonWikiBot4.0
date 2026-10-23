import { StatueFlairTierModel } from '../model/statueFlairTierModel';
import { StatueRowModel } from '../model/statueRowModel';

export class StatueRowBase { constructor(public index: number, public data: StatueRowModel) { } }



export const initStatue = () => {
    return [    
        new StatueRowBase(0, <StatueRowModel>{
            "name": "Power",
            "effect": "@Base Damage",
            "dk": 30,
            "bonus": 3,
            "flairMarble": 0,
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
        new StatueRowBase(1, <StatueRowModel>{
            "name": "Speed",
            "effect": "%@Move Speed",
            "dk": 65,
            "bonus": 0.1,
            "flairMarble": 0,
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
        new StatueRowBase(2, <StatueRowModel>{
            "name": "Mining",
            "effect": "@Mining Power",
            "dk": 280,
            "bonus": 0.3,
            "flairMarble": 0,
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
        new StatueRowBase(3, <StatueRowModel>{
            "name": "Feasty",
            "effect": "%@Food Effect",
            "dk": 320,
            "bonus": 1,
            "flairMarble": 0,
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
        new StatueRowBase(4, <StatueRowModel>{
            "name": "Health",
            "effect": "@Base Health",
            "dk": 0,
            "bonus": 3,
            "flairMarble": 0,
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
        new StatueRowBase(5, <StatueRowModel>{
            "name": "Kachow",
            "effect": "%@Crit Damage",
            "dk": -15,
            "bonus": 0.4,
            "flairMarble": 1,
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
        new StatueRowBase(6, <StatueRowModel>{
            "name": "Lumberbob",
            "effect": "@Choppin Power",
            "dk": 90,
            "bonus": 0.3,
            "flairMarble": 0,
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
        new StatueRowBase(7, <StatueRowModel>{
            "name": "Thicc Skin",
            "effect": "@Base Defence",
            "dk": 210,
            "bonus": 1,
            "flairMarble": 0,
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
        new StatueRowBase(8, <StatueRowModel>{
            "name": "Oceanman",
            "effect": "@Fishing Power",
            "dk": 115,
            "bonus": 0.3,
            "flairMarble": 1,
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
        new StatueRowBase(9, <StatueRowModel>{
            "name": "Ol Reliable",
            "effect": "@Catchin Power",
            "dk": 45,
            "bonus": 0.3,
            "flairMarble": 1,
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
        new StatueRowBase(10, <StatueRowModel>{
            "name": "Exp",
            "effect": "%@Class Exp",
            "dk": 0,
            "bonus": 0.1,
            "flairMarble": 1,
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
        new StatueRowBase(11, <StatueRowModel>{
            "name": "Anvil",
            "effect": "%@Product Spd",
            "dk": 165,
            "bonus": 0.5,
            "flairMarble": 0,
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
        new StatueRowBase(12, <StatueRowModel>{
            "name": "Cauldron",
            "effect": "%@Alchemy Exp",
            "dk": 280,
            "bonus": 0.5,
            "flairMarble": 1,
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
        new StatueRowBase(13, <StatueRowModel>{
            "name": "Beholder",
            "effect": "%@Crit Chance",
            "dk": 300,
            "bonus": 0.2,
            "flairMarble": 1,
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
        new StatueRowBase(14, <StatueRowModel>{
            "name": "Bullseye",
            "effect": "%@Accuracy",
            "dk": 110,
            "bonus": 0.8,
            "flairMarble": 1,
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
        new StatueRowBase(15, <StatueRowModel>{
            "name": "Box",
            "effect": "@Trappin Power",
            "dk": 180,
            "bonus": 0.3,
            "flairMarble": 2,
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
        new StatueRowBase(16, <StatueRowModel>{
            "name": "Twosoul",
            "effect": "@Worship Power",
            "dk": 260,
            "bonus": 0.3,
            "flairMarble": 2,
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
        new StatueRowBase(17, <StatueRowModel>{
            "name": "Ehexpee",
            "effect": "%@Skill Exp",
            "dk": 69,
            "bonus": 0.1,
            "flairMarble": 2,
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
        new StatueRowBase(18, <StatueRowModel>{
            "name": "Seesaw",
            "effect": "%@Cons Exp",
            "dk": 13,
            "bonus": 0.5,
            "flairMarble": 2,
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
        new StatueRowBase(19, <StatueRowModel>{
            "name": "Pecunia",
            "effect": "%@Coins",
            "dk": 50,
            "bonus": 1,
            "flairMarble": 1,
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
        new StatueRowBase(20, <StatueRowModel>{
            "name": "Mutton",
            "effect": "%@Cooking Exp",
            "dk": 0,
            "bonus": 0.3,
            "flairMarble": 3,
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
        new StatueRowBase(21, <StatueRowModel>{
            "name": "Egg",
            "effect": "%@Breeding Exp",
            "dk": 25,
            "bonus": 0.4,
            "flairMarble": 3,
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
        new StatueRowBase(22, <StatueRowModel>{
            "name": "Battleaxe",
            "effect": "%@Damage",
            "dk": 300,
            "bonus": 0.2,
            "flairMarble": 0,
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
        new StatueRowBase(23, <StatueRowModel>{
            "name": "Spiral",
            "effect": "%@Divinity Exp",
            "dk": 70,
            "bonus": 1,
            "flairMarble": 4,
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
        new StatueRowBase(24, <StatueRowModel>{
            "name": "Boat",
            "effect": "%@Sailing Spd",
            "dk": 210,
            "bonus": 0.5,
            "flairMarble": 4,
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
        new StatueRowBase(25, <StatueRowModel>{
            "name": "Compost",
            "effect": "%@Farming Exp",
            "dk": 75,
            "bonus": 0.4,
            "flairMarble": 5,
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
        new StatueRowBase(26, <StatueRowModel>{
            "name": "Stealth",
            "effect": "%@Stealth",
            "dk": 185,
            "bonus": 0.3,
            "flairMarble": 5,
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
        new StatueRowBase(27, <StatueRowModel>{
            "name": "Essence",
            "effect": "%@White Ess",
            "dk": 160,
            "bonus": 0.6,
            "flairMarble": 5,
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
        new StatueRowBase(28, <StatueRowModel>{
            "name": "Villager",
            "effect": "%@Villager Exp",
            "dk": 120,
            "bonus": 0.3,
            "flairMarble": 4,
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
        new StatueRowBase(29, <StatueRowModel>{
            "name": "Dragon",
            "effect": "%@Statues Bonus",
            "dk": 270,
            "bonus": 0.2,
            "flairMarble": 3,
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
        new StatueRowBase(30, <StatueRowModel>{
            "name": "Spelunky",
            "effect": "%@Spelunk Exp",
            "dk": 43,
            "bonus": 0.1,
            "flairMarble": 6,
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
        new StatueRowBase(31, <StatueRowModel>{
            "name": "Coral",
            "effect": "%@Daily Coral",
            "dk": 181,
            "bonus": 0.02,
            "flairMarble": 6,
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
