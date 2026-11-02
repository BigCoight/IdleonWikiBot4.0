import { FarmingMarketUpgradeModel } from '../model/farmingMarketUpgradeModel';
import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';

export class FarmingMarketUpgradeBase { constructor(public index: number, public data: FarmingMarketUpgradeModel) { } }



export const initFarmingMarketUpgradeRepo = () => {
    return [    
        new FarmingMarketUpgradeBase(0, <FarmingMarketUpgradeModel>{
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
            "name": new GameText("LAND_PLOTS"),
            "bonus": new GameText("You_get_{_extra_plots_of_land_to_plant_crops_in"),
            "cropId": 0,
            "cropIdIncrement": 2,
            "cost": 2,
            "costExponent": 2,
            "cropReq": 0,
            "maxLevel": 20,
            "bonusPerLevel": 1
        }),
        new FarmingMarketUpgradeBase(1, <FarmingMarketUpgradeModel>{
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
            "name": new GameText("STRONGER_VINES"),
            "bonus": new GameText("+{%_chance_for_+1_crop_when_fully_grown"),
            "cropId": 1,
            "cropIdIncrement": 0.18,
            "cost": 2,
            "costExponent": 1.13,
            "cropReq": 3,
            "maxLevel": 500,
            "bonusPerLevel": 2
        }),
        new FarmingMarketUpgradeBase(2, <FarmingMarketUpgradeModel>{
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
            "name": new GameText("NUTRITIOUS_SOIL"),
            "bonus": new GameText("+{%_growth_speed_for_all_land"),
            "cropId": 7,
            "cropIdIncrement": 0.15,
            "cost": 3,
            "costExponent": 1.12,
            "cropReq": 8,
            "maxLevel": 500,
            "bonusPerLevel": 1
        }),
        new FarmingMarketUpgradeBase(3, <FarmingMarketUpgradeModel>{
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
            "name": new GameText("SMARTER_SEEDS"),
            "bonus": new GameText("+{%_farming_EXP_gain_from_all_sources"),
            "cropId": 21,
            "cropIdIncrement": 0.14,
            "cost": 6,
            "costExponent": 1.1,
            "cropReq": 14,
            "maxLevel": 500,
            "bonusPerLevel": 3
        }),
        new FarmingMarketUpgradeBase(4, <FarmingMarketUpgradeModel>{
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
            "name": new GameText("BIOLOGY_BOOST"),
            "bonus": new GameText("+{%_chance_of_crop_evolution,_or_'next_crop'_chance"),
            "cropId": 46,
            "cropIdIncrement": 0.09,
            "cost": 10,
            "costExponent": 1.1,
            "cropReq": 31,
            "maxLevel": 500,
            "bonusPerLevel": 15
        }),
        new FarmingMarketUpgradeBase(5, <FarmingMarketUpgradeModel>{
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
            "name": new GameText("PRODUCT_DOUBLER"),
            "bonus": new GameText("+{%_chance_for_crops_to_be_worth_2x_when_collected"),
            "cropId": 30,
            "cropIdIncrement": 0.12,
            "cost": 15,
            "costExponent": 1.2,
            "cropReq": 42,
            "maxLevel": 500,
            "bonusPerLevel": 3
        }),
        new FarmingMarketUpgradeBase(6, <FarmingMarketUpgradeModel>{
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
            "name": new GameText("MORE_BEENZ"),
            "bonus": new GameText("+{%_magic_beans_gained_when_trading_in_crops"),
            "cropId": 61,
            "cropIdIncrement": 0.11,
            "cost": 25,
            "costExponent": 1.15,
            "cropReq": 53,
            "maxLevel": 500,
            "bonusPerLevel": 2
        }),
        new FarmingMarketUpgradeBase(7, <FarmingMarketUpgradeModel>{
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
            "name": new GameText("RANK_BOOST"),
            "bonus": new GameText("Plots_earn_+{%_more_Rank_XP_when_a_crop_is_collected"),
            "cropId": 84,
            "cropIdIncrement": 0.11,
            "cost": 30,
            "costExponent": 1.2,
            "cropReq": 80,
            "maxLevel": 500,
            "bonusPerLevel": 3
        }),
        new FarmingMarketUpgradeBase(8, <FarmingMarketUpgradeModel>{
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
            "name": new GameText("OVERGROWTH"),
            "bonus": new GameText("Unlocks_Overgrowth_(OG)._Each_OG_doubles_crop_value_~_EXP"),
            "cropId": 2,
            "cropIdIncrement": 0.1,
            "cost": 10,
            "costExponent": 1.1,
            "cropReq": 19,
            "maxLevel": 1,
            "bonusPerLevel": 1
        }),
        new FarmingMarketUpgradeBase(9, <FarmingMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.8,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("EVOLUTION_GMO"),
            "bonus": new GameText("}x_crop_evolution_chance_per_crop_you_have_200_of"),
            "cropId": 2,
            "cropIdIncrement": 0.1,
            "cost": 15,
            "costExponent": 1.08,
            "cropReq": 25,
            "maxLevel": 500,
            "bonusPerLevel": 0.8
        }),
        new FarmingMarketUpgradeBase(10, <FarmingMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("SPEED_GMO"),
            "bonus": new GameText("+{%_growth_speed_per_crop_you_have_1000_of"),
            "cropId": 2,
            "cropIdIncrement": 0.1,
            "cost": 25,
            "costExponent": 1.155,
            "cropReq": 36,
            "maxLevel": 500,
            "bonusPerLevel": 0.3
        }),
        new FarmingMarketUpgradeBase(11, <FarmingMarketUpgradeModel>{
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
            "name": new GameText("OG_FERTILIZER"),
            "bonus": new GameText("}x_higher_chance_for_Overgrowth_to_occur"),
            "cropId": 2,
            "cropIdIncrement": 0.1,
            "cost": 40,
            "costExponent": 1.06,
            "cropReq": 48,
            "maxLevel": 500,
            "bonusPerLevel": 1
        }),
        new FarmingMarketUpgradeBase(12, <FarmingMarketUpgradeModel>{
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
            "name": new GameText("EXP_GMO"),
            "bonus": new GameText("+{%_farming_EXP_gain_crop_you_have_2500_of"),
            "cropId": 2,
            "cropIdIncrement": 0.1,
            "cost": 60,
            "costExponent": 1.095,
            "cropReq": 57,
            "maxLevel": 100,
            "bonusPerLevel": 1
        }),
        new FarmingMarketUpgradeBase(13, <FarmingMarketUpgradeModel>{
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
            "name": new GameText("LAND_RANK"),
            "bonus": new GameText("Each_plot_now_gets_Rank_XP_when_a_crop_is_collected."),
            "cropId": 2,
            "cropIdIncrement": 0.1,
            "cost": 80,
            "costExponent": 1.05,
            "cropReq": 61,
            "maxLevel": 1,
            "bonusPerLevel": 1
        }),
        new FarmingMarketUpgradeBase(14, <FarmingMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.02,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("VALUE_GMO"),
            "bonus": new GameText("+{%_crop_value_per_per_crop_you_have_10000_of"),
            "cropId": 2,
            "cropIdIncrement": 0.1,
            "cost": 150,
            "costExponent": 1.125,
            "cropReq": 95,
            "maxLevel": 500,
            "bonusPerLevel": 0.02
        }),
        new FarmingMarketUpgradeBase(15, <FarmingMarketUpgradeModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("SUPER_GMO"),
            "bonus": new GameText("+{%_all_'GMO'_bonuses_per_crop_you_have_100K"),
            "cropId": 2,
            "cropIdIncrement": 0.1,
            "cost": 250,
            "costExponent": 1.2,
            "cropReq": 109,
            "maxLevel": 50,
            "bonusPerLevel": 0.5
        })    
]
}
