import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';
import { OreMunchFoodModel } from '../model/oreMunchFoodModel';

export class OreMunchFoodBase { constructor(public index: number, public data: OreMunchFoodModel) { } }



export const initOreMunchFoodRepo = () => {
    return [    
        new OreMunchFoodBase(0, <OreMunchFoodModel>{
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
            "name": new GameText("Sparkie_Bites"),
            "baseCost": 100,
            "costGrowth": 1.15,
            "bonusPerLevel": 5,
            "effect": new GameText("Multiplies_your_Mining_EXP_Gain_by_}x")
        }),
        new OreMunchFoodBase(1, <OreMunchFoodModel>{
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
            "name": new GameText("Sizzling_Sparkie_Skewers"),
            "baseCost": 500,
            "costGrowth": 1.15,
            "bonusPerLevel": 1,
            "effect": new GameText("All_Ore_Munchers_gain_$_EXP_per_AFK_Hour_claimed!")
        }),
        new OreMunchFoodBase(2, <OreMunchFoodModel>{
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
            "name": new GameText("Sparkie_Roast_with_Gravy"),
            "baseCost": 2500,
            "costGrowth": 1.17,
            "bonusPerLevel": 5,
            "effect": new GameText("Boosts_your_Artifact_Find_Chance_in_Sailing_by_}x")
        }),
        new OreMunchFoodBase(3, <OreMunchFoodModel>{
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
            "name": new GameText("Smoked_Flintil_Rib_Platter"),
            "baseCost": 1000,
            "costGrowth": 1.1,
            "bonusPerLevel": 3,
            "effect": new GameText("Increases_your_Equinox_Bar_Fill_Rate_in_World_3_by_+{%")
        }),
        new OreMunchFoodBase(4, <OreMunchFoodModel>{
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
            "name": new GameText("Flintil_Brisket_with_Gravy"),
            "baseCost": 5000,
            "costGrowth": 1.12,
            "bonusPerLevel": 10,
            "effect": new GameText("Multiplies_your_Bit_Gain_in_Gaming_by_}x")
        }),
        new OreMunchFoodBase(5, <OreMunchFoodModel>{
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
            "name": new GameText("Lunarite_Cheese_Chunks"),
            "baseCost": 100,
            "costGrowth": 1.15,
            "bonusPerLevel": 10,
            "effect": new GameText("Boosts_your_total_Mining_Efficiency_by_}x")
        }),
        new OreMunchFoodBase(6, <OreMunchFoodModel>{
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
            "name": new GameText("Toasted_Lunarite_Dumplings"),
            "baseCost": 500,
            "costGrowth": 41.2,
            "bonusPerLevel": 1,
            "effect": new GameText("Each_Ore_Muncher_Rank_reduces_their_Feed_Cost_by_+$%")
        }),
        new OreMunchFoodBase(7, <OreMunchFoodModel>{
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
            "name": new GameText("Lunarite_Pizza_with_Extra_Zs"),
            "baseCost": 2500,
            "costGrowth": 1.12,
            "bonusPerLevel": 10,
            "effect": new GameText("Boosts_your_total_Spelunking_POW_by_}x")
        }),
        new OreMunchFoodBase(8, <OreMunchFoodModel>{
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
            "name": new GameText("Buttery_Celestium_Croissants"),
            "baseCost": 1000,
            "costGrowth": 1.18,
            "bonusPerLevel": 5,
            "effect": new GameText("Boosts_your_Research_EXP_Gain_by_+{%")
        }),
        new OreMunchFoodBase(9, <OreMunchFoodModel>{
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
            "name": new GameText("Celestium_Breakfast_Buffet"),
            "baseCost": 5000,
            "costGrowth": 1.14,
            "bonusPerLevel": 20,
            "effect": new GameText("Boosts_currency_gain_for_DB,_WW,_and_AC_Masterclasses_by_}x")
        }),
        new OreMunchFoodBase(10, <OreMunchFoodModel>{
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
            "name": new GameText("Faberge_Eggwhites"),
            "baseCost": 100,
            "costGrowth": 1.15,
            "bonusPerLevel": 10,
            "effect": new GameText("Multiplies_your_Mining_EXP_Gain_by_}x")
        }),
        new OreMunchFoodBase(11, <OreMunchFoodModel>{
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
            "name": new GameText("Deviled_Faberge_Eggs"),
            "baseCost": 500,
            "costGrowth": 1.15,
            "bonusPerLevel": 2,
            "effect": new GameText("Boosts_the_EXP_Gain_for_all_Ore_Munchers_by_+{%")
        }),
        new OreMunchFoodBase(12, <OreMunchFoodModel>{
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
            "name": new GameText("Faberge_Omelet_with_Hash_Greys"),
            "baseCost": 2500,
            "costGrowth": 1.13,
            "bonusPerLevel": 25,
            "effect": new GameText("Boosts_Ninja_Stealth_in_Sneaking_by_}x")
        }),
        new OreMunchFoodBase(13, <OreMunchFoodModel>{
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
            "name": new GameText("Extra-Rare_Vampirium_Steak_Platter"),
            "baseCost": 1000,
            "costGrowth": 1.18,
            "bonusPerLevel": 10,
            "effect": new GameText("Boosts_Cooking_Mastery_EXP_Gain_in_Cooking_by_}x")
        }),
        new OreMunchFoodBase(14, <OreMunchFoodModel>{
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
            "name": new GameText("Vampirium_Prime_Rib_with_Blood_Sauce_on_the_Side"),
            "baseCost": 5000,
            "costGrowth": 1.16,
            "bonusPerLevel": 5,
            "effect": new GameText("Boosts_Minehead_Currency_Gain_in_Research_by_}x")
        }),
        new OreMunchFoodBase(15, <OreMunchFoodModel>{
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
            "name": new GameText("Glausse_Cookie_Clusters"),
            "baseCost": 100,
            "costGrowth": 1.15,
            "bonusPerLevel": 15,
            "effect": new GameText("Boosts_your_total_Mining_Efficiency_by_}x")
        }),
        new OreMunchFoodBase(16, <OreMunchFoodModel>{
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
            "name": new GameText("Glazed_Glausse_Donuts"),
            "baseCost": 500,
            "costGrowth": 1.2,
            "bonusPerLevel": 2,
            "effect": new GameText("Reduces_the_Feed_Cost_of_all_Ore_Munchers_by_}x")
        }),
        new OreMunchFoodBase(17, <OreMunchFoodModel>{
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
            "name": new GameText("Glausse_Pancakes_with_Maple_Syrup"),
            "baseCost": 2500,
            "costGrowth": 1.16,
            "bonusPerLevel": 5,
            "effect": new GameText("Boosts_Sushi_Bucks_Gain_in_Research_by_}x")
        }),
        new OreMunchFoodBase(18, <OreMunchFoodModel>{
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
            "name": new GameText("Garf-Style_Evermere_Lasagna"),
            "baseCost": 1000,
            "costGrowth": 1.13,
            "bonusPerLevel": 10,
            "effect": new GameText("Boosts_all_Essence_Gain_in_Summoning_by_}x")
        }),
        new OreMunchFoodBase(19, <OreMunchFoodModel>{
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
            "name": new GameText("Evermere_Pasta_Buffet_with_Garlic_Bread"),
            "baseCost": 5000,
            "costGrowth": 1.5,
            "bonusPerLevel": 1,
            "effect": new GameText("Boosts_Hour_Lumi_Gains_in_the_Menagerie_by_}x")
        }),
        new OreMunchFoodBase(20, <OreMunchFoodModel>{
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
            "name": new GameText("Molt_Nuggets"),
            "baseCost": 100,
            "costGrowth": 1.15,
            "bonusPerLevel": 20,
            "effect": new GameText("Multiplies_your_Mining_EXP_Gain_by_}x")
        }),
        new OreMunchFoodBase(21, <OreMunchFoodModel>{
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
            "name": new GameText("Extra_Spicy_Molt_Wings"),
            "baseCost": 500,
            "costGrowth": 1.15,
            "bonusPerLevel": 5,
            "effect": new GameText("Boosts_the_EXP_Gain_for_all_Ore_Munchers_by_+{%")
        }),
        new OreMunchFoodBase(22, <OreMunchFoodModel>{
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
            "name": new GameText("Molt_Melt_with_Grilled_Onions"),
            "baseCost": 2500,
            "costGrowth": 1.08,
            "bonusPerLevel": 15,
            "effect": new GameText("Boosts_Orion,_Poppy,_and_Bubba_currency_gains_by_}x")
        }),
        new OreMunchFoodBase(23, <OreMunchFoodModel>{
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
            "name": new GameText("Triple_Layer_Bauble_Cake"),
            "baseCost": 1000,
            "costGrowth": 1.14,
            "bonusPerLevel": 5,
            "effect": new GameText("Boosts_Jelly_Operator_Bloodcell_gain_in_Research_by_}x")
        }),
        new OreMunchFoodBase(24, <OreMunchFoodModel>{
            "bonusCurve": undefined,
            "muncher": 4,
            "food": 4,
            "name": new GameText("Bauble_Brownie_Sundae_with_Sprinkles"),
            "baseCost": 5000,
            "costGrowth": 1.15,
            "bonusPerLevel": 0,
            "effect": new GameText("Munch_munch_munch..._hmmm?")
        }),
        new OreMunchFoodBase(25, <OreMunchFoodModel>{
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
            "name": new GameText("Gemerald_Gummies"),
            "baseCost": 100,
            "costGrowth": 1.15,
            "bonusPerLevel": 25,
            "effect": new GameText("Boosts_your_total_Mining_Efficiency_by_}x")
        }),
        new OreMunchFoodBase(26, <OreMunchFoodModel>{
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
            "name": new GameText("Crispy_Gemerald_Spring_Rolls"),
            "baseCost": 500,
            "costGrowth": 1.2,
            "bonusPerLevel": 5,
            "effect": new GameText("Reduces_the_Feed_Cost_of_all_Ore_Munchers_by_}x")
        }),
        new OreMunchFoodBase(27, <OreMunchFoodModel>{
            "bonusCurve": undefined,
            "muncher": 5,
            "food": 2,
            "name": new GameText("Gemerald_Pesto_Pasta_with_Chicken"),
            "baseCost": 2500,
            "costGrowth": 1.15,
            "bonusPerLevel": 0,
            "effect": new GameText("Munch_munch_munch..._hmmm?")
        }),
        new OreMunchFoodBase(28, <OreMunchFoodModel>{
            "bonusCurve": undefined,
            "muncher": 5,
            "food": 3,
            "name": new GameText("Honey_Glazed_Topazium_Ham"),
            "baseCost": 1000,
            "costGrowth": 1.15,
            "bonusPerLevel": 0,
            "effect": new GameText("Munch_munch_munch..._hmmm?")
        }),
        new OreMunchFoodBase(29, <OreMunchFoodModel>{
            "bonusCurve": undefined,
            "muncher": 5,
            "food": 4,
            "name": new GameText("Topazium_Roast_with_24_Carat_Gold_Shavings"),
            "baseCost": 5000,
            "costGrowth": 1.15,
            "bonusPerLevel": 0,
            "effect": new GameText("Munch_munch_munch..._hmmm?")
        }),
        new OreMunchFoodBase(30, <OreMunchFoodModel>{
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
            "name": new GameText("Quartz_Crackers"),
            "baseCost": 100,
            "costGrowth": 1.15,
            "bonusPerLevel": 30,
            "effect": new GameText("Boosts_your_total_Mining_Efficiency_by_}x")
        }),
        new OreMunchFoodBase(31, <OreMunchFoodModel>{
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
            "name": new GameText("Sugar_Coated_Quartz_Pretzels"),
            "baseCost": 500,
            "costGrowth": 1.15,
            "bonusPerLevel": 10,
            "effect": new GameText("Boosts_the_EXP_Gain_for_all_Ore_Munchers_by_+{%")
        }),
        new OreMunchFoodBase(32, <OreMunchFoodModel>{
            "bonusCurve": undefined,
            "muncher": 6,
            "food": 2,
            "name": new GameText("Quartz_Quiche_with_Triple_Bypass_Bacon"),
            "baseCost": 2500,
            "costGrowth": 1.15,
            "bonusPerLevel": 0,
            "effect": new GameText("Munch_munch_munch..._hmmm?")
        }),
        new OreMunchFoodBase(33, <OreMunchFoodModel>{
            "bonusCurve": undefined,
            "muncher": 6,
            "food": 3,
            "name": new GameText("Double_Stacked_Behemoure_Burgers"),
            "baseCost": 1000,
            "costGrowth": 1.15,
            "bonusPerLevel": 0,
            "effect": new GameText("Munch_munch_munch..._hmmm?")
        }),
        new OreMunchFoodBase(34, <OreMunchFoodModel>{
            "bonusCurve": undefined,
            "muncher": 6,
            "food": 4,
            "name": new GameText("Behemoure_Barbecue_Buffet"),
            "baseCost": 5000,
            "costGrowth": 1.15,
            "bonusPerLevel": 0,
            "effect": new GameText("Munch_munch_munch..._hmmm?")
        })    
]
}
