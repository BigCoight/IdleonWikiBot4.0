import { FountainMarbleRowModel } from '../model/fountainMarbleRowModel';
import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';
import { RulePriceModel } from '../model/rulePriceModel';

export class FountainMarbleRowBase { constructor(public index: number, public data: FountainMarbleRowModel) { } }



export const initFountainMarbleCosts = () => {
    return [    
        new FountainMarbleRowBase(0, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 0,
            "index": 0,
            "canMarbleize": true,
            "name": new GameText("Yellow Water"),
            "unlockedBy": 6,
            "position": "85,169",
            "currency": 2,
            "baseCost": 100000,
            "costMultiplier": 1.1,
            "bonusPerLevel": 1,
            "description": new GameText("Unlock Yellow Water. Tap the Change Water button to toggle which water the Fountain is using. Also, }x Currency Value"),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    0
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(1, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 0,
            "index": 1,
            "canMarbleize": true,
            "name": new GameText("Currency Booster I"),
            "unlockedBy": 4,
            "position": "171,145",
            "currency": 2,
            "baseCost": 1500,
            "costMultiplier": 1.2,
            "bonusPerLevel": 10,
            "description": new GameText("All currencies are worth +{% more. @ Currencies are ALL money types here at the Fountain, from coins to dollars and more!"),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    1
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(2, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 0,
            "index": 2,
            "canMarbleize": true,
            "name": new GameText("Penny Lane"),
            "unlockedBy": 9,
            "position": "390,86",
            "currency": 0,
            "baseCost": 1,
            "costMultiplier": 1.06,
            "bonusPerLevel": 1,
            "description": new GameText("Increases the value of Bronze Coins. @ All bronze coins you find have a base value of $ @   @ Your total Currency multi: @ ^ @ (Affects value of all Fountain money)"),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    2
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(3, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 0,
            "index": 3,
            "canMarbleize": true,
            "name": new GameText("Nickel and Diming"),
            "unlockedBy": 12,
            "position": "301,161",
            "currency": 1,
            "baseCost": 1,
            "costMultiplier": 1.12,
            "bonusPerLevel": 1,
            "description": new GameText("You can now find Silver Coins. @ All silver coins you find have a base value of $"),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    3
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(4, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 0,
            "index": 4,
            "canMarbleize": true,
            "name": new GameText("Dubloon Desires"),
            "unlockedBy": 8,
            "position": "229,171",
            "currency": 2,
            "baseCost": 1,
            "costMultiplier": 1.13,
            "bonusPerLevel": 1,
            "description": new GameText("You can now find Golden Coins. @ All golden coins you find have a base value of $"),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    4
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(5, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 0,
            "index": 5,
            "canMarbleize": true,
            "name": new GameText("Stackin' Silver"),
            "unlockedBy": 3,
            "position": "326,223",
            "currency": 0,
            "baseCost": 10,
            "costMultiplier": 1.1,
            "bonusPerLevel": 5,
            "description": new GameText("Silver coins are worth }x more."),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    5
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(6, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 0,
            "index": 6,
            "canMarbleize": true,
            "name": new GameText("Stackin' Gold"),
            "unlockedBy": 19,
            "position": "101,232",
            "currency": 1,
            "baseCost": 15,
            "costMultiplier": 1.1,
            "bonusPerLevel": 5,
            "description": new GameText("Golden coins are worth }x more."),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    6
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(7, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 0,
            "index": 7,
            "canMarbleize": true,
            "name": new GameText("Stackin' Dollars"),
            "unlockedBy": 6,
            "position": "24,183",
            "currency": 2,
            "baseCost": 25,
            "costMultiplier": 1.1,
            "bonusPerLevel": 5,
            "description": new GameText("Dollar Bills are worth }x more."),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    7
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(8, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 0,
            "index": 8,
            "canMarbleize": false,
            "name": new GameText("Money Back Guarantee"),
            "unlockedBy": 5,
            "position": "260,228",
            "currency": 1,
            "baseCost": 25,
            "costMultiplier": 1.15,
            "bonusPerLevel": 1,
            "description": new GameText("Currency generated while at maximum capacity aren't wasted, and instead auto collected at $% of their value."),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    8
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(9, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 0,
            "index": 9,
            "canMarbleize": true,
            "name": new GameText("Fountain Filling"),
            "unlockedBy": -1,
            "position": "457,110",
            "currency": 0,
            "baseCost": 1,
            "costMultiplier": 1.1,
            "bonusPerLevel": 2,
            "description": new GameText("Every time the fountain fills up, it creates a new coin. @ This will happen in $ @   @ From empty, it takes: @ # to fill"),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    9
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(10, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 0,
            "index": 10,
            "canMarbleize": false,
            "name": new GameText("Extra Space"),
            "unlockedBy": 2,
            "position": "328,63",
            "currency": 0,
            "baseCost": 5,
            "costMultiplier": 20,
            "bonusPerLevel": 1,
            "description": new GameText("Coins can appear in $ different areas on the ground. @ This means your current max coin capacity is # coins"),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    10
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(11, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 0,
            "index": 11,
            "canMarbleize": false,
            "name": new GameText("Taller Stacks"),
            "unlockedBy": 3,
            "position": "267,104",
            "currency": 1,
            "baseCost": 25,
            "costMultiplier": 4,
            "bonusPerLevel": 1,
            "description": new GameText("Each area can stack up to $ coins, this upgrade increases it by +{. @ This means your current max coin capacity is # coins"),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    11
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(12, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 0,
            "index": 12,
            "canMarbleize": true,
            "name": new GameText("Water Bender"),
            "unlockedBy": 2,
            "position": "364,147",
            "currency": 0,
            "baseCost": 10,
            "costMultiplier": 1.3,
            "bonusPerLevel": 10,
            "description": new GameText("The fountain fills up $x faster while you are actively standing in this cavern specifically. @"),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    12
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(13, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 0,
            "index": 13,
            "canMarbleize": true,
            "name": new GameText("Monumental Boost"),
            "unlockedBy": 18,
            "position": "698,225",
            "currency": 2,
            "baseCost": 250,
            "costMultiplier": 2.5,
            "bonusPerLevel": 1,
            "description": new GameText("All Bravery Monument bonuses are }x larger."),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    13
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(14, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 0,
            "index": 14,
            "canMarbleize": true,
            "name": new GameText("Cosmological Boost"),
            "unlockedBy": 9,
            "position": "520,83",
            "currency": 0,
            "baseCost": 5,
            "costMultiplier": 1.15,
            "bonusPerLevel": 1,
            "description": new GameText("Cosmo the Villager gains }x more EXP than normal."),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    14
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(15, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 0,
            "index": 15,
            "canMarbleize": true,
            "name": new GameText("Golden Bucket Boost"),
            "unlockedBy": 16,
            "position": "644,78",
            "currency": 1,
            "baseCost": 25,
            "costMultiplier": 1.1,
            "bonusPerLevel": 5,
            "description": new GameText("Your 1st bucket at The Well cavern is golden. Golden buckets have }x fill rate."),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    15
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(16, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 0,
            "index": 16,
            "canMarbleize": true,
            "name": new GameText("Class EXP Boost"),
            "unlockedBy": 14,
            "position": "581,64",
            "currency": 0,
            "baseCost": 50,
            "costMultiplier": 1.12,
            "bonusPerLevel": 1,
            "description": new GameText("Boosts Class EXP gain by }x"),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    16
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(17, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 0,
            "index": 17,
            "canMarbleize": true,
            "name": new GameText("Treasure Boost"),
            "unlockedBy": 15,
            "position": "709,112",
            "currency": 1,
            "baseCost": 100,
            "costMultiplier": 1.2,
            "bonusPerLevel": 3,
            "description": new GameText("All Sailing Chests you open contain }x more Treasure to upgrade your Boats with!"),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    17
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(18, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 0,
            "index": 18,
            "canMarbleize": true,
            "name": new GameText("Orion Boost"),
            "unlockedBy": 17,
            "position": "670,167",
            "currency": 2,
            "baseCost": 150,
            "costMultiplier": 1.12,
            "bonusPerLevel": 5,
            "description": new GameText("Permanently boost Feather Generation rate at Orion the Horned Owl by }x"),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    18
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(19, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 0,
            "index": 19,
            "canMarbleize": true,
            "name": new GameText("Mythril Transience"),
            "unlockedBy": 4,
            "position": "159,205",
            "currency": 2,
            "baseCost": 800,
            "costMultiplier": 1.2,
            "bonusPerLevel": 1,
            "description": new GameText("Bronze, silver, and gold coins are worth +{% more per POW 10 Mythril you have, over at The Well cavern. @ Total Bonus:$x"),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    19
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(20, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 1,
            "index": 0,
            "canMarbleize": true,
            "name": new GameText("Green Water"),
            "unlockedBy": 1,
            "position": "104,239",
            "currency": 5,
            "baseCost": 1000000,
            "costMultiplier": 1.1,
            "bonusPerLevel": 2,
            "description": new GameText("Unlock Green Water. Also, }x Currency Value."),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    0
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(21, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 20,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 1,
            "index": 1,
            "canMarbleize": true,
            "name": new GameText("Currency Booster II"),
            "unlockedBy": 4,
            "position": "166,218",
            "currency": 5,
            "baseCost": 10000,
            "costMultiplier": 1.2,
            "bonusPerLevel": 20,
            "description": new GameText("All currencies are worth +{% more."),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    1
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(22, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 1,
            "index": 2,
            "canMarbleize": true,
            "name": new GameText("Dolla Dolla Bills"),
            "unlockedBy": 10,
            "position": "404,145",
            "currency": 3,
            "baseCost": 1,
            "costMultiplier": 1.13,
            "bonusPerLevel": 1,
            "description": new GameText("You can now find Dollar Bills. @ All dollar bills you find have a base value of $"),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    2
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(23, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 1,
            "index": 3,
            "canMarbleize": true,
            "name": new GameText("Credit Swisse"),
            "unlockedBy": 12,
            "position": "328,140",
            "currency": 4,
            "baseCost": 1,
            "costMultiplier": 1.14,
            "bonusPerLevel": 1,
            "description": new GameText("You can now find Credit Bills. @ All credit bills you find have a base value of $"),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    3
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(24, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 1,
            "index": 4,
            "canMarbleize": true,
            "name": new GameText("In Gov We Trust"),
            "unlockedBy": 9,
            "position": "190,160",
            "currency": 5,
            "baseCost": 1,
            "costMultiplier": 1.15,
            "bonusPerLevel": 1,
            "description": new GameText("You can now find Treasury Bills. @ All treasury bills you find have a base value of $"),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    4
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(25, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 1,
            "index": 5,
            "canMarbleize": true,
            "name": new GameText("Stackin' Creds"),
            "unlockedBy": 3,
            "position": "300,80",
            "currency": 3,
            "baseCost": 50,
            "costMultiplier": 1.1,
            "bonusPerLevel": 5,
            "description": new GameText("Credit bills are worth }x more."),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    5
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(26, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 1,
            "index": 6,
            "canMarbleize": true,
            "name": new GameText("Stackin' T-Bills"),
            "unlockedBy": 4,
            "position": "134,146",
            "currency": 4,
            "baseCost": 100,
            "costMultiplier": 1.1,
            "bonusPerLevel": 5,
            "description": new GameText("Treasury bills are worth }x more."),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    6
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(27, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 1,
            "index": 7,
            "canMarbleize": true,
            "name": new GameText("Stackin' Monayy"),
            "unlockedBy": 0,
            "position": "41,227",
            "currency": 5,
            "baseCost": 250,
            "costMultiplier": 1.1,
            "bonusPerLevel": 1,
            "description": new GameText("Moolah Stacks are worth }x more."),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    7
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(28, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 1,
            "index": 8,
            "canMarbleize": false,
            "name": new GameText("Royal Stacks"),
            "unlockedBy": 5,
            "position": "238,97",
            "currency": 3,
            "baseCost": 100,
            "costMultiplier": 1.15,
            "bonusPerLevel": 1,
            "description": new GameText("There's a 1 in $ chance for a currency stack to become 'royal' when the fountain fills. @ All coins in a royal stack are worth more."),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    8
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(29, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 1,
            "index": 9,
            "canMarbleize": true,
            "name": new GameText("Regal Riches"),
            "unlockedBy": 8,
            "position": "249,153",
            "currency": 4,
            "baseCost": 250,
            "costMultiplier": 1.25,
            "bonusPerLevel": 10,
            "description": new GameText("Royal stacks are worth $x more, to be specific."),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    9
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(30, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 1,
            "index": 10,
            "canMarbleize": false,
            "name": new GameText("Marble Filling"),
            "unlockedBy": -1,
            "position": "463,113",
            "currency": 2,
            "baseCost": 50000,
            "costMultiplier": 1.1,
            "bonusPerLevel": 5,
            "description": new GameText("Adds a new fountain bar, which when filled creates $ marble. @ Spend these on upgrades to multiply their bonuses via Marbleization."),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    10
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(31, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 1,
            "index": 11,
            "canMarbleize": true,
            "name": new GameText("Greatest Desire"),
            "unlockedBy": 9,
            "position": "274,210",
            "currency": 4,
            "baseCost": 500,
            "costMultiplier": 1.15,
            "bonusPerLevel": 5,
            "description": new GameText("You can now click and HOLD on a currency at the top of the screen to DESIRE it, making them worth }x more when collected."),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    11
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(32, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 1,
            "index": 12,
            "canMarbleize": true,
            "name": new GameText("Turn and Push"),
            "unlockedBy": 2,
            "position": "374,85",
            "currency": 3,
            "baseCost": 250,
            "costMultiplier": 1.15,
            "bonusPerLevel": 10,
            "description": new GameText("You can now click a currency at the top to IGNORE it, so it's never created. Click again to undo this at any time. @ Also, +{% all currency"),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    12
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(33, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 1,
            "index": 13,
            "canMarbleize": true,
            "name": new GameText("Judicial Boost"),
            "unlockedBy": 18,
            "position": "653,64",
            "currency": 5,
            "baseCost": 5000,
            "costMultiplier": 2.5,
            "bonusPerLevel": 1,
            "description": new GameText("All Justice Monument bonuses are }x larger."),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    13
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(34, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 1,
            "index": 14,
            "canMarbleize": true,
            "name": new GameText("Skim Reading"),
            "unlockedBy": 10,
            "position": "524,98",
            "currency": 3,
            "baseCost": 25,
            "costMultiplier": 1.2,
            "bonusPerLevel": 3,
            "description": new GameText("Boost the Study Rate for Bolaia the Villager by }x"),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    14
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(35, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 1,
            "index": 15,
            "canMarbleize": true,
            "name": new GameText("Fine Tuning"),
            "unlockedBy": 16,
            "position": "642,139",
            "currency": 4,
            "baseCost": 250,
            "costMultiplier": 1.15,
            "bonusPerLevel": 2,
            "description": new GameText("All your Harp Strings gain }x more exp than normal"),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    15
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(36, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 1,
            "index": 16,
            "canMarbleize": true,
            "name": new GameText("Swingy O' Sword"),
            "unlockedBy": 14,
            "position": "582,117",
            "currency": 3,
            "baseCost": 100,
            "costMultiplier": 1.13,
            "bonusPerLevel": 1,
            "description": new GameText("Boosts Damage for all characters by }x"),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    16
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(37, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 1,
            "index": 17,
            "canMarbleize": true,
            "name": new GameText("Summoneer"),
            "unlockedBy": 15,
            "position": "702,149",
            "currency": 4,
            "baseCost": 500,
            "costMultiplier": 1.15,
            "bonusPerLevel": 3,
            "description": new GameText("All Summoning Essence generation is }x greater than before"),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    17
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(38, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 1,
            "index": 18,
            "canMarbleize": true,
            "name": new GameText("Better Poppy"),
            "unlockedBy": 17,
            "position": "711,92",
            "currency": 5,
            "baseCost": 1500,
            "costMultiplier": 1.1,
            "bonusPerLevel": 5,
            "description": new GameText("Permanently boost Fish Generation rate at Poppy the Kangaroo Mouse by }x"),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    18
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(39, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 1,
            "index": 19,
            "canMarbleize": true,
            "name": new GameText("Sharp Surrogate"),
            "unlockedBy": 6,
            "position": "79,157",
            "currency": 5,
            "baseCost": 10000,
            "costMultiplier": 1.2,
            "bonusPerLevel": 1,
            "description": new GameText("Dollar, Credit, and Treasury bills are worth +{% more per POW 10 Sharp Notes you have, over at The Harp cavern. @ Total Bonus:$x"),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    19
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(40, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 2,
            "index": 0,
            "canMarbleize": true,
            "name": new GameText("Red Water"),
            "unlockedBy": 6,
            "position": "53,142",
            "currency": 8,
            "baseCost": 1000000000,
            "costMultiplier": 1.5,
            "bonusPerLevel": 3,
            "description": new GameText("Unlock Red Water... well, it will in the future. Also, }x Currency Value, at least THAT'S here in the present!"),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    0
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(41, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 30,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 2,
            "index": 1,
            "canMarbleize": true,
            "name": new GameText("Currency Booster III"),
            "unlockedBy": 5,
            "position": "154,209",
            "currency": 6,
            "baseCost": 10000000,
            "costMultiplier": 1.7,
            "bonusPerLevel": 30,
            "description": new GameText("All currencies are worth +{% more."),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    1
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(42, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 2,
            "index": 2,
            "canMarbleize": true,
            "name": new GameText("Moolahleluja"),
            "unlockedBy": 12,
            "position": "390,151",
            "currency": 6,
            "baseCost": 5000,
            "costMultiplier": 1.4,
            "bonusPerLevel": 1,
            "description": new GameText("You can now find Moolah Stacks. @ All moolah stacks you find have a base value of $, but only get 鉢(Total Currency Multi) which is: @ ^"),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    2
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(43, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 2,
            "index": 3,
            "canMarbleize": true,
            "name": new GameText("Shillin Grillin"),
            "unlockedBy": 8,
            "position": "275,209",
            "currency": 7,
            "baseCost": 20000,
            "costMultiplier": 1.6,
            "bonusPerLevel": 1,
            "description": new GameText("You can now find Shilling Stacks. @ All shilling stacks you find have a base value of $, but only get 鉢(Total Currency Multi) which is: @ ^"),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    3
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(44, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 2,
            "index": 4,
            "canMarbleize": true,
            "name": new GameText("Rob Greane"),
            "unlockedBy": 1,
            "position": "95,230",
            "currency": 8,
            "baseCost": 100000,
            "costMultiplier": 1.8,
            "bonusPerLevel": 1,
            "description": new GameText("You can now find Greane Stacks. @ All greane stacks you find have a base value of $, but only get 鉢(Total Currency Multi) which is: @ ^"),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    4
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(45, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 2,
            "index": 5,
            "canMarbleize": true,
            "name": new GameText("Stackin' Shillin"),
            "unlockedBy": 3,
            "position": "217,225",
            "currency": 6,
            "baseCost": 50000,
            "costMultiplier": 1.3,
            "bonusPerLevel": 1,
            "description": new GameText("Shilling Stacks are worth }x more."),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    5
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(46, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 2,
            "index": 6,
            "canMarbleize": true,
            "name": new GameText("Stackin' Gbacks"),
            "unlockedBy": 4,
            "position": "33,199",
            "currency": 7,
            "baseCost": 200000,
            "costMultiplier": 1.5,
            "bonusPerLevel": 1,
            "description": new GameText("Greane Stacks are worth }x more."),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    6
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(47, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 2,
            "index": 7,
            "canMarbleize": true,
            "name": new GameText("Stackin' Funds"),
            "unlockedBy": 19,
            "position": "121,142",
            "currency": 8,
            "baseCost": 1000000,
            "costMultiplier": 1.7,
            "bonusPerLevel": 1,
            "description": new GameText("Oldmoney Stacks are worth }x more."),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    7
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(48, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 2,
            "index": 8,
            "canMarbleize": true,
            "name": new GameText("Luck fo' REAL"),
            "unlockedBy": 2,
            "position": "333,181",
            "currency": 6,
            "baseCost": 10000,
            "costMultiplier": 1.5,
            "bonusPerLevel": 1,
            "description": new GameText("All currencies collected have a 1 in $ of being LUCKY, multiplying the value of that currency type forever! @ Each additional one is 4x rarer"),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    8
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(49, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 2,
            "index": 9,
            "canMarbleize": true,
            "name": new GameText("Skilluck"),
            "unlockedBy": 11,
            "position": "364,64",
            "currency": 8,
            "baseCost": 350000,
            "costMultiplier": 1.9,
            "bonusPerLevel": 1,
            "description": new GameText("Boosts bonus of each LUCKY coin to +$%. @ Also, you can see how many LUCKY coins of each type you have from the number of dots above them."),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    9
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(50, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 2,
            "index": 10,
            "canMarbleize": true,
            "name": new GameText("Lucky Ducky"),
            "unlockedBy": 11,
            "position": "247,127",
            "currency": 8,
            "baseCost": 100000,
            "costMultiplier": 1.7,
            "bonusPerLevel": 1,
            "description": new GameText("Boost Rubber Ducky chance and LUCKY coin chance by +{%"),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    10
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(51, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 2,
            "index": 11,
            "canMarbleize": true,
            "name": new GameText("Ducktactular"),
            "unlockedBy": 8,
            "position": "309,106",
            "currency": 7,
            "baseCost": 10000,
            "costMultiplier": 1.5,
            "bonusPerLevel": 1,
            "description": new GameText("Your Rubber Duckies each boost the value of all coins you find by }x. @ Total Ducky Bonus: $x"),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    11
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(52, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 2,
            "index": 12,
            "canMarbleize": true,
            "name": new GameText("Rubber Ducky"),
            "unlockedBy": -1,
            "position": "447,117",
            "currency": 5,
            "baseCost": 10000000,
            "costMultiplier": 10,
            "bonusPerLevel": 5,
            "description": new GameText("Adds a new fountain bar, which when filled has a 1 in $ chance of giving +1 Rubber Ducky stack."),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    12
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(53, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 2,
            "index": 13,
            "canMarbleize": true,
            "name": new GameText("Wisdom Boost"),
            "unlockedBy": 18,
            "position": "640,136",
            "currency": 7,
            "baseCost": 10000,
            "costMultiplier": 50,
            "bonusPerLevel": 1,
            "description": new GameText("All Wisdom Monument bonuses are }x larger."),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    13
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(54, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 2,
            "index": 14,
            "canMarbleize": true,
            "name": new GameText("Minaus Costs"),
            "unlockedBy": 12,
            "position": "505,82",
            "currency": 6,
            "baseCost": 15000,
            "costMultiplier": 8.5,
            "bonusPerLevel": 1,
            "description": new GameText("Minau the Villager's upgrades all are }x cheaper than before"),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    14
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(55, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 2,
            "index": 15,
            "canMarbleize": true,
            "name": new GameText("Enchanterest"),
            "unlockedBy": 17,
            "position": "685,74",
            "currency": 7,
            "baseCost": 25000,
            "costMultiplier": 4,
            "bonusPerLevel": 1,
            "description": new GameText("Your Enchant chance over at The Jar cavern is }x larger than before"),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    15
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(56, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 2,
            "index": 16,
            "canMarbleize": true,
            "name": new GameText("Pen N Paper"),
            "unlockedBy": 14,
            "position": "565,94",
            "currency": 6,
            "baseCost": 50000,
            "costMultiplier": 20,
            "bonusPerLevel": 1,
            "description": new GameText("Boosts Research EXP gain by }x"),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    16
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(57, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 2,
            "index": 17,
            "canMarbleize": true,
            "name": new GameText("Cook Maxxing"),
            "unlockedBy": 16,
            "position": "623,61",
            "currency": 8,
            "baseCost": 100000,
            "costMultiplier": 6.2,
            "bonusPerLevel": 1,
            "description": new GameText("Boosts Cooking Mastery EXP gain by }x. Note that Cooking Mastery is unlocked at Rift 61."),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    17
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(58, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 2,
            "index": 18,
            "canMarbleize": true,
            "name": new GameText("Bubba Forever"),
            "unlockedBy": 15,
            "position": "706,133",
            "currency": 7,
            "baseCost": 250000,
            "costMultiplier": 5.4,
            "bonusPerLevel": 2,
            "description": new GameText("Permanently boost Meat Slice Production rate at Bubba the Seal by }x"),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    18
                ],
                "input": "L"
            }
        }),
        new FountainMarbleRowBase(59, <FountainMarbleRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "group": 2,
            "index": 19,
            "canMarbleize": true,
            "name": new GameText("Rupie Monie"),
            "unlockedBy": 1,
            "position": "185,149",
            "currency": 7,
            "baseCost": 1000000,
            "costMultiplier": 2.5,
            "bonusPerLevel": 1,
            "description": new GameText("Moolah, Shilling, and Greane stacks are worth +{% more per POW 10 basic Red Rupie you have, over at The Jar cavern."),
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    19
                ],
                "input": "L"
            }
        })    
]
}
