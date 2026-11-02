import { ExoticMarketUpgradeModel } from '../model/exoticMarketUpgradeModel';
import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';

export class ExoticMarketUpgradeBase { constructor(public index: number, public data: ExoticMarketUpgradeModel) { } }



export const initExoticMarketUpgradeRepo = () => {
    return [    
        new ExoticMarketUpgradeBase(0, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 500,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("SPROUTLUCK_I"),
            "bonus": new GameText("}x_crop_evolution_chance"),
            "costType": 3,
            "bonusValue": 500,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(1, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 600,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("SPROUTLUCK_II"),
            "bonus": new GameText("}x_crop_evolution_chance"),
            "costType": 5,
            "bonusValue": 600,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(2, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 700,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("SPROUTLUCK_III"),
            "bonus": new GameText("}x_crop_evolution_chance"),
            "costType": 6,
            "bonusValue": 700,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(3, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 800,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("SPROUTLUCK_IV"),
            "bonus": new GameText("}x_crop_evolution_chance"),
            "costType": 7,
            "bonusValue": 800,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(4, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 6,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("GENEOLOGY_I"),
            "bonus": new GameText("+{%_crop_evolution_chance_per_Farming_LV_above_50"),
            "costType": 9,
            "bonusValue": 6,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(5, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 12,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("GENEOLOGY_II"),
            "bonus": new GameText("+{%_crop_evolution_chance_per_Farming_LV_above_100"),
            "costType": 11,
            "bonusValue": 12,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(6, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("GENEOLOGY_III"),
            "bonus": new GameText("+{%_crop_evolution_chance_per_Farming_LV_above_150"),
            "costType": 13,
            "bonusValue": 20,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(7, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 28,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("GENEOLOGY_IV"),
            "bonus": new GameText("+{%_crop_evolution_chance_per_Farming_LV_above_200"),
            "costType": 15,
            "bonusValue": 28,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(8, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("GENEOLOGY_V"),
            "bonus": new GameText("+{%_crop_evolution_chance_per_Farming_LV_above_250"),
            "costType": 16,
            "bonusValue": 50,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(9, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 350,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("STABLEROOT_I"),
            "bonus": new GameText("+{%_Land_Rank_EXP_gain_for_all_plots"),
            "costType": 17,
            "bonusValue": 350,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(10, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 250,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("STABLEROOT_II"),
            "bonus": new GameText("+{%_Land_Rank_EXP_gain_for_all_plots"),
            "costType": 18,
            "bonusValue": 250,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(11, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 400,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("STABLEROOT_III"),
            "bonus": new GameText("+{%_Land_Rank_EXP_gain_for_all_plots"),
            "costType": 20,
            "bonusValue": 400,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(12, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("VIGOUROOT_I"),
            "bonus": new GameText("}x_Land_Rank_EXP_gain_for_all_plots"),
            "costType": 21,
            "bonusValue": 100,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(13, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 130,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("VIGOUROOT_II"),
            "bonus": new GameText("}x_Land_Rank_EXP_gain_for_all_plots"),
            "costType": 23,
            "bonusValue": 130,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(14, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 60,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("PLUMP_DATABASE"),
            "bonus": new GameText("+{%_higher_bonuses_from_the_Land_Rank_Database"),
            "costType": 24,
            "bonusValue": 60,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(15, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 5,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("DATADIGGING"),
            "bonus": new GameText("+$_higher_max_LV_for_5th_column_of_Land_Rank_Database"),
            "costType": 25,
            "bonusValue": 5,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(16, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 250,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("LEGUMIOSO_I"),
            "bonus": new GameText("+{%_Extra_Beans_from_Legumulyte"),
            "costType": 27,
            "bonusValue": 250,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(17, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 350,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("LEGUMIOSO_II"),
            "bonus": new GameText("+{%_Extra_Beans_from_Legumulyte"),
            "costType": 29,
            "bonusValue": 350,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(18, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 420,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("LEGUMIOSO_III"),
            "bonus": new GameText("+{%_Extra_Beans_from_Legumulyte"),
            "costType": 30,
            "bonusValue": 420,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(19, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 90,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("LARGUMES_I"),
            "bonus": new GameText("}x_more_Beans_from_Lugumulyte"),
            "costType": 31,
            "bonusValue": 90,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(20, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 130,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("LARGUMES_II"),
            "bonus": new GameText("}x_more_Beans_from_Lugumulyte"),
            "costType": 32,
            "bonusValue": 130,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(21, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 300,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("FARMER_BRAIN"),
            "bonus": new GameText("+{%_Farming_EXP_gain_on_all_characters"),
            "costType": 33,
            "bonusValue": 300,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(22, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 120,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("FARMER_KNOWHOW"),
            "bonus": new GameText("}x_Farming_EXP_gain_on_all_characters"),
            "costType": 34,
            "bonusValue": 120,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(23, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("STALK_VALUE_I"),
            "bonus": new GameText("+{%_higher_Crop_Value_max_cap"),
            "costType": 36,
            "bonusValue": 50,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(24, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 70,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("STALK_VALUE_II"),
            "bonus": new GameText("+{%_higher_Crop_Value_max_cap"),
            "costType": 37,
            "bonusValue": 70,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(25, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 120,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("STALK_VALUE_III"),
            "bonus": new GameText("+{%_higher_Crop_Value_max_cap"),
            "costType": 38,
            "bonusValue": 120,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(26, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("EVERGROW_I"),
            "bonus": new GameText("}x_Overgrowth_Chance_for_all_crops"),
            "costType": 40,
            "bonusValue": 100,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(27, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 150,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("EVERGROW_II"),
            "bonus": new GameText("}x_Overgrowth_Chance_for_all_crops"),
            "costType": 41,
            "bonusValue": 150,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(28, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("DOUBLE_PETAL_I"),
            "bonus": new GameText("+{%_chance_for_crops_to_be_worth_2x_when_harvested"),
            "costType": 42,
            "bonusValue": 50,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(29, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 70,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("DOUBLE_PETAL_II"),
            "bonus": new GameText("+{%_chance_for_crops_to_be_worth_2x_when_harvested"),
            "costType": 44,
            "bonusValue": 70,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(30, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("GOGOGROW"),
            "bonus": new GameText("+{%_Growth_Speed_for_all_land_plots"),
            "costType": 45,
            "bonusValue": 50,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(31, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("BOUNTIFUL_I"),
            "bonus": new GameText("+{%_chance_for_+1_crop_when_fully_grown"),
            "costType": 46,
            "bonusValue": 50,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(32, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 60,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("BOUNTIFUL_II"),
            "bonus": new GameText("+{%_chance_for_+1_crop_when_fully_grown"),
            "costType": 48,
            "bonusValue": 60,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(33, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 70,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("BOUNTIFUL_III"),
            "bonus": new GameText("+{%_chance_for_+1_crop_when_fully_grown"),
            "costType": 50,
            "bonusValue": 70,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(34, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("BETTER_DAY_I"),
            "bonus": new GameText("+{%_cheaper_Day_Market_upgrades"),
            "costType": 51,
            "bonusValue": 40,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(35, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 55,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("BETTER_DAY_II"),
            "bonus": new GameText("+{%_cheaper_Day_Market_upgrades"),
            "costType": 53,
            "bonusValue": 55,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(36, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("BETTER_NIGHT_I"),
            "bonus": new GameText("+{%_cheaper_Night_Market_upgrades"),
            "costType": 54,
            "bonusValue": 40,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(37, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 55,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("BETTER_NIGHT_II"),
            "bonus": new GameText("+{%_cheaper_Night_Market_upgrades"),
            "costType": 56,
            "bonusValue": 55,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(38, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 70,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("BETTER_EXOTIC"),
            "bonus": new GameText("+{%_extra_LVs_when_buying_Exotic_Upgrades"),
            "costType": 58,
            "bonusValue": 70,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(39, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("FREEXOTIC"),
            "bonus": new GameText("+{%_chance_to_save_a_purchase_when_buying_Exotic"),
            "costType": 60,
            "bonusValue": 30,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(40, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("SCIENTERRIFIC"),
            "bonus": new GameText("+{%_higher_bonuses_from_Crop_Scientist"),
            "costType": 62,
            "bonusValue": 20,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(41, <ExoticMarketUpgradeModel>{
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
            "name": new GameText("BRIAR_PATCH"),
            "bonus": new GameText("+{%_Total_Damage_@_(Not_Farming_Related)"),
            "costType": 64,
            "bonusValue": 1,
            "diminishing": 0,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(42, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 300,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("GRAVEL_POUND"),
            "bonus": new GameText("}x_Total_Spelunking_POW_@_(Not_Farming_Related)"),
            "costType": 66,
            "bonusValue": 300,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(43, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 500,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("SAP_SURGE"),
            "bonus": new GameText("}x_Amber_found_in_Spelunking_@_(Not_Farming_Related)"),
            "costType": 67,
            "bonusValue": 500,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(44, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 150,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("4_LEAF_CLOVER"),
            "bonus": new GameText("+{%_Palette_Luck_in_Gaming_@_(Not_Farming_Related)"),
            "costType": 69,
            "bonusValue": 150,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(45, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("5_LEAF_CLOVER"),
            "bonus": new GameText("}x_Artifact_Find_Chance_@_(Not_Farming_Related)"),
            "costType": 79,
            "bonusValue": 30,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(46, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 35,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("BUD_COURIER"),
            "bonus": new GameText("+{%_chance_for_2x_Snail_Mail_@_(Not_Farming_Related)"),
            "costType": 71,
            "bonusValue": 35,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(47, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 200,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("STUDIOUS_SPORE"),
            "bonus": new GameText("+{%_Spelunking_EXP_Gain_@_(Not_Farming_Related)"),
            "costType": 73,
            "bonusValue": 200,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(48, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 2,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("PRISMA_PETAL"),
            "bonus": new GameText("+{%_Prisma_Bubble_Bonus_@_(Not_Farming_Related)"),
            "costType": 75,
            "bonusValue": 2,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(49, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 2,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("EXALTED_ELDOU"),
            "bonus": new GameText("+{%_Exalted_Stamp_Bonus_@_(Not_Farming_Related)"),
            "costType": 77,
            "bonusValue": 2,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(50, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 300,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("INTELLEAF"),
            "bonus": new GameText("+{%_Class_EXP_@_(Not_Farming_Related)"),
            "costType": 78,
            "bonusValue": 300,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(51, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 70,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("GRAPEVINE"),
            "bonus": new GameText("}x_Villager_EXP_gain_@_(Not_Farming_Related)"),
            "costType": 81,
            "bonusValue": 70,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(52, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 200,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("HOLLOW_TRUNK"),
            "bonus": new GameText("}x_Jar_Collectibles_Chance_@_(Not_Farming_Related)"),
            "costType": 83,
            "bonusValue": 200,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(53, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 160,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("BONEMEAL_SOIL"),
            "bonus": new GameText("+{%_Deathbringer_Bones_@_(Not_Farming_Related)"),
            "costType": 85,
            "bonusValue": 160,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(54, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 160,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("FORCE_OF_NAUTRE"),
            "bonus": new GameText("+{%_Windwalker_Dust_@_(Not_Farming_Related)"),
            "costType": 86,
            "bonusValue": 160,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(55, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 160,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("PURPLE_GRASS"),
            "bonus": new GameText("+{%_Arcane_Cultist_Tachyons_@_(Not_Farming_Related)"),
            "costType": 87,
            "bonusValue": 160,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(56, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 35,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("POTENT_HEMLOCK"),
            "bonus": new GameText("+{%_Kill_per_Kill_@_(Not_Farming_Related)"),
            "costType": 88,
            "bonusValue": 35,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(57, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("GOLD_FIGLEAF"),
            "bonus": new GameText("+{%_Gold_Balls_gained_in_Arcade_@_(Not_Farming_Related)"),
            "costType": 89,
            "bonusValue": 10,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(58, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1500,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("SNAPEGRASS"),
            "bonus": new GameText("}x_Jade_Gain_in_Sneaking_@_(Not_Farming_Related)"),
            "costType": 91,
            "bonusValue": 1500,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(59, <ExoticMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 1000,
                "round": "",
                "formula": ""
            },
            "name": new GameText("POMMELION_SEED"),
            "bonus": new GameText("+{%_Drop_Rate_@_(Not_Farming_Related)"),
            "costType": 92,
            "bonusValue": 25,
            "diminishing": 1,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(60, <ExoticMarketUpgradeModel>{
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
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "costType": 93,
            "bonusValue": 1,
            "diminishing": 0,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(61, <ExoticMarketUpgradeModel>{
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
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "costType": 94,
            "bonusValue": 1,
            "diminishing": 0,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(62, <ExoticMarketUpgradeModel>{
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
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "costType": 95,
            "bonusValue": 1,
            "diminishing": 0,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(63, <ExoticMarketUpgradeModel>{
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
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "costType": 96,
            "bonusValue": 1,
            "diminishing": 0,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(64, <ExoticMarketUpgradeModel>{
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
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "costType": 97,
            "bonusValue": 1,
            "diminishing": 0,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(65, <ExoticMarketUpgradeModel>{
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
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "costType": 98,
            "bonusValue": 1,
            "diminishing": 0,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(66, <ExoticMarketUpgradeModel>{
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
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "costType": 99,
            "bonusValue": 1,
            "diminishing": 0,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(67, <ExoticMarketUpgradeModel>{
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
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "costType": 100,
            "bonusValue": 1,
            "diminishing": 0,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(68, <ExoticMarketUpgradeModel>{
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
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "costType": 101,
            "bonusValue": 1,
            "diminishing": 0,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(69, <ExoticMarketUpgradeModel>{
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
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "costType": 102,
            "bonusValue": 1,
            "diminishing": 0,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(70, <ExoticMarketUpgradeModel>{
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
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "costType": 104,
            "bonusValue": 1,
            "diminishing": 0,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(71, <ExoticMarketUpgradeModel>{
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
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "costType": 106,
            "bonusValue": 1,
            "diminishing": 0,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(72, <ExoticMarketUpgradeModel>{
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
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "costType": 108,
            "bonusValue": 1,
            "diminishing": 0,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(73, <ExoticMarketUpgradeModel>{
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
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "costType": 110,
            "bonusValue": 1,
            "diminishing": 0,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(74, <ExoticMarketUpgradeModel>{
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
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "costType": 112,
            "bonusValue": 1,
            "diminishing": 0,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(75, <ExoticMarketUpgradeModel>{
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
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "costType": 113,
            "bonusValue": 1,
            "diminishing": 0,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(76, <ExoticMarketUpgradeModel>{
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
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "costType": 114,
            "bonusValue": 1,
            "diminishing": 0,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(77, <ExoticMarketUpgradeModel>{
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
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "costType": 116,
            "bonusValue": 1,
            "diminishing": 0,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(78, <ExoticMarketUpgradeModel>{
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
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "costType": 118,
            "bonusValue": 1,
            "diminishing": 0,
            "unreadColumn5": 2
        }),
        new ExoticMarketUpgradeBase(79, <ExoticMarketUpgradeModel>{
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
            "name": new GameText("NAME_MAGNI"),
            "bonus": new GameText("+{%_everything_is_awesome_evrythn_is_cool_when_u_r_tem"),
            "costType": 119,
            "bonusValue": 1,
            "diminishing": 0,
            "unreadColumn5": 2
        })    
]
}
