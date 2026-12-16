import { FountainRowModel } from '../model/fountainRowModel';
import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';
import { RulePriceModel } from '../model/rulePriceModel';

export class FountainRowBase { constructor(public index: number, public data: FountainRowModel) { } }



export const initFountain = () => {
    return [    
        new FountainRowBase(0, <FountainRowModel>{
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
            "name": new GameText("Yellow_Water"),
            "unlockedBy": 6,
            "position": "85,169",
            "currency": 2,
            "baseCost": 100000,
            "costMultiplier": 1.1,
            "bonusPerLevel": 1,
            "description": new GameText("Unlock_Yellow_Water._Tap_the_Change_Water_button_to_toggle_which_water_the_Fountain_is_using._Also,_}x_Currency_Value"),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    0,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(1, <FountainRowModel>{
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
            "name": new GameText("Currency_Booster_I"),
            "unlockedBy": 4,
            "position": "171,145",
            "currency": 2,
            "baseCost": 1500,
            "costMultiplier": 1.2,
            "bonusPerLevel": 10,
            "description": new GameText("All_currencies_are_worth_+{%_more._@_Currencies_are_ALL_money_types_here_at_the_Fountain,_from_coins_to_dollars_and_more!"),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    0,
                    1
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    1
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(2, <FountainRowModel>{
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
            "name": new GameText("Penny_Lane"),
            "unlockedBy": 9,
            "position": "390,86",
            "currency": 0,
            "baseCost": 1,
            "costMultiplier": 1.06,
            "bonusPerLevel": 1,
            "description": new GameText("Increases_the_value_of_Bronze_Coins._@_All_bronze_coins_you_find_have_a_base_value_of_$_@___@_Your_total_Currency_multi:_@_^_@_(Affects_value_of_all_Fountain_money)"),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    0,
                    2
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    2
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(3, <FountainRowModel>{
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
            "name": new GameText("Nickel_and_Diming"),
            "unlockedBy": 12,
            "position": "301,161",
            "currency": 1,
            "baseCost": 1,
            "costMultiplier": 1.12,
            "bonusPerLevel": 1,
            "description": new GameText("You_can_now_find_Silver_Coins._@_All_silver_coins_you_find_have_a_base_value_of_$"),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    0,
                    3
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    3
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(4, <FountainRowModel>{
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
            "name": new GameText("Dubloon_Desires"),
            "unlockedBy": 8,
            "position": "229,171",
            "currency": 2,
            "baseCost": 1,
            "costMultiplier": 1.13,
            "bonusPerLevel": 1,
            "description": new GameText("You_can_now_find_Golden_Coins._@_All_golden_coins_you_find_have_a_base_value_of_$"),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    0,
                    4
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    4
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(5, <FountainRowModel>{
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
            "name": new GameText("Stackin'_Silver"),
            "unlockedBy": 3,
            "position": "326,223",
            "currency": 0,
            "baseCost": 10,
            "costMultiplier": 1.1,
            "bonusPerLevel": 5,
            "description": new GameText("Silver_coins_are_worth_}x_more."),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    0,
                    5
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    5
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(6, <FountainRowModel>{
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
            "name": new GameText("Stackin'_Gold"),
            "unlockedBy": 19,
            "position": "101,232",
            "currency": 1,
            "baseCost": 15,
            "costMultiplier": 1.1,
            "bonusPerLevel": 5,
            "description": new GameText("Golden_coins_are_worth_}x_more."),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    0,
                    6
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    6
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(7, <FountainRowModel>{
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
            "name": new GameText("Stackin'_Dollars"),
            "unlockedBy": 6,
            "position": "24,183",
            "currency": 2,
            "baseCost": 25,
            "costMultiplier": 1.1,
            "bonusPerLevel": 5,
            "description": new GameText("Dollar_Bills_are_worth_}x_more."),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    0,
                    7
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    7
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(8, <FountainRowModel>{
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
            "name": new GameText("Money_Back_Guarantee"),
            "unlockedBy": 5,
            "position": "260,228",
            "currency": 1,
            "baseCost": 25,
            "costMultiplier": 1.15,
            "bonusPerLevel": 1,
            "description": new GameText("Currency_generated_while_at_maximum_capacity_aren't_wasted,_and_instead_auto_collected_at_$%_of_their_value."),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    0,
                    8
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    8
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": {
                "kind": "decay",
                "per": 0,
                "base": 10,
                "every": 0,
                "x1": 50,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "dollarShows": undefined
        }),
        new FountainRowBase(9, <FountainRowModel>{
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
            "name": new GameText("Fountain_Filling"),
            "unlockedBy": -1,
            "position": "457,110",
            "currency": 0,
            "baseCost": 1,
            "costMultiplier": 1.1,
            "bonusPerLevel": 2,
            "description": new GameText("Every_time_the_fountain_fills_up,_it_creates_a_new_coin._@_This_will_happen_in_$_@___@_From_empty,_it_takes:_@_#_to_fill"),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    0,
                    9
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    9
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": "what the fountain's bar needs"
        }),
        new FountainRowBase(10, <FountainRowModel>{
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
            "name": new GameText("Extra_Space"),
            "unlockedBy": 2,
            "position": "328,63",
            "currency": 0,
            "baseCost": 5,
            "costMultiplier": 20,
            "bonusPerLevel": 1,
            "description": new GameText("Coins_can_appear_in_$_different_areas_on_the_ground._@_This_means_your_current_max_coin_capacity_is_#_coins"),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    0,
                    10
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    10
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(11, <FountainRowModel>{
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
            "name": new GameText("Taller_Stacks"),
            "unlockedBy": 3,
            "position": "267,104",
            "currency": 1,
            "baseCost": 25,
            "costMultiplier": 4,
            "bonusPerLevel": 1,
            "description": new GameText("Each_area_can_stack_up_to_$_coins,_this_upgrade_increases_it_by_+{._@_This_means_your_current_max_coin_capacity_is_#_coins"),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    0,
                    11
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    11
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(12, <FountainRowModel>{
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
            "name": new GameText("Water_Bender"),
            "unlockedBy": 2,
            "position": "364,147",
            "currency": 0,
            "baseCost": 10,
            "costMultiplier": 1.3,
            "bonusPerLevel": 10,
            "description": new GameText("The_fountain_fills_up_$x_faster_while_you_are_actively_standing_in_this_cavern_specifically._@_"),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    0,
                    12
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    12
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": {
                "kind": "add",
                "per": 0.1,
                "base": 5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollarShows": undefined
        }),
        new FountainRowBase(13, <FountainRowModel>{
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
            "name": new GameText("Monumental_Boost"),
            "unlockedBy": 18,
            "position": "698,225",
            "currency": 2,
            "baseCost": 250,
            "costMultiplier": 2.5,
            "bonusPerLevel": 1,
            "description": new GameText("All_Bravery_Monument_bonuses_are_}x_larger."),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    0,
                    13
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    13
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(14, <FountainRowModel>{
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
            "name": new GameText("Cosmological_Boost"),
            "unlockedBy": 9,
            "position": "520,83",
            "currency": 0,
            "baseCost": 5,
            "costMultiplier": 1.15,
            "bonusPerLevel": 1,
            "description": new GameText("Cosmo_the_Villager_gains_}x_more_EXP_than_normal."),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    0,
                    14
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    14
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(15, <FountainRowModel>{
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
            "name": new GameText("Golden_Bucket_Boost"),
            "unlockedBy": 16,
            "position": "644,78",
            "currency": 1,
            "baseCost": 25,
            "costMultiplier": 1.1,
            "bonusPerLevel": 5,
            "description": new GameText("Your_1st_bucket_at_The_Well_cavern_is_golden._Golden_buckets_have_}x_fill_rate."),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    0,
                    15
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    15
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(16, <FountainRowModel>{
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
            "name": new GameText("Class_EXP_Boost"),
            "unlockedBy": 14,
            "position": "581,64",
            "currency": 0,
            "baseCost": 50,
            "costMultiplier": 1.12,
            "bonusPerLevel": 1,
            "description": new GameText("Boosts_Class_EXP_gain_by_}x"),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    0,
                    16
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    16
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(17, <FountainRowModel>{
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
            "name": new GameText("Treasure_Boost"),
            "unlockedBy": 15,
            "position": "709,112",
            "currency": 1,
            "baseCost": 100,
            "costMultiplier": 1.2,
            "bonusPerLevel": 3,
            "description": new GameText("All_Sailing_Chests_you_open_contain_}x_more_Treasure_to_upgrade_your_Boats_with!"),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    0,
                    17
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    17
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(18, <FountainRowModel>{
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
            "name": new GameText("Orion_Boost"),
            "unlockedBy": 17,
            "position": "670,167",
            "currency": 2,
            "baseCost": 150,
            "costMultiplier": 1.12,
            "bonusPerLevel": 5,
            "description": new GameText("Permanently_boost_Feather_Generation_rate_at_Orion_the_Horned_Owl_by_}x"),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    0,
                    18
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    18
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(19, <FountainRowModel>{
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
            "name": new GameText("Mythril_Transience"),
            "unlockedBy": 4,
            "position": "159,205",
            "currency": 2,
            "baseCost": 800,
            "costMultiplier": 1.2,
            "bonusPerLevel": 1,
            "description": new GameText("Bronze,_silver,_and_gold_coins_are_worth_+{%_more_per_POW_10_Mythril_you_have,_over_at_The_Well_cavern._@_Total_Bonus:$x"),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    0,
                    19
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    0,
                    19
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": "the fountain's own save and screen figures"
        }),
        new FountainRowBase(20, <FountainRowModel>{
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
            "name": new GameText("Green_Water"),
            "unlockedBy": 1,
            "position": "104,239",
            "currency": 5,
            "baseCost": 1000000,
            "costMultiplier": 1.1,
            "bonusPerLevel": 2,
            "description": new GameText("Unlock_Green_Water._Also,_}x_Currency_Value."),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    1,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(21, <FountainRowModel>{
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
            "name": new GameText("Currency_Booster_II"),
            "unlockedBy": 4,
            "position": "166,218",
            "currency": 5,
            "baseCost": 10000,
            "costMultiplier": 1.2,
            "bonusPerLevel": 20,
            "description": new GameText("All_currencies_are_worth_+{%_more."),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    1,
                    1
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    1
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(22, <FountainRowModel>{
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
            "name": new GameText("Dolla_Dolla_Bills"),
            "unlockedBy": 10,
            "position": "404,145",
            "currency": 3,
            "baseCost": 1,
            "costMultiplier": 1.13,
            "bonusPerLevel": 1,
            "description": new GameText("You_can_now_find_Dollar_Bills._@_All_dollar_bills_you_find_have_a_base_value_of_$"),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    1,
                    2
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    2
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(23, <FountainRowModel>{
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
            "name": new GameText("Credit_Swisse"),
            "unlockedBy": 12,
            "position": "328,140",
            "currency": 4,
            "baseCost": 1,
            "costMultiplier": 1.14,
            "bonusPerLevel": 1,
            "description": new GameText("You_can_now_find_Credit_Bills._@_All_credit_bills_you_find_have_a_base_value_of_$"),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    1,
                    3
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    3
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(24, <FountainRowModel>{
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
            "name": new GameText("In_Gov_We_Trust"),
            "unlockedBy": 9,
            "position": "190,160",
            "currency": 5,
            "baseCost": 1,
            "costMultiplier": 1.15,
            "bonusPerLevel": 1,
            "description": new GameText("You_can_now_find_Treasury_Bills._@_All_treasury_bills_you_find_have_a_base_value_of_$"),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    1,
                    4
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    4
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(25, <FountainRowModel>{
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
            "name": new GameText("Stackin'_Creds"),
            "unlockedBy": 3,
            "position": "300,80",
            "currency": 3,
            "baseCost": 50,
            "costMultiplier": 1.1,
            "bonusPerLevel": 5,
            "description": new GameText("Credit_bills_are_worth_}x_more."),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    1,
                    5
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    5
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(26, <FountainRowModel>{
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
            "name": new GameText("Stackin'_T-Bills"),
            "unlockedBy": 4,
            "position": "134,146",
            "currency": 4,
            "baseCost": 100,
            "costMultiplier": 1.1,
            "bonusPerLevel": 5,
            "description": new GameText("Treasury_bills_are_worth_}x_more."),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    1,
                    6
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    6
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(27, <FountainRowModel>{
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
            "name": new GameText("Stackin'_Monayy"),
            "unlockedBy": 0,
            "position": "41,227",
            "currency": 5,
            "baseCost": 250,
            "costMultiplier": 1.1,
            "bonusPerLevel": 1,
            "description": new GameText("Moolah_Stacks_are_worth_}x_more."),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    1,
                    7
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    7
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(28, <FountainRowModel>{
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
            "name": new GameText("Royal_Stacks"),
            "unlockedBy": 5,
            "position": "238,97",
            "currency": 3,
            "baseCost": 100,
            "costMultiplier": 1.15,
            "bonusPerLevel": 1,
            "description": new GameText("There's_a_1_in_$_chance_for_a_currency_stack_to_become_'royal'_when_the_fountain_fills._@_All_coins_in_a_royal_stack_are_worth_more."),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    1,
                    8
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    8
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": "the fountain's royal chance"
        }),
        new FountainRowBase(29, <FountainRowModel>{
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
            "name": new GameText("Regal_Riches"),
            "unlockedBy": 8,
            "position": "249,153",
            "currency": 4,
            "baseCost": 250,
            "costMultiplier": 1.25,
            "bonusPerLevel": 10,
            "description": new GameText("Royal_stacks_are_worth_$x_more,_to_be_specific."),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    1,
                    9
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    9
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": {
                "kind": "add",
                "per": 0.1,
                "base": 5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollarShows": undefined
        }),
        new FountainRowBase(30, <FountainRowModel>{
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
            "name": new GameText("Marble_Filling"),
            "unlockedBy": -1,
            "position": "463,113",
            "currency": 2,
            "baseCost": 50000,
            "costMultiplier": 1.1,
            "bonusPerLevel": 5,
            "description": new GameText("Adds_a_new_fountain_bar,_which_when_filled_creates_$_marble._@_Spend_these_on_upgrades_to_multiply_their_bonuses_via_Marbleization."),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    1,
                    10
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    10
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": {
                "kind": "add",
                "per": 5,
                "base": 100,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollarShows": undefined
        }),
        new FountainRowBase(31, <FountainRowModel>{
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
            "name": new GameText("Greatest_Desire"),
            "unlockedBy": 9,
            "position": "274,210",
            "currency": 4,
            "baseCost": 500,
            "costMultiplier": 1.15,
            "bonusPerLevel": 5,
            "description": new GameText("You_can_now_click_and_HOLD_on_a_currency_at_the_top_of_the_screen_to_DESIRE_it,_making_them_worth_}x_more_when_collected."),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    1,
                    11
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    11
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(32, <FountainRowModel>{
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
            "name": new GameText("Turn_and_Push"),
            "unlockedBy": 2,
            "position": "374,85",
            "currency": 3,
            "baseCost": 250,
            "costMultiplier": 1.15,
            "bonusPerLevel": 10,
            "description": new GameText("You_can_now_click_a_currency_at_the_top_to_IGNORE_it,_so_it's_never_created._Click_again_to_undo_this_at_any_time._@_Also,_+{%_all_currency"),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    1,
                    12
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    12
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(33, <FountainRowModel>{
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
            "name": new GameText("Judicial_Boost"),
            "unlockedBy": 18,
            "position": "653,64",
            "currency": 5,
            "baseCost": 5000,
            "costMultiplier": 2.5,
            "bonusPerLevel": 1,
            "description": new GameText("All_Justice_Monument_bonuses_are_}x_larger."),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    1,
                    13
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    13
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(34, <FountainRowModel>{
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
            "name": new GameText("Skim_Reading"),
            "unlockedBy": 10,
            "position": "524,98",
            "currency": 3,
            "baseCost": 25,
            "costMultiplier": 1.2,
            "bonusPerLevel": 3,
            "description": new GameText("Boost_the_Study_Rate_for_Bolaia_the_Villager_by_}x"),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    1,
                    14
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    14
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(35, <FountainRowModel>{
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
            "name": new GameText("Fine_Tuning"),
            "unlockedBy": 16,
            "position": "642,139",
            "currency": 4,
            "baseCost": 250,
            "costMultiplier": 1.15,
            "bonusPerLevel": 2,
            "description": new GameText("All_your_Harp_Strings_gain_}x_more_exp_than_normal"),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    1,
                    15
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    15
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(36, <FountainRowModel>{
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
            "name": new GameText("Swingy_O'_Sword"),
            "unlockedBy": 14,
            "position": "582,117",
            "currency": 3,
            "baseCost": 100,
            "costMultiplier": 1.13,
            "bonusPerLevel": 1,
            "description": new GameText("Boosts_Damage_for_all_characters_by_}x"),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    1,
                    16
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    16
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(37, <FountainRowModel>{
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
            "description": new GameText("All_Summoning_Essence_generation_is_}x_greater_than_before"),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    1,
                    17
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    17
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(38, <FountainRowModel>{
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
            "name": new GameText("Better_Poppy"),
            "unlockedBy": 17,
            "position": "711,92",
            "currency": 5,
            "baseCost": 1500,
            "costMultiplier": 1.1,
            "bonusPerLevel": 5,
            "description": new GameText("Permanently_boost_Fish_Generation_rate_at_Poppy_the_Kangaroo_Mouse_by_}x"),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    1,
                    18
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    18
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(39, <FountainRowModel>{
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
            "name": new GameText("Sharp_Surrogate"),
            "unlockedBy": 6,
            "position": "79,157",
            "currency": 5,
            "baseCost": 10000,
            "costMultiplier": 1.2,
            "bonusPerLevel": 1,
            "description": new GameText("Dollar,_Credit,_and_Treasury_bills_are_worth_+{%_more_per_POW_10_Sharp_Notes_you_have,_over_at_The_Harp_cavern._@_Total_Bonus:$x"),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    1,
                    19
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    1,
                    19
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": "the fountain's own save and screen figures"
        }),
        new FountainRowBase(40, <FountainRowModel>{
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
            "name": new GameText("Red_Water"),
            "unlockedBy": 6,
            "position": "53,142",
            "currency": 8,
            "baseCost": 1000000000,
            "costMultiplier": 1.5,
            "bonusPerLevel": 3,
            "description": new GameText("Unlock_Red_Water..._well,_it_will_in_the_future._Also,_}x_Currency_Value,_at_least_THAT'S_here_in_the_present!"),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    2,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(41, <FountainRowModel>{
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
            "name": new GameText("Currency_Booster_III"),
            "unlockedBy": 5,
            "position": "154,209",
            "currency": 6,
            "baseCost": 10000000,
            "costMultiplier": 1.7,
            "bonusPerLevel": 30,
            "description": new GameText("All_currencies_are_worth_+{%_more."),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    2,
                    1
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    1
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(42, <FountainRowModel>{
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
            "description": new GameText("You_can_now_find_Moolah_Stacks._@_All_moolah_stacks_you_find_have_a_base_value_of_$,_but_only_get_鉢(Total_Currency_Multi)_which_is:_@_^"),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    2,
                    2
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    2
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": "the fountain's own save and screen figures"
        }),
        new FountainRowBase(43, <FountainRowModel>{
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
            "name": new GameText("Shillin_Grillin"),
            "unlockedBy": 8,
            "position": "275,209",
            "currency": 7,
            "baseCost": 20000,
            "costMultiplier": 1.6,
            "bonusPerLevel": 1,
            "description": new GameText("You_can_now_find_Shilling_Stacks._@_All_shilling_stacks_you_find_have_a_base_value_of_$,_but_only_get_鉢(Total_Currency_Multi)_which_is:_@_^"),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    2,
                    3
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    3
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": "the fountain's own save and screen figures"
        }),
        new FountainRowBase(44, <FountainRowModel>{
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
            "name": new GameText("Rob_Greane"),
            "unlockedBy": 1,
            "position": "95,230",
            "currency": 8,
            "baseCost": 100000,
            "costMultiplier": 1.8,
            "bonusPerLevel": 1,
            "description": new GameText("You_can_now_find_Greane_Stacks._@_All_greane_stacks_you_find_have_a_base_value_of_$,_but_only_get_鉢(Total_Currency_Multi)_which_is:_@_^"),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    2,
                    4
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    4
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": "the fountain's own save and screen figures"
        }),
        new FountainRowBase(45, <FountainRowModel>{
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
            "name": new GameText("Stackin'_Shillin"),
            "unlockedBy": 3,
            "position": "217,225",
            "currency": 6,
            "baseCost": 50000,
            "costMultiplier": 1.3,
            "bonusPerLevel": 1,
            "description": new GameText("Shilling_Stacks_are_worth_}x_more."),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    2,
                    5
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    5
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(46, <FountainRowModel>{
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
            "name": new GameText("Stackin'_Gbacks"),
            "unlockedBy": 4,
            "position": "33,199",
            "currency": 7,
            "baseCost": 200000,
            "costMultiplier": 1.5,
            "bonusPerLevel": 1,
            "description": new GameText("Greane_Stacks_are_worth_}x_more."),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    2,
                    6
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    6
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(47, <FountainRowModel>{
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
            "name": new GameText("Stackin'_Funds"),
            "unlockedBy": 19,
            "position": "121,142",
            "currency": 8,
            "baseCost": 1000000,
            "costMultiplier": 1.7,
            "bonusPerLevel": 1,
            "description": new GameText("Oldmoney_Stacks_are_worth_}x_more."),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    2,
                    7
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    7
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(48, <FountainRowModel>{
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
            "name": new GameText("Luck_fo'_REAL"),
            "unlockedBy": 2,
            "position": "333,181",
            "currency": 6,
            "baseCost": 10000,
            "costMultiplier": 1.5,
            "bonusPerLevel": 1,
            "description": new GameText("All_currencies_collected_have_a_1_in_$_of_being_LUCKY,_multiplying_the_value_of_that_currency_type_forever!_@_Each_additional_one_is_4x_rarer"),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    2,
                    8
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    8
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": "the fountain's lucky coin chance"
        }),
        new FountainRowBase(49, <FountainRowModel>{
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
            "description": new GameText("Boosts_bonus_of_each_LUCKY_coin_to_+$%._@_Also,_you_can_see_how_many_LUCKY_coins_of_each_type_you_have_from_the_number_of_dots_above_them."),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    2,
                    9
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    9
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": {
                "kind": "add",
                "per": 1,
                "base": 25,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "dollarShows": undefined
        }),
        new FountainRowBase(50, <FountainRowModel>{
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
            "name": new GameText("Lucky_Ducky"),
            "unlockedBy": 11,
            "position": "247,127",
            "currency": 8,
            "baseCost": 100000,
            "costMultiplier": 1.7,
            "bonusPerLevel": 1,
            "description": new GameText("Boost_Rubber_Ducky_chance_and_LUCKY_coin_chance_by_+{%"),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    2,
                    10
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    10
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(51, <FountainRowModel>{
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
            "description": new GameText("Your_Rubber_Duckies_each_boost_the_value_of_all_coins_you_find_by_}x._@_Total_Ducky_Bonus:_$x"),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    2,
                    11
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    11
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": "the fountain's duck multiplier"
        }),
        new FountainRowBase(52, <FountainRowModel>{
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
            "name": new GameText("Rubber_Ducky"),
            "unlockedBy": -1,
            "position": "447,117",
            "currency": 5,
            "baseCost": 10000000,
            "costMultiplier": 10,
            "bonusPerLevel": 5,
            "description": new GameText("Adds_a_new_fountain_bar,_which_when_filled_has_a_1_in_$_chance_of_giving_+1_Rubber_Ducky_stack."),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    2,
                    12
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    12
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": "the fountain's duck chance"
        }),
        new FountainRowBase(53, <FountainRowModel>{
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
            "name": new GameText("Wisdom_Boost"),
            "unlockedBy": 18,
            "position": "640,136",
            "currency": 7,
            "baseCost": 10000,
            "costMultiplier": 50,
            "bonusPerLevel": 1,
            "description": new GameText("All_Wisdom_Monument_bonuses_are_}x_larger."),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    2,
                    13
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    13
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(54, <FountainRowModel>{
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
            "name": new GameText("Minaus_Costs"),
            "unlockedBy": 12,
            "position": "505,82",
            "currency": 6,
            "baseCost": 15000,
            "costMultiplier": 8.5,
            "bonusPerLevel": 1,
            "description": new GameText("Minau_the_Villager's_upgrades_all_are_}x_cheaper_than_before"),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    2,
                    14
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    14
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(55, <FountainRowModel>{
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
            "description": new GameText("Your_Enchant_chance_over_at_The_Jar_cavern_is_}x_larger_than_before"),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    2,
                    15
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    15
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(56, <FountainRowModel>{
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
            "name": new GameText("Pen_N_Paper"),
            "unlockedBy": 14,
            "position": "565,94",
            "currency": 6,
            "baseCost": 50000,
            "costMultiplier": 20,
            "bonusPerLevel": 1,
            "description": new GameText("Boosts_Research_EXP_gain_by_}x"),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    2,
                    16
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    16
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(57, <FountainRowModel>{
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
            "name": new GameText("Cook_Maxxing"),
            "unlockedBy": 16,
            "position": "623,61",
            "currency": 8,
            "baseCost": 100000,
            "costMultiplier": 6.2,
            "bonusPerLevel": 1,
            "description": new GameText("Boosts_Cooking_Mastery_EXP_gain_by_}x._Note_that_Cooking_Mastery_is_unlocked_at_Rift_61."),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    2,
                    17
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    17
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(58, <FountainRowModel>{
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
            "name": new GameText("Bubba_Forever"),
            "unlockedBy": 15,
            "position": "706,133",
            "currency": 7,
            "baseCost": 250000,
            "costMultiplier": 5.4,
            "bonusPerLevel": 2,
            "description": new GameText("Permanently_boost_Meat_Slice_Production_rate_at_Bubba_the_Seal_by_}x"),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    2,
                    18
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    18
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        }),
        new FountainRowBase(59, <FountainRowModel>{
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
            "name": new GameText("Rupie_Monie"),
            "unlockedBy": 1,
            "position": "185,149",
            "currency": 7,
            "baseCost": 1000000,
            "costMultiplier": 2.5,
            "bonusPerLevel": 1,
            "description": new GameText("Moolah,_Shilling,_and_Greane_stacks_are_worth_+{%_more_per_POW_10_basic_Red_Rupie_you_have,_over_at_The_Jar_cavern."),
            "cost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Cost_FountainUPG",
                "arguments": [
                    2,
                    19
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "marbleCost": {
                "fact": "caverns_shop_cost_rules",
                "rule": "Fount_MarbleizeCost",
                "arguments": [
                    2,
                    19
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "dollarCurve": undefined,
            "dollarShows": undefined
        })    
]
}
