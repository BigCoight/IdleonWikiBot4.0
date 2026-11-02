import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';
import { SushiStationUpgradeModel } from '../model/sushiStationUpgradeModel';

export class SushiStationUpgradeBase { constructor(public index: number, public data: SushiStationUpgradeModel) { } }



export const initSushiStationUpgradeRepo = () => {
    return [    
        new SushiStationUpgradeBase(0, <SushiStationUpgradeModel>{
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
            "name": new GameText("Sushi_Slot"),
            "maxLevel": 50,
            "costExponent": 3.5,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Adds_a_new_slot_for_your_Sushi_Station!"),
            "displayOrder": 6,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(1, <SushiStationUpgradeModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 50,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Fuel_Capacity_I"),
            "maxLevel": 9999,
            "costExponent": 1.08,
            "bonusPerLevel": 50,
            "costMultiplier": 0,
            "description": new GameText("+{_max_Fuel_Capacity!"),
            "displayOrder": 3,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(2, <SushiStationUpgradeModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 200,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Fuel_Capacity_II"),
            "maxLevel": 9999,
            "costExponent": 1.1,
            "bonusPerLevel": 200,
            "costMultiplier": 0,
            "description": new GameText("+{_max_Fuel_Capacity,_and_a_unique_@_$x_Fuel_Cap_bonus!"),
            "displayOrder": 8,
            "dollarCurve": {
                "kind": "add",
                "per": 0.01,
                "base": 1,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new SushiStationUpgradeBase(3, <SushiStationUpgradeModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1500,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Fuel_Capacity_III"),
            "maxLevel": 9999,
            "costExponent": 1.12,
            "bonusPerLevel": 1500,
            "costMultiplier": 0,
            "description": new GameText("+{_max_Fuel_Capacity,_and_a_unique_@_$x_Fuel_Cap_bonus!"),
            "displayOrder": 19,
            "dollarCurve": {
                "kind": "add",
                "per": 0.01,
                "base": 1,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new SushiStationUpgradeBase(4, <SushiStationUpgradeModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10000,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Fuel_Capacity_IV"),
            "maxLevel": 9999,
            "costExponent": 1.13,
            "bonusPerLevel": 10000,
            "costMultiplier": 0,
            "description": new GameText("+{_max_Fuel_Capacity,_and_a_unique_@_$x_Fuel_Cap_bonus!"),
            "displayOrder": 30,
            "dollarCurve": {
                "kind": "add",
                "per": 0.01,
                "base": 1,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new SushiStationUpgradeBase(5, <SushiStationUpgradeModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 50000,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Fuel_Capacity_V"),
            "maxLevel": 9999,
            "costExponent": 1.15,
            "bonusPerLevel": 50000,
            "costMultiplier": 0,
            "description": new GameText("+{_max_Fuel_Capacity,_and_a_unique_@_$x_Fuel_Cap_bonus!"),
            "displayOrder": 40,
            "dollarCurve": {
                "kind": "add",
                "per": 0.01,
                "base": 1,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new SushiStationUpgradeBase(6, <SushiStationUpgradeModel>{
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
            "name": new GameText("Superior_Sushi_Skillz"),
            "maxLevel": 45,
            "costExponent": 3.8,
            "bonusPerLevel": 1,
            "costMultiplier": 0.2,
            "description": new GameText("You_can_now_click_the_Sushi_on_your_fuel_bar_to_change_which_sushi_you_cook,_up_to_Tier_$._This_also_increases_fuel_cost."),
            "displayOrder": 7,
            "dollarCurve": {
                "kind": "add",
                "per": 1,
                "base": 1,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new SushiStationUpgradeBase(7, <SushiStationUpgradeModel>{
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
            "name": new GameText("Quality_Freshness"),
            "maxLevel": 25,
            "costExponent": 6.5,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("{%_chance_for_freshly_cooked_Sushi_to_be_+1_higher_Tier!_Cook_T1,_get_T2!"),
            "displayOrder": 22,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(8, <SushiStationUpgradeModel>{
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
            "name": new GameText("Fastburn_Fuel_I"),
            "maxLevel": 9999,
            "costExponent": 1.1,
            "bonusPerLevel": 15,
            "costMultiplier": 0,
            "description": new GameText("+{%_faster_Fuel_generation!_@_Your_current_rate_is_$"),
            "displayOrder": 1,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(9, <SushiStationUpgradeModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 100,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Fastburn_Fuel_II"),
            "maxLevel": 9999,
            "costExponent": 1.12,
            "bonusPerLevel": 100,
            "costMultiplier": 0,
            "description": new GameText("+{%_faster_Fuel_generation,_and_a_unique_@_$x_Fuel_Generation_multi_bonus!"),
            "displayOrder": 5,
            "dollarCurve": {
                "kind": "add",
                "per": 0.01,
                "base": 1,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new SushiStationUpgradeBase(10, <SushiStationUpgradeModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 750,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Fastburn_Fuel_III"),
            "maxLevel": 9999,
            "costExponent": 1.14,
            "bonusPerLevel": 750,
            "costMultiplier": 0,
            "description": new GameText("+{%_faster_Fuel_generation,_and_a_unique_@_$x_Fuel_Generation_multi_bonus!"),
            "displayOrder": 18,
            "dollarCurve": {
                "kind": "add",
                "per": 0.01,
                "base": 1,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new SushiStationUpgradeBase(11, <SushiStationUpgradeModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5000,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Fastburn_Fuel_IV"),
            "maxLevel": 9999,
            "costExponent": 1.16,
            "bonusPerLevel": 5000,
            "costMultiplier": 0,
            "description": new GameText("+{%_faster_Fuel_generation,_and_a_unique_@_$x_Fuel_Generation_multi_bonus!"),
            "displayOrder": 27,
            "dollarCurve": {
                "kind": "add",
                "per": 0.01,
                "base": 1,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new SushiStationUpgradeBase(12, <SushiStationUpgradeModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 25000,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Fastburn_Fuel_V"),
            "maxLevel": 9999,
            "costExponent": 1.17,
            "bonusPerLevel": 25000,
            "costMultiplier": 0,
            "description": new GameText("+{%_faster_Fuel_generation,_and_a_unique_@_$x_Fuel_Generation_multi_bonus!"),
            "displayOrder": 35,
            "dollarCurve": {
                "kind": "add",
                "per": 0.01,
                "base": 1,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new SushiStationUpgradeBase(13, <SushiStationUpgradeModel>{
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
            "name": new GameText("Seared_Knowledge"),
            "maxLevel": 1,
            "costExponent": 1.1,
            "bonusPerLevel": 1,
            "costMultiplier": 1.5,
            "description": new GameText("Whenever_a_sushi_is_created_in_any_way,_that_sushi_type_gains_+1_EXP._Level_up_sushi_for_unique_knowledge_bonuses!"),
            "displayOrder": 15,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(14, <SushiStationUpgradeModel>{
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
            "name": new GameText("Hot_Slot"),
            "maxLevel": 20,
            "costExponent": 20,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Adds_a_new_SPECIAL_slot_for_your_Sushi_Station..._the_Hot_Plate!_Sushi_on_these_slots_generate_$x_more_Bucks!"),
            "displayOrder": 13,
            "dollarCurve": {
                "kind": "constant",
                "per": 0,
                "base": 1.5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new SushiStationUpgradeBase(15, <SushiStationUpgradeModel>{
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
            "name": new GameText("Cold_Slot"),
            "maxLevel": 8,
            "costExponent": 150,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Adds_a_new_SPECIAL_slot_for_your_Sushi_Station..._the_Cold_Plate!_Sushi_on_these_slots_generate_+$_EXP/day_for_ALL_sushi_lower_tiered_than_this_one!"),
            "displayOrder": 34,
            "dollarCurve": {
                "kind": "constant",
                "per": 0,
                "base": 0.2,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new SushiStationUpgradeBase(16, <SushiStationUpgradeModel>{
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
            "name": new GameText("Milktoast_Slot"),
            "maxLevel": 12,
            "costExponent": 70,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Adds_a_new_SPECIAL_slot_for_your_Sushi_Station..._the_Milktoast_Plate!_Sushi_on_these_slots_generate_+$_EXP/day"),
            "displayOrder": 24,
            "dollarCurve": {
                "kind": "constant",
                "per": 0,
                "base": 1,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new SushiStationUpgradeBase(17, <SushiStationUpgradeModel>{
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
            "name": new GameText("Salt_Shaker"),
            "maxLevel": 1,
            "costExponent": 1.1,
            "bonusPerLevel": 1,
            "costMultiplier": 2,
            "description": new GameText("Click_to_use_once_per_day._When_used,_all_sushi_have_a_chance_of_getting_a_Tier_Up!_By_default,_you_get_+1_shaker_use_every_day,_just_sayin'."),
            "displayOrder": 10,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(18, <SushiStationUpgradeModel>{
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
            "name": new GameText("Pepper_Shaker"),
            "maxLevel": 1,
            "costExponent": 1.1,
            "bonusPerLevel": 1,
            "costMultiplier": 3,
            "description": new GameText("Click_to_use_once_per_day._When_used,_all_sushi_have_a_chance_to_be_Perfecto'd,_which_means_its_Knowledge_Bonus_is_2x_bigger!"),
            "displayOrder": 23,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(19, <SushiStationUpgradeModel>{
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
            "name": new GameText("Saffron_Shaker"),
            "maxLevel": 1,
            "costExponent": 1.1,
            "bonusPerLevel": 1,
            "costMultiplier": 4,
            "description": new GameText("Click_to_use_once_per_day._When_used,_all_sushi_generate_1_hour's_worth_of_Bucks!"),
            "displayOrder": 33,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(20, <SushiStationUpgradeModel>{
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
            "name": new GameText("Shake_N'_Bake"),
            "maxLevel": 10,
            "costExponent": 100,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Whenever_you_use_any_Shaker,_you_instantly_generate_1_hour's_worth_of_Fuel!_Also,_{%_chance_to_get_10_hour's_worth_instead!"),
            "displayOrder": 20,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(21, <SushiStationUpgradeModel>{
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
            "name": new GameText("Bottomless_Shakers"),
            "maxLevel": 20,
            "costExponent": 12,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Whenever_you_use_any_Shaker,_there's_a_{%_chance_to_get_another_usage!_Free_use,_basically..."),
            "displayOrder": 29,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(22, <SushiStationUpgradeModel>{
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
            "name": new GameText("Sasaphrax_Saffron"),
            "maxLevel": 23,
            "costExponent": 11,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Saffron_Shaker_now_generates_$_hour's_worth_of_Bucks,_not_just_1_hour!"),
            "displayOrder": 36,
            "dollarCurve": {
                "kind": "add",
                "per": 1,
                "base": 1,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new SushiStationUpgradeBase(23, <SushiStationUpgradeModel>{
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
            "name": new GameText("Charcoal_Fireplace"),
            "maxLevel": 15,
            "costExponent": 40,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Unlock_a_new_Fireplace!_This_default_red_charcoal_fire_increases_Fuel_generation_by_+1%_per_Tier_of_Sushi_in_the_column_above_it."),
            "displayOrder": 16,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(24, <SushiStationUpgradeModel>{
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
            "name": new GameText("Copper_Firelighter"),
            "maxLevel": 1,
            "costExponent": 1.1,
            "bonusPerLevel": 1,
            "costMultiplier": 3,
            "description": new GameText("Fireplaces_can_be_changed_to_blue._Sushi_above_blue_fires_have_a_{%_chance_of_getting_+2_tiers_instead_of_+1,_so_long_as_it's_not_your_highest_tier."),
            "displayOrder": 32,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(25, <SushiStationUpgradeModel>{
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
            "name": new GameText("Potassium_Firelighter"),
            "maxLevel": 1,
            "costExponent": 1.1,
            "bonusPerLevel": 1,
            "costMultiplier": 5,
            "description": new GameText("Fireplaces_can_be_changed_to_purple,_which_each_give_+1蒲/sec_@_$"),
            "displayOrder": 41,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(26, <SushiStationUpgradeModel>{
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
            "name": new GameText("Lithium_Firelighter"),
            "maxLevel": 1,
            "costExponent": 1.1,
            "bonusPerLevel": 1,
            "costMultiplier": 4,
            "description": new GameText("Fireplaces_can_be_changed_to_pink._Sushi_above_pink_fires_generate_$x_more_Knowledge_EXP_by_all_methods_and_means_of_doing_so!_Think_about_it."),
            "displayOrder": 39,
            "dollarCurve": {
                "kind": "constant",
                "per": 0,
                "base": 2,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new SushiStationUpgradeBase(27, <SushiStationUpgradeModel>{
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
            "name": new GameText("Barium_Firelighter"),
            "maxLevel": 1,
            "costExponent": 1.1,
            "bonusPerLevel": 1,
            "costMultiplier": 2,
            "description": new GameText("Fireplaces_can_be_changed_to_green._Sushi_above_green_fires_generate_$x_more_Bucks."),
            "displayOrder": 25,
            "dollarCurve": {
                "kind": "constant",
                "per": 0,
                "base": 2.5,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new SushiStationUpgradeBase(28, <SushiStationUpgradeModel>{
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
            "name": new GameText("Overtuned_Fuel"),
            "maxLevel": 1,
            "costExponent": 1.1,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("When_you_generate_fuel_while_at_max_capacity,_you_get_+1_识_@_$"),
            "displayOrder": 38,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(29, <SushiStationUpgradeModel>{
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
            "name": new GameText("Heat_of_the_East_Wind"),
            "maxLevel": 1,
            "costExponent": 1.1,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("When_a_sushi_is_combined,_it_tiers-up_the_sushi_to_its_right,_but_only_if_that_sushi_is_lower_tiered._@_This_only_works_on_sushi_Tier_$_and_lower."),
            "displayOrder": 26,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(30, <SushiStationUpgradeModel>{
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
            "name": new GameText("Customer_Surcharge_I"),
            "maxLevel": 9999,
            "costExponent": 1.14,
            "bonusPerLevel": 2,
            "costMultiplier": 0,
            "description": new GameText("All_your_sushi_generate_Bucks_based_on_their_tier._Higher_tier_sushi_generate_way_more!_@_This_upgrade_boosts_all_Bucks_generated_by_+{%"),
            "displayOrder": 4,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(31, <SushiStationUpgradeModel>{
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
            "name": new GameText("Customer_Surcharge_II"),
            "maxLevel": 9999,
            "costExponent": 1.16,
            "bonusPerLevel": 3,
            "costMultiplier": 0,
            "description": new GameText("All_your_sushi_generate_+{%_more_Bucks!_Also,_each_unique_sushi_you_create_gives_a_1.10x_multiplicative_bonus_to_Bucks_generated,_did_you_know_that?"),
            "displayOrder": 11,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(32, <SushiStationUpgradeModel>{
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
            "name": new GameText("Customer_Surcharge_III"),
            "maxLevel": 9999,
            "costExponent": 1.17,
            "bonusPerLevel": 5,
            "costMultiplier": 0,
            "description": new GameText("All_your_sushi_generate_+{%_more_Bucks!"),
            "displayOrder": 21,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(33, <SushiStationUpgradeModel>{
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
            "name": new GameText("Customer_Surcharge_IV"),
            "maxLevel": 9999,
            "costExponent": 1.19,
            "bonusPerLevel": 10,
            "costMultiplier": 0,
            "description": new GameText("All_your_sushi_generate_+{%_more_Bucks!"),
            "displayOrder": 37,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(34, <SushiStationUpgradeModel>{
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
            "name": new GameText("Customer_Surcharge_V"),
            "maxLevel": 9999,
            "costExponent": 1.2,
            "bonusPerLevel": 20,
            "costMultiplier": 0,
            "description": new GameText("All_your_sushi_generate_+{%_more_Bucks!"),
            "displayOrder": 44,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(35, <SushiStationUpgradeModel>{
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
            "name": new GameText("Quickpay_Fee"),
            "maxLevel": 120,
            "costExponent": 2,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("When_a_sushi_is_created,_it_instantly_generates_{_minutes_worth_of_Bucks_based_on_its_tier!"),
            "displayOrder": 17,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(36, <SushiStationUpgradeModel>{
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
            "name": new GameText("Wholesale_Pricing"),
            "maxLevel": 9999,
            "costExponent": 1.15,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("All_upgrades_are_$%_cheaper,_now_and_forever!"),
            "displayOrder": 28,
            "dollarCurve": {
                "kind": "cheaper",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new SushiStationUpgradeBase(37, <SushiStationUpgradeModel>{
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
            "name": new GameText("2nd_Degree_Searing"),
            "maxLevel": 9999,
            "costExponent": 1.35,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Newly_created_Sushi_generate_+$_exp,_instead_of_just_+1_EXP._This_is_of_course_multiplied_by_all_knowledge_EXP_multi's"),
            "displayOrder": 31,
            "dollarCurve": {
                "kind": "add",
                "per": 0.1,
                "base": 1,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new SushiStationUpgradeBase(38, <SushiStationUpgradeModel>{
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
            "name": new GameText("3rd_Degree_Searing"),
            "maxLevel": 9999,
            "costExponent": 1.15,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Boosts_all_Sushi_EXP_gained_from_all_sources_by_+{%._That_includes_newly_created_Sushi_and_EXP_from_Cold_and_Milktoast_plates."),
            "displayOrder": 43,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(39, <SushiStationUpgradeModel>{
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
            "name": new GameText("Combo_Meter"),
            "maxLevel": 1,
            "costExponent": 1.1,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Combining_sushi_adds_score_to_the_Combo_Meter_equal_to_the_Tier_created,_but_cooking_new_sushi_OR_taking_too_long_ends_the_combo._Get_a_perma_Bucks_Multi_based_on_your_best_combo!"),
            "displayOrder": 12,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(40, <SushiStationUpgradeModel>{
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
            "name": new GameText("No_Tax_on_Tips"),
            "maxLevel": 9999,
            "costExponent": 1.2,
            "bonusPerLevel": 2,
            "costMultiplier": 0,
            "description": new GameText("Multiplies_all_Bucks_earned_by_}x"),
            "displayOrder": 42,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(41, <SushiStationUpgradeModel>{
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
            "name": new GameText("Hourly_Wage_Meter"),
            "maxLevel": 9999,
            "costExponent": 1.08,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Adds_a_display_to_the_Top_Right_of_the_Sushi_Station_which_shows_total_Hourly_Bucks_generated_by_all_your_sushi._@_Also,_+{%_total_Bucks_generated_by_all_sushi!"),
            "displayOrder": 0,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(42, <SushiStationUpgradeModel>{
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
            "name": new GameText("Movement_Mittens"),
            "maxLevel": 1,
            "costExponent": 1.1,
            "bonusPerLevel": 1,
            "costMultiplier": 0.3,
            "description": new GameText("Adds_the_MOVE_button._Enabling_this_option_lets_you_drag_the_SLOTS_themselves_around_your_Sushi_Station,_instead_of_the_sushi."),
            "displayOrder": 14,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(43, <SushiStationUpgradeModel>{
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
            "name": new GameText("Sushi_Tier_Vision"),
            "maxLevel": 9999,
            "costExponent": 1.2,
            "bonusPerLevel": 2,
            "costMultiplier": 0,
            "description": new GameText("Adds_a_toggle_button_to_the_Top_Left_of_the_Sushi_Station._Click_it_to_show_Sushi_Tiers_numerically,_can_be_turned_off_any_time._@_Also,_+{%_total_Bucks_generated_by_all_sushi!"),
            "displayOrder": 9,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(44, <SushiStationUpgradeModel>{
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
            "name": new GameText("Sushi_Service_Bonuses"),
            "maxLevel": 1,
            "costExponent": 1.1,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Creating_a_new_sushi_type_gives_a_new_IdleOn_bonus_for_the_REST_of_the_game!_Check_them_out_in_the_BONUS_tap,_top_right_corner."),
            "displayOrder": 2,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(45, <SushiStationUpgradeModel>{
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
            "name": new GameText("Rift_Guy's_Upgrade"),
            "maxLevel": 0,
            "costExponent": 1.1,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("I've_got_my_hands_in_everything!_Minehead,_farming,_the_rift..._so_yea,_of_course_I'm_in_the_Sushi_biz_too,_don't_be_so_shocked."),
            "displayOrder": 45,
            "dollarCurve": undefined
        })    
]
}
