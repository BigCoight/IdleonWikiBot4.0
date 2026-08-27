import { SushiStationUpgradeModel } from '../model/sushiStationUpgradeModel';

export class SushiStationUpgradeBase { constructor(public index: number, public data: SushiStationUpgradeModel) { } }



export const initSushiStationUpgradeRepo = () => {
    return [    
        new SushiStationUpgradeBase(0, <SushiStationUpgradeModel>{
            "name": "Sushi Slot",
            "baseCost": 50,
            "costScaling": 3.5,
            "maxLevel": 1,
            "x1": 0,
            "description": "Adds a new slot for your Sushi Station!",
            "displayOrder": 6
        }),
        new SushiStationUpgradeBase(1, <SushiStationUpgradeModel>{
            "name": "Fuel Capacity I",
            "baseCost": 9999,
            "costScaling": 1.08,
            "maxLevel": 50,
            "x1": 0,
            "description": "+{ max Fuel Capacity!",
            "displayOrder": 3
        }),
        new SushiStationUpgradeBase(2, <SushiStationUpgradeModel>{
            "name": "Fuel Capacity II",
            "baseCost": 9999,
            "costScaling": 1.1,
            "maxLevel": 200,
            "x1": 0,
            "description": "+{ max Fuel Capacity, and a unique @ $x Fuel Cap bonus!",
            "displayOrder": 8
        }),
        new SushiStationUpgradeBase(3, <SushiStationUpgradeModel>{
            "name": "Fuel Capacity III",
            "baseCost": 9999,
            "costScaling": 1.12,
            "maxLevel": 1500,
            "x1": 0,
            "description": "+{ max Fuel Capacity, and a unique @ $x Fuel Cap bonus!",
            "displayOrder": 18
        }),
        new SushiStationUpgradeBase(4, <SushiStationUpgradeModel>{
            "name": "Fuel Capacity IV",
            "baseCost": 9999,
            "costScaling": 1.13,
            "maxLevel": 10000,
            "x1": 0,
            "description": "+{ max Fuel Capacity, and a unique @ $x Fuel Cap bonus!",
            "displayOrder": 29
        }),
        new SushiStationUpgradeBase(5, <SushiStationUpgradeModel>{
            "name": "Fuel Capacity V",
            "baseCost": 9999,
            "costScaling": 1.15,
            "maxLevel": 50000,
            "x1": 0,
            "description": "+{ max Fuel Capacity, and a unique @ $x Fuel Cap bonus!",
            "displayOrder": 39
        }),
        new SushiStationUpgradeBase(6, <SushiStationUpgradeModel>{
            "name": "Superior Sushi Skillz",
            "baseCost": 35,
            "costScaling": 3.8,
            "maxLevel": 1,
            "x1": 0.2,
            "description": "You can now click the Sushi on your fuel bar to change which sushi you cook, up to Tier $. This also increases fuel cost.",
            "displayOrder": 7
        }),
        new SushiStationUpgradeBase(7, <SushiStationUpgradeModel>{
            "name": "Quality Freshness",
            "baseCost": 25,
            "costScaling": 6.5,
            "maxLevel": 1,
            "x1": 0,
            "description": "{% chance for freshly cooked Sushi to be +1 higher Tier! Cook T1, get T2!",
            "displayOrder": 21
        }),
        new SushiStationUpgradeBase(8, <SushiStationUpgradeModel>{
            "name": "Fastburn Fuel I",
            "baseCost": 9999,
            "costScaling": 1.1,
            "maxLevel": 15,
            "x1": 0,
            "description": "+{% faster Fuel generation! @ Your current rate is $",
            "displayOrder": 1
        }),
        new SushiStationUpgradeBase(9, <SushiStationUpgradeModel>{
            "name": "Fastburn Fuel II",
            "baseCost": 9999,
            "costScaling": 1.12,
            "maxLevel": 100,
            "x1": 0,
            "description": "+{% faster Fuel generation, and a unique @ $x Fuel Generation multi bonus!",
            "displayOrder": 5
        }),
        new SushiStationUpgradeBase(10, <SushiStationUpgradeModel>{
            "name": "Fastburn Fuel III",
            "baseCost": 9999,
            "costScaling": 1.14,
            "maxLevel": 750,
            "x1": 0,
            "description": "+{% faster Fuel generation, and a unique @ $x Fuel Generation multi bonus!",
            "displayOrder": 17
        }),
        new SushiStationUpgradeBase(11, <SushiStationUpgradeModel>{
            "name": "Fastburn Fuel IV",
            "baseCost": 9999,
            "costScaling": 1.16,
            "maxLevel": 5000,
            "x1": 0,
            "description": "+{% faster Fuel generation, and a unique @ $x Fuel Generation multi bonus!",
            "displayOrder": 26
        }),
        new SushiStationUpgradeBase(12, <SushiStationUpgradeModel>{
            "name": "Fastburn Fuel V",
            "baseCost": 9999,
            "costScaling": 1.17,
            "maxLevel": 25000,
            "x1": 0,
            "description": "+{% faster Fuel generation, and a unique @ $x Fuel Generation multi bonus!",
            "displayOrder": 34
        }),
        new SushiStationUpgradeBase(13, <SushiStationUpgradeModel>{
            "name": "Seared Knowledge",
            "baseCost": 1,
            "costScaling": 1.1,
            "maxLevel": 1,
            "x1": 1.5,
            "description": "Whenever a sushi is created in any way, that sushi type gains +1 EXP. Level up sushi for unique knowledge bonuses!",
            "displayOrder": 14
        }),
        new SushiStationUpgradeBase(14, <SushiStationUpgradeModel>{
            "name": "Hot Slot",
            "baseCost": 20,
            "costScaling": 20,
            "maxLevel": 1,
            "x1": 0,
            "description": "Adds a new SPECIAL slot for your Sushi Station... the Hot Plate! Sushi on these slots generate $x more Bucks!",
            "displayOrder": 12
        }),
        new SushiStationUpgradeBase(15, <SushiStationUpgradeModel>{
            "name": "Cold Slot",
            "baseCost": 8,
            "costScaling": 150,
            "maxLevel": 1,
            "x1": 0,
            "description": "Adds a new SPECIAL slot for your Sushi Station... the Cold Plate! Sushi on these slots generate +$ EXP/day for ALL sushi lower tiered than this one!",
            "displayOrder": 33
        }),
        new SushiStationUpgradeBase(16, <SushiStationUpgradeModel>{
            "name": "Milktoast Slot",
            "baseCost": 12,
            "costScaling": 70,
            "maxLevel": 1,
            "x1": 0,
            "description": "Adds a new SPECIAL slot for your Sushi Station... the Milktoast Plate! Sushi on these slots generate +$ EXP/day",
            "displayOrder": 23
        }),
        new SushiStationUpgradeBase(17, <SushiStationUpgradeModel>{
            "name": "Salt Shaker",
            "baseCost": 1,
            "costScaling": 1.1,
            "maxLevel": 1,
            "x1": 2,
            "description": "Click to use once per day. When used, all sushi have a chance of getting a Tier Up! By default, you get +1 shaker use every day, just sayin'.",
            "displayOrder": 10
        }),
        new SushiStationUpgradeBase(18, <SushiStationUpgradeModel>{
            "name": "Pepper Shaker",
            "baseCost": 1,
            "costScaling": 1.1,
            "maxLevel": 1,
            "x1": 3,
            "description": "Click to use once per day. When used, all sushi have a chance to be Perfecto'd, which means its Knowledge Bonus is 2x bigger!",
            "displayOrder": 22
        }),
        new SushiStationUpgradeBase(19, <SushiStationUpgradeModel>{
            "name": "Saffron Shaker",
            "baseCost": 1,
            "costScaling": 1.1,
            "maxLevel": 1,
            "x1": 4,
            "description": "Click to use once per day. When used, all sushi generate 1 hour's worth of Bucks!",
            "displayOrder": 32
        }),
        new SushiStationUpgradeBase(20, <SushiStationUpgradeModel>{
            "name": "Shake N' Bake",
            "baseCost": 10,
            "costScaling": 100,
            "maxLevel": 1,
            "x1": 0,
            "description": "Whenever you use any Shaker, you instantly generate 1 hour's worth of Fuel! Also, {% chance to get 10 hour's worth instead!",
            "displayOrder": 19
        }),
        new SushiStationUpgradeBase(21, <SushiStationUpgradeModel>{
            "name": "Bottomless Shakers",
            "baseCost": 20,
            "costScaling": 12,
            "maxLevel": 1,
            "x1": 0,
            "description": "Whenever you use any Shaker, there's a {% chance to get another usage! Free use, basically...",
            "displayOrder": 28
        }),
        new SushiStationUpgradeBase(22, <SushiStationUpgradeModel>{
            "name": "Sasaphrax Saffron",
            "baseCost": 23,
            "costScaling": 11,
            "maxLevel": 1,
            "x1": 0,
            "description": "Saffron Shaker now generates $ hour's worth of Bucks, not just 1 hour!",
            "displayOrder": 35
        }),
        new SushiStationUpgradeBase(23, <SushiStationUpgradeModel>{
            "name": "Charcoal Fireplace",
            "baseCost": 15,
            "costScaling": 40,
            "maxLevel": 1,
            "x1": 0,
            "description": "Unlock a new Fireplace! This default red charcoal fire increases Fuel generation by +1% per Tier of Sushi in the column above it.",
            "displayOrder": 15
        }),
        new SushiStationUpgradeBase(24, <SushiStationUpgradeModel>{
            "name": "Copper Firelighter",
            "baseCost": 1,
            "costScaling": 1.1,
            "maxLevel": 1,
            "x1": 3,
            "description": "Fireplaces can be changed to blue. Sushi above blue fires have a {% chance of getting +2 tiers instead of +1, so long as it's not your highest tier.",
            "displayOrder": 31
        }),
        new SushiStationUpgradeBase(25, <SushiStationUpgradeModel>{
            "name": "Potassium Firelighter",
            "baseCost": 1,
            "costScaling": 1.1,
            "maxLevel": 1,
            "x1": 5,
            "description": "Fireplaces can be changed to purple, which each give +1蒲/sec @ $",
            "displayOrder": 40
        }),
        new SushiStationUpgradeBase(26, <SushiStationUpgradeModel>{
            "name": "Lithium Firelighter",
            "baseCost": 1,
            "costScaling": 1.1,
            "maxLevel": 1,
            "x1": 4,
            "description": "Fireplaces can be changed to pink. Sushi above pink fires generate $x more Knowledge EXP by all methods and means of doing so! Think about it.",
            "displayOrder": 38
        }),
        new SushiStationUpgradeBase(27, <SushiStationUpgradeModel>{
            "name": "Barium Firelighter",
            "baseCost": 1,
            "costScaling": 1.1,
            "maxLevel": 1,
            "x1": 2,
            "description": "Fireplaces can be changed to green. Sushi above green fires generate $x more Bucks.",
            "displayOrder": 24
        }),
        new SushiStationUpgradeBase(28, <SushiStationUpgradeModel>{
            "name": "Overtuned Fuel",
            "baseCost": 1,
            "costScaling": 1.1,
            "maxLevel": 1,
            "x1": 0,
            "description": "When you generate fuel while at max capacity, you get +1 识 @ $",
            "displayOrder": 37
        }),
        new SushiStationUpgradeBase(29, <SushiStationUpgradeModel>{
            "name": "Heat of the East Wind",
            "baseCost": 1,
            "costScaling": 1.1,
            "maxLevel": 1,
            "x1": 0,
            "description": "When a sushi is combined, it tiers-up the sushi to its right, but only if that sushi is lower tiered. @ This only works on sushi Tier $ and lower.",
            "displayOrder": 25
        }),
        new SushiStationUpgradeBase(30, <SushiStationUpgradeModel>{
            "name": "Customer Surcharge I",
            "baseCost": 9999,
            "costScaling": 1.14,
            "maxLevel": 2,
            "x1": 0,
            "description": "All your sushi generate Bucks based on their tier. Higher tier sushi generate way more! @ This upgrade boosts all Bucks generated by +{%",
            "displayOrder": 4
        }),
        new SushiStationUpgradeBase(31, <SushiStationUpgradeModel>{
            "name": "Customer Surcharge II",
            "baseCost": 9999,
            "costScaling": 1.16,
            "maxLevel": 3,
            "x1": 0,
            "description": "All your sushi generate +{% more Bucks! Also, each unique sushi you create gives a 1.10x multiplicative bonus to Bucks generated, did you know that?",
            "displayOrder": 11
        }),
        new SushiStationUpgradeBase(32, <SushiStationUpgradeModel>{
            "name": "Customer Surcharge III",
            "baseCost": 9999,
            "costScaling": 1.17,
            "maxLevel": 5,
            "x1": 0,
            "description": "All your sushi generate +{% more Bucks!",
            "displayOrder": 20
        }),
        new SushiStationUpgradeBase(33, <SushiStationUpgradeModel>{
            "name": "Customer Surcharge IV",
            "baseCost": 9999,
            "costScaling": 1.19,
            "maxLevel": 10,
            "x1": 0,
            "description": "All your sushi generate +{% more Bucks!",
            "displayOrder": 36
        }),
        new SushiStationUpgradeBase(34, <SushiStationUpgradeModel>{
            "name": "Customer Surcharge V",
            "baseCost": 9999,
            "costScaling": 1.2,
            "maxLevel": 20,
            "x1": 0,
            "description": "All your sushi generate +{% more Bucks!",
            "displayOrder": 43
        }),
        new SushiStationUpgradeBase(35, <SushiStationUpgradeModel>{
            "name": "Quickpay Fee",
            "baseCost": 120,
            "costScaling": 2,
            "maxLevel": 1,
            "x1": 0,
            "description": "When a sushi is created, it instantly generates { minute's worth of Bucks!",
            "displayOrder": 16
        }),
        new SushiStationUpgradeBase(36, <SushiStationUpgradeModel>{
            "name": "Wholesale Pricing",
            "baseCost": 9999,
            "costScaling": 1.15,
            "maxLevel": 1,
            "x1": 0,
            "description": "All upgrades are $% cheaper, now and forever!",
            "displayOrder": 27
        }),
        new SushiStationUpgradeBase(37, <SushiStationUpgradeModel>{
            "name": "2nd Degree Searing",
            "baseCost": 9999,
            "costScaling": 1.35,
            "maxLevel": 1,
            "x1": 0,
            "description": "Newly created Sushi generate +$ exp, instead of just +1 EXP. This is of course multiplied by all knowledge EXP multi's",
            "displayOrder": 30
        }),
        new SushiStationUpgradeBase(38, <SushiStationUpgradeModel>{
            "name": "3rd Degree Searing",
            "baseCost": 9999,
            "costScaling": 1.15,
            "maxLevel": 1,
            "x1": 0,
            "description": "Boosts all Sushi EXP gained from all sources by +{%. That includes newly created Sushi and EXP from Cold and Milktoast plates.",
            "displayOrder": 42
        }),
        new SushiStationUpgradeBase(39, <SushiStationUpgradeModel>{
            "name": "Rift Guy's Upgrade",
            "baseCost": 0,
            "costScaling": 1.1,
            "maxLevel": 1,
            "x1": 0,
            "description": "I've got my hands in everything! Minehead, farming, the rift... so yea, of course I'm in the Sushi biz too, don't be so shocked.",
            "displayOrder": 44
        }),
        new SushiStationUpgradeBase(40, <SushiStationUpgradeModel>{
            "name": "No Tax on Tips",
            "baseCost": 9999,
            "costScaling": 1.2,
            "maxLevel": 2,
            "x1": 0,
            "description": "Multiplies all Bucks earned by }x",
            "displayOrder": 41
        }),
        new SushiStationUpgradeBase(41, <SushiStationUpgradeModel>{
            "name": "Hourly Wage Meter",
            "baseCost": 9999,
            "costScaling": 1.08,
            "maxLevel": 1,
            "x1": 0,
            "description": "Adds a display to the Top Right of the Sushi Station which shows total Hourly Bucks generated by all your sushi. @ Also, +{% total Bucks generated by all sushi!",
            "displayOrder": 0
        }),
        new SushiStationUpgradeBase(42, <SushiStationUpgradeModel>{
            "name": "Movement Mittens",
            "baseCost": 1,
            "costScaling": 1.1,
            "maxLevel": 1,
            "x1": 0.3,
            "description": "Adds the MOVE button. Enabling this option lets you drag the SLOTS themselves around your Sushi Station, instead of the sushi.",
            "displayOrder": 13
        }),
        new SushiStationUpgradeBase(43, <SushiStationUpgradeModel>{
            "name": "Sushi Tier Vision",
            "baseCost": 9999,
            "costScaling": 1.2,
            "maxLevel": 2,
            "x1": 0,
            "description": "Adds a toggle button to the Top Left of the Sushi Station. Click it to show Sushi Tiers numerically, can be turned off any time. @ Also, +{% total Bucks generated by all sushi!",
            "displayOrder": 9
        }),
        new SushiStationUpgradeBase(44, <SushiStationUpgradeModel>{
            "name": "Sushi Service Bonuses",
            "baseCost": 1,
            "costScaling": 1.1,
            "maxLevel": 1,
            "x1": 0,
            "description": "Creating a new sushi type gives a new IdleOn bonus for the REST of the game! Check them out in the BONUS tap, top right corner.",
            "displayOrder": 2
        })    
]
}
