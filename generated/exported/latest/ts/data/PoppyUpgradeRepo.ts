import { OwlUpgradeModel } from '../model/owlUpgradeModel';

export class OwlUpgradeBase { constructor(public index: number, public data: OwlUpgradeModel) { } }



export const initPoppyUpgradeRepo = () => {
    return [    
        new OwlUpgradeBase(0, <OwlUpgradeModel>{
            "name": "tasty Fishbait",
            "x0": 4,
            "x1": 1.06,
            "unlock": 100,
            "description": "Catch { Fish every 30 seconds",
            "x2": 10
        }),
        new OwlUpgradeBase(1, <OwlUpgradeModel>{
            "name": "Quick Reeling",
            "x0": 150,
            "x1": 1.2,
            "unlock": 500,
            "description": "Bluefin fishing speed is ]x Faster",
            "x2": 5
        }),
        new OwlUpgradeBase(2, <OwlUpgradeModel>{
            "name": "Shiny Lure",
            "x0": 500,
            "x1": 3.5,
            "unlock": 2500,
            "description": "Catch Shiny Fish at a rate of {%/hr",
            "x2": 50
        }),
        new OwlUpgradeBase(3, <OwlUpgradeModel>{
            "name": "Bonuses from Poppy",
            "x0": 10000,
            "x1": 3,
            "unlock": 30000,
            "description": "Gain a permanent bonus in the real game!",
            "x2": 10
        }),
        new OwlUpgradeBase(4, <OwlUpgradeModel>{
            "name": "fishy discount",
            "x0": 30000,
            "x1": 1.13,
            "unlock": 250000,
            "description": "All fish upgrades are ~% cheaper",
            "x2": 10
        }),
        new OwlUpgradeBase(5, <OwlUpgradeModel>{
            "name": "Juicy Worm",
            "x0": 150000,
            "x1": 1.07,
            "unlock": 3000000,
            "description": "Catch +{ more Bluefin Fish each time",
            "x2": 50
        }),
        new OwlUpgradeBase(6, <OwlUpgradeModel>{
            "name": "Fisheroo Reset",
            "x0": 40000000,
            "x1": 20,
            "unlock": 25000000,
            "description": "Reset all upgrades and fish for bonuses!",
            "x2": 1
        }),
        new OwlUpgradeBase(7, <OwlUpgradeModel>{
            "name": "Fishing Buddy",
            "x0": 1200000000,
            "x1": 7.5,
            "unlock": 600000000,
            "description": "Recruit a new Bluefin fisherman!",
            "x2": 1
        }),
        new OwlUpgradeBase(8, <OwlUpgradeModel>{
            "name": "Lightning Quickness",
            "x0": 600000000,
            "x1": 1.12,
            "unlock": 4000000000,
            "description": "Shiny fishing speed is ]x faster",
            "x2": 5
        }),
        new OwlUpgradeBase(9, <OwlUpgradeModel>{
            "name": "Fisheroo Investing",
            "x0": 7500000000,
            "x1": 1.7,
            "unlock": 14000000000,
            "description": "Next Fisheroo Reset gives +{ more pts!",
            "x2": 1
        }),
        new OwlUpgradeBase(10, <OwlUpgradeModel>{
            "name": "Multihook Fishing",
            "x0": 20000000000,
            "x1": 1.12,
            "unlock": 80000000000,
            "description": "Catch +{ more Bluefin Fish each time",
            "x2": 200
        }),
        new OwlUpgradeBase(11, <OwlUpgradeModel>{
            "name": "Greatest Catch",
            "x0": 1500000000000,
            "x1": 15,
            "unlock": 400000000000,
            "description": "Reset it all. Gain a permanent Megafish",
            "x2": 5
        }),
        new OwlUpgradeBase(12, <OwlUpgradeModel>{
            "name": "Super Yummy bait",
            "x0": 1,
            "x1": 1.15,
            "unlock": 0,
            "description": "Catch +{ more Bluefin Fish each time",
            "x2": 100
        }),
        new OwlUpgradeBase(13, <OwlUpgradeModel>{
            "name": "Bonus Catching",
            "x0": 1,
            "x1": 1.1,
            "unlock": 0,
            "description": "+?% chance for extra shiny catches",
            "x2": 700
        }),
        new OwlUpgradeBase(14, <OwlUpgradeModel>{
            "name": "Bluefin Frenzy",
            "x0": 1,
            "x1": 1.2,
            "unlock": 0,
            "description": "Boosts the amount of Bluefin Fish caught by +{%",
            "x2": 8
        }),
        new OwlUpgradeBase(15, <OwlUpgradeModel>{
            "name": "Fishy Reductions",
            "x0": 4,
            "x1": 1.15,
            "unlock": 0,
            "description": "All bluefin fish upgrades are ~% cheaper",
            "x2": 15
        }),
        new OwlUpgradeBase(16, <OwlUpgradeModel>{
            "name": "Super Tarbait",
            "x0": 2,
            "x1": 1.15,
            "unlock": 0,
            "description": "Catch Tartar Fish ]x faster",
            "x2": 5
        }),
        new OwlUpgradeBase(17, <OwlUpgradeModel>{
            "name": "Tarrific Resets",
            "x0": 3,
            "x1": 2,
            "unlock": 0,
            "description": "Next Fisheroo Reset gives +{ more pts to spend!",
            "x2": 1
        }),
        new OwlUpgradeBase(18, <OwlUpgradeModel>{
            "name": "Mongo Multipliers",
            "x0": 2,
            "x1": 1.1,
            "unlock": 0,
            "description": "Multipliers in Shiny Fishing show up ?% more often!",
            "x2": 30
        }),
        new OwlUpgradeBase(19, <OwlUpgradeModel>{
            "name": "King Worm",
            "x0": 5,
            "x1": 1.2,
            "unlock": 0,
            "description": "Catch +{ more Bluefin Fish every 100 seconds",
            "x2": 1000
        })    
]
}
