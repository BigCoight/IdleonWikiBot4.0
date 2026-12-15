import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';
import { OreMunchFoodRowModel } from '../model/oreMunchFoodRowModel';
import { RulePriceModel } from '../model/rulePriceModel';

export class OreMunchFoodRowBase { constructor(public index: number, public data: OreMunchFoodRowModel) { } }



export const initOreMunchFoods = () => {
    return [    
        new OreMunchFoodRowBase(0, <OreMunchFoodRowModel>{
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
            "muncher": 0,
            "food": 0,
            "name": new GameText("Sparkie Bites"),
            "baseCost": 100,
            "costGrowth": 1.15,
            "bonusPerLevel": 5,
            "effect": new GameText("Multiplies your Mining EXP Gain by }x"),
            "cost": {
                "fact": "ore_munch_rules",
                "rule": "CostQTY",
                "arguments": [
                    0,
                    0
                ],
                "input": "L"
            },
            "rank": 0,
            "costItem": "Ore1"
        }),
        new OreMunchFoodRowBase(1, <OreMunchFoodRowModel>{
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
            "muncher": 0,
            "food": 1,
            "name": new GameText("Sizzling Sparkie Skewers"),
            "baseCost": 500,
            "costGrowth": 1.15,
            "bonusPerLevel": 1,
            "effect": new GameText("All Ore Munchers gain $ EXP per AFK Hour claimed!"),
            "cost": {
                "fact": "ore_munch_rules",
                "rule": "CostQTY",
                "arguments": [
                    0,
                    1
                ],
                "input": "L"
            },
            "rank": 0,
            "costItem": "Ore1"
        }),
        new OreMunchFoodRowBase(2, <OreMunchFoodRowModel>{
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
            "muncher": 0,
            "food": 2,
            "name": new GameText("Sparkie Roast with Gravy"),
            "baseCost": 2500,
            "costGrowth": 1.17,
            "bonusPerLevel": 5,
            "effect": new GameText("Boosts your Artifact Find Chance in Sailing by }x"),
            "cost": {
                "fact": "ore_munch_rules",
                "rule": "CostQTY",
                "arguments": [
                    0,
                    2
                ],
                "input": "L"
            },
            "rank": 5,
            "costItem": "Ore1"
        }),
        new OreMunchFoodRowBase(3, <OreMunchFoodRowModel>{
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
            "muncher": 0,
            "food": 3,
            "name": new GameText("Smoked Flintil Rib Platter"),
            "baseCost": 1000,
            "costGrowth": 1.1,
            "bonusPerLevel": 3,
            "effect": new GameText("Increases your Equinox Bar Fill Rate in World 3 by +{%"),
            "cost": {
                "fact": "ore_munch_rules",
                "rule": "CostQTY",
                "arguments": [
                    0,
                    3
                ],
                "input": "L"
            },
            "rank": 15,
            "costItem": "Ore2"
        }),
        new OreMunchFoodRowBase(4, <OreMunchFoodRowModel>{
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
            "muncher": 0,
            "food": 4,
            "name": new GameText("Flintil Brisket with Gravy"),
            "baseCost": 5000,
            "costGrowth": 1.12,
            "bonusPerLevel": 10,
            "effect": new GameText("Multiplies your Bit Gain in Gaming by }x"),
            "cost": {
                "fact": "ore_munch_rules",
                "rule": "CostQTY",
                "arguments": [
                    0,
                    4
                ],
                "input": "L"
            },
            "rank": 25,
            "costItem": "Ore2"
        }),
        new OreMunchFoodRowBase(5, <OreMunchFoodRowModel>{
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
            "muncher": 1,
            "food": 0,
            "name": new GameText("Lunarite Cheese Chunks"),
            "baseCost": 100,
            "costGrowth": 1.15,
            "bonusPerLevel": 10,
            "effect": new GameText("Boosts your total Mining Efficiency by }x"),
            "cost": {
                "fact": "ore_munch_rules",
                "rule": "CostQTY",
                "arguments": [
                    1,
                    0
                ],
                "input": "L"
            },
            "rank": 0,
            "costItem": "Ore3"
        }),
        new OreMunchFoodRowBase(6, <OreMunchFoodRowModel>{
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
            "muncher": 1,
            "food": 1,
            "name": new GameText("Toasted Lunarite Dumplings"),
            "baseCost": 500,
            "costGrowth": 41.2,
            "bonusPerLevel": 1,
            "effect": new GameText("Each Ore Muncher Rank reduces their Feed Cost by +$%"),
            "cost": {
                "fact": "ore_munch_rules",
                "rule": "CostQTY",
                "arguments": [
                    1,
                    1
                ],
                "input": "L"
            },
            "rank": 0,
            "costItem": "Ore3"
        }),
        new OreMunchFoodRowBase(7, <OreMunchFoodRowModel>{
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
            "muncher": 1,
            "food": 2,
            "name": new GameText("Lunarite Pizza with Extra Zs"),
            "baseCost": 2500,
            "costGrowth": 1.12,
            "bonusPerLevel": 10,
            "effect": new GameText("Boosts your total Spelunking POW by }x"),
            "cost": {
                "fact": "ore_munch_rules",
                "rule": "CostQTY",
                "arguments": [
                    1,
                    2
                ],
                "input": "L"
            },
            "rank": 5,
            "costItem": "Ore3"
        }),
        new OreMunchFoodRowBase(8, <OreMunchFoodRowModel>{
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
            "muncher": 1,
            "food": 3,
            "name": new GameText("Buttery Celestium Croissants"),
            "baseCost": 1000,
            "costGrowth": 1.18,
            "bonusPerLevel": 5,
            "effect": new GameText("Boosts your Research EXP Gain by +{%"),
            "cost": {
                "fact": "ore_munch_rules",
                "rule": "CostQTY",
                "arguments": [
                    1,
                    3
                ],
                "input": "L"
            },
            "rank": 15,
            "costItem": "Ore4"
        }),
        new OreMunchFoodRowBase(9, <OreMunchFoodRowModel>{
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
            "muncher": 1,
            "food": 4,
            "name": new GameText("Celestium Breakfast Buffet"),
            "baseCost": 5000,
            "costGrowth": 1.14,
            "bonusPerLevel": 20,
            "effect": new GameText("Boosts currency gain for DB, WW, and AC Masterclasses by }x"),
            "cost": {
                "fact": "ore_munch_rules",
                "rule": "CostQTY",
                "arguments": [
                    1,
                    4
                ],
                "input": "L"
            },
            "rank": 25,
            "costItem": "Ore4"
        }),
        new OreMunchFoodRowBase(10, <OreMunchFoodRowModel>{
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
            "muncher": 2,
            "food": 0,
            "name": new GameText("Faberge Eggwhites"),
            "baseCost": 100,
            "costGrowth": 1.15,
            "bonusPerLevel": 10,
            "effect": new GameText("Multiplies your Mining EXP Gain by }x"),
            "cost": {
                "fact": "ore_munch_rules",
                "rule": "CostQTY",
                "arguments": [
                    2,
                    0
                ],
                "input": "L"
            },
            "rank": 0,
            "costItem": "Ore5"
        }),
        new OreMunchFoodRowBase(11, <OreMunchFoodRowModel>{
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
            "muncher": 2,
            "food": 1,
            "name": new GameText("Deviled Faberge Eggs"),
            "baseCost": 500,
            "costGrowth": 1.15,
            "bonusPerLevel": 2,
            "effect": new GameText("Boosts the EXP Gain for all Ore Munchers by +{%"),
            "cost": {
                "fact": "ore_munch_rules",
                "rule": "CostQTY",
                "arguments": [
                    2,
                    1
                ],
                "input": "L"
            },
            "rank": 0,
            "costItem": "Ore5"
        }),
        new OreMunchFoodRowBase(12, <OreMunchFoodRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 25,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "muncher": 2,
            "food": 2,
            "name": new GameText("Faberge Omelet with Hash Greys"),
            "baseCost": 2500,
            "costGrowth": 1.13,
            "bonusPerLevel": 25,
            "effect": new GameText("Boosts Ninja Stealth in Sneaking by }x"),
            "cost": {
                "fact": "ore_munch_rules",
                "rule": "CostQTY",
                "arguments": [
                    2,
                    2
                ],
                "input": "L"
            },
            "rank": 5,
            "costItem": "Ore5"
        }),
        new OreMunchFoodRowBase(13, <OreMunchFoodRowModel>{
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
            "muncher": 2,
            "food": 3,
            "name": new GameText("Extra-Rare Vampirium Steak Platter"),
            "baseCost": 1000,
            "costGrowth": 1.18,
            "bonusPerLevel": 10,
            "effect": new GameText("Boosts Cooking Mastery EXP Gain in Cooking by }x"),
            "cost": {
                "fact": "ore_munch_rules",
                "rule": "CostQTY",
                "arguments": [
                    2,
                    3
                ],
                "input": "L"
            },
            "rank": 15,
            "costItem": "Ore6"
        }),
        new OreMunchFoodRowBase(14, <OreMunchFoodRowModel>{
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
            "muncher": 2,
            "food": 4,
            "name": new GameText("Vampirium Prime Rib with Blood Sauce on the Side"),
            "baseCost": 5000,
            "costGrowth": 1.16,
            "bonusPerLevel": 5,
            "effect": new GameText("Boosts Minehead Currency Gain in Research by }x"),
            "cost": {
                "fact": "ore_munch_rules",
                "rule": "CostQTY",
                "arguments": [
                    2,
                    4
                ],
                "input": "L"
            },
            "rank": 25,
            "costItem": "Ore6"
        }),
        new OreMunchFoodRowBase(15, <OreMunchFoodRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 15,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "muncher": 3,
            "food": 0,
            "name": new GameText("Glausse Cookie Clusters"),
            "baseCost": 100,
            "costGrowth": 1.15,
            "bonusPerLevel": 15,
            "effect": new GameText("Boosts your total Mining Efficiency by }x"),
            "cost": {
                "fact": "ore_munch_rules",
                "rule": "CostQTY",
                "arguments": [
                    3,
                    0
                ],
                "input": "L"
            },
            "rank": 0,
            "costItem": "Ore7"
        }),
        new OreMunchFoodRowBase(16, <OreMunchFoodRowModel>{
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
            "muncher": 3,
            "food": 1,
            "name": new GameText("Glazed Glausse Donuts"),
            "baseCost": 500,
            "costGrowth": 1.2,
            "bonusPerLevel": 2,
            "effect": new GameText("Reduces the Feed Cost of all Ore Munchers by }x"),
            "cost": {
                "fact": "ore_munch_rules",
                "rule": "CostQTY",
                "arguments": [
                    3,
                    1
                ],
                "input": "L"
            },
            "rank": 0,
            "costItem": "Ore7"
        }),
        new OreMunchFoodRowBase(17, <OreMunchFoodRowModel>{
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
            "muncher": 3,
            "food": 2,
            "name": new GameText("Glausse Pancakes with Maple Syrup"),
            "baseCost": 2500,
            "costGrowth": 1.16,
            "bonusPerLevel": 5,
            "effect": new GameText("Boosts Sushi Bucks Gain in Research by }x"),
            "cost": {
                "fact": "ore_munch_rules",
                "rule": "CostQTY",
                "arguments": [
                    3,
                    2
                ],
                "input": "L"
            },
            "rank": 5,
            "costItem": "Ore7"
        }),
        new OreMunchFoodRowBase(18, <OreMunchFoodRowModel>{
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
            "muncher": 3,
            "food": 3,
            "name": new GameText("Garf-Style Evermere Lasagna"),
            "baseCost": 1000,
            "costGrowth": 1.13,
            "bonusPerLevel": 10,
            "effect": new GameText("Boosts all Essence Gain in Summoning by }x"),
            "cost": {
                "fact": "ore_munch_rules",
                "rule": "CostQTY",
                "arguments": [
                    3,
                    3
                ],
                "input": "L"
            },
            "rank": 15,
            "costItem": "Ore8"
        }),
        new OreMunchFoodRowBase(19, <OreMunchFoodRowModel>{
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
            "muncher": 3,
            "food": 4,
            "name": new GameText("Evermere Pasta Buffet with Garlic Bread"),
            "baseCost": 5000,
            "costGrowth": 1.5,
            "bonusPerLevel": 1,
            "effect": new GameText("Boosts Hour Lumi Gains in the Menagerie by }x"),
            "cost": {
                "fact": "ore_munch_rules",
                "rule": "CostQTY",
                "arguments": [
                    3,
                    4
                ],
                "input": "L"
            },
            "rank": 25,
            "costItem": "Ore8"
        }),
        new OreMunchFoodRowBase(20, <OreMunchFoodRowModel>{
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
            "muncher": 4,
            "food": 0,
            "name": new GameText("Molt Nuggets"),
            "baseCost": 100,
            "costGrowth": 1.15,
            "bonusPerLevel": 20,
            "effect": new GameText("Multiplies your Mining EXP Gain by }x"),
            "cost": {
                "fact": "ore_munch_rules",
                "rule": "CostQTY",
                "arguments": [
                    4,
                    0
                ],
                "input": "L"
            },
            "rank": 0,
            "costItem": "Ore9"
        }),
        new OreMunchFoodRowBase(21, <OreMunchFoodRowModel>{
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
            "muncher": 4,
            "food": 1,
            "name": new GameText("Extra Spicy Molt Wings"),
            "baseCost": 500,
            "costGrowth": 1.15,
            "bonusPerLevel": 5,
            "effect": new GameText("Boosts the EXP Gain for all Ore Munchers by +{%"),
            "cost": {
                "fact": "ore_munch_rules",
                "rule": "CostQTY",
                "arguments": [
                    4,
                    1
                ],
                "input": "L"
            },
            "rank": 0,
            "costItem": "Ore9"
        }),
        new OreMunchFoodRowBase(22, <OreMunchFoodRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 15,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "muncher": 4,
            "food": 2,
            "name": new GameText("Molt Melt with Grilled Onions"),
            "baseCost": 2500,
            "costGrowth": 1.08,
            "bonusPerLevel": 15,
            "effect": new GameText("Boosts Orion, Poppy, and Bubba currency gains by }x"),
            "cost": {
                "fact": "ore_munch_rules",
                "rule": "CostQTY",
                "arguments": [
                    4,
                    2
                ],
                "input": "L"
            },
            "rank": 5,
            "costItem": "Ore9"
        }),
        new OreMunchFoodRowBase(23, <OreMunchFoodRowModel>{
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
            "muncher": 4,
            "food": 3,
            "name": new GameText("Triple Layer Bauble Cake"),
            "baseCost": 1000,
            "costGrowth": 1.14,
            "bonusPerLevel": 5,
            "effect": new GameText("Boosts Jelly Operator Bloodcell gain in Research by }x"),
            "cost": {
                "fact": "ore_munch_rules",
                "rule": "CostQTY",
                "arguments": [
                    4,
                    3
                ],
                "input": "L"
            },
            "rank": 15,
            "costItem": "Ore10"
        }),
        new OreMunchFoodRowBase(24, <OreMunchFoodRowModel>{
            "bonusCurve": undefined,
            "muncher": 4,
            "food": 4,
            "name": new GameText("Bauble Brownie Sundae with Sprinkles"),
            "baseCost": 5000,
            "costGrowth": 1.15,
            "bonusPerLevel": 0,
            "effect": new GameText("Munch munch munch... hmmm?"),
            "cost": undefined,
            "rank": undefined,
            "costItem": undefined
        }),
        new OreMunchFoodRowBase(25, <OreMunchFoodRowModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 25,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "muncher": 5,
            "food": 0,
            "name": new GameText("Gemerald Gummies"),
            "baseCost": 100,
            "costGrowth": 1.15,
            "bonusPerLevel": 25,
            "effect": new GameText("Boosts your total Mining Efficiency by }x"),
            "cost": {
                "fact": "ore_munch_rules",
                "rule": "CostQTY",
                "arguments": [
                    5,
                    0
                ],
                "input": "L"
            },
            "rank": 0,
            "costItem": "Ore11"
        }),
        new OreMunchFoodRowBase(26, <OreMunchFoodRowModel>{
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
            "muncher": 5,
            "food": 1,
            "name": new GameText("Crispy Gemerald Spring Rolls"),
            "baseCost": 500,
            "costGrowth": 1.2,
            "bonusPerLevel": 5,
            "effect": new GameText("Reduces the Feed Cost of all Ore Munchers by }x"),
            "cost": {
                "fact": "ore_munch_rules",
                "rule": "CostQTY",
                "arguments": [
                    5,
                    1
                ],
                "input": "L"
            },
            "rank": 0,
            "costItem": "Ore11"
        }),
        new OreMunchFoodRowBase(27, <OreMunchFoodRowModel>{
            "bonusCurve": undefined,
            "muncher": 5,
            "food": 2,
            "name": new GameText("Gemerald Pesto Pasta with Chicken"),
            "baseCost": 2500,
            "costGrowth": 1.15,
            "bonusPerLevel": 0,
            "effect": new GameText("Munch munch munch... hmmm?"),
            "cost": undefined,
            "rank": undefined,
            "costItem": undefined
        }),
        new OreMunchFoodRowBase(28, <OreMunchFoodRowModel>{
            "bonusCurve": undefined,
            "muncher": 5,
            "food": 3,
            "name": new GameText("Honey Glazed Topazium Ham"),
            "baseCost": 1000,
            "costGrowth": 1.15,
            "bonusPerLevel": 0,
            "effect": new GameText("Munch munch munch... hmmm?"),
            "cost": undefined,
            "rank": undefined,
            "costItem": undefined
        }),
        new OreMunchFoodRowBase(29, <OreMunchFoodRowModel>{
            "bonusCurve": undefined,
            "muncher": 5,
            "food": 4,
            "name": new GameText("Topazium Roast with 24 Carat Gold Shavings"),
            "baseCost": 5000,
            "costGrowth": 1.15,
            "bonusPerLevel": 0,
            "effect": new GameText("Munch munch munch... hmmm?"),
            "cost": undefined,
            "rank": undefined,
            "costItem": undefined
        }),
        new OreMunchFoodRowBase(30, <OreMunchFoodRowModel>{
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
            "muncher": 6,
            "food": 0,
            "name": new GameText("Quartz Crackers"),
            "baseCost": 100,
            "costGrowth": 1.15,
            "bonusPerLevel": 30,
            "effect": new GameText("Boosts your total Mining Efficiency by }x"),
            "cost": {
                "fact": "ore_munch_rules",
                "rule": "CostQTY",
                "arguments": [
                    6,
                    0
                ],
                "input": "L"
            },
            "rank": 0,
            "costItem": "Ore13"
        }),
        new OreMunchFoodRowBase(31, <OreMunchFoodRowModel>{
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
            "muncher": 6,
            "food": 1,
            "name": new GameText("Sugar Coated Quartz Pretzels"),
            "baseCost": 500,
            "costGrowth": 1.15,
            "bonusPerLevel": 10,
            "effect": new GameText("Boosts the EXP Gain for all Ore Munchers by +{%"),
            "cost": {
                "fact": "ore_munch_rules",
                "rule": "CostQTY",
                "arguments": [
                    6,
                    1
                ],
                "input": "L"
            },
            "rank": 0,
            "costItem": "Ore13"
        }),
        new OreMunchFoodRowBase(32, <OreMunchFoodRowModel>{
            "bonusCurve": undefined,
            "muncher": 6,
            "food": 2,
            "name": new GameText("Quartz Quiche with Triple Bypass Bacon"),
            "baseCost": 2500,
            "costGrowth": 1.15,
            "bonusPerLevel": 0,
            "effect": new GameText("Munch munch munch... hmmm?"),
            "cost": undefined,
            "rank": undefined,
            "costItem": undefined
        }),
        new OreMunchFoodRowBase(33, <OreMunchFoodRowModel>{
            "bonusCurve": undefined,
            "muncher": 6,
            "food": 3,
            "name": new GameText("Double Stacked Behemoure Burgers"),
            "baseCost": 1000,
            "costGrowth": 1.15,
            "bonusPerLevel": 0,
            "effect": new GameText("Munch munch munch... hmmm?"),
            "cost": undefined,
            "rank": undefined,
            "costItem": undefined
        }),
        new OreMunchFoodRowBase(34, <OreMunchFoodRowModel>{
            "bonusCurve": undefined,
            "muncher": 6,
            "food": 4,
            "name": new GameText("Behemoure Barbecue Buffet"),
            "baseCost": 5000,
            "costGrowth": 1.15,
            "bonusPerLevel": 0,
            "effect": new GameText("Munch munch munch... hmmm?"),
            "cost": undefined,
            "rank": undefined,
            "costItem": undefined
        })    
]
}
