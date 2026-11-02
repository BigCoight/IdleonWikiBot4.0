import { FarmingLandRankUpgradeModel } from '../model/farmingLandRankUpgradeModel';
import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';

export class FarmingLandRankUpgradeBase { constructor(public index: number, public data: FarmingLandRankUpgradeModel) { } }



export const initFarmingLandRankUpgradeRepo = () => {
    return [    
        new FarmingLandRankUpgradeBase(0, <FarmingLandRankUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 425,
                "x2": 80,
                "round": "",
                "formula": ""
            },
            "index": 0,
            "name": new GameText("Evolution_Boost"),
            "description": new GameText("Increases_next_crop_chance_by_+{%_per_rank_of_the_land_plot"),
            "value": 250,
            "rankRequired": 1,
            "curveMost": 1.7,
            "curveHalf": 80
        }),
        new FarmingLandRankUpgradeBase(1, <FarmingLandRankUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 8.5,
                "x2": 80,
                "round": "",
                "formula": ""
            },
            "index": 1,
            "name": new GameText("Production_Boost"),
            "description": new GameText("Boosts_value_of_crops_harvested_by_+{%_per_rank_of_the_land_plot"),
            "value": 5,
            "rankRequired": 5,
            "curveMost": 1.7,
            "curveHalf": 80
        }),
        new FarmingLandRankUpgradeBase(2, <FarmingLandRankUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 42.5,
                "x2": 80,
                "round": "",
                "formula": ""
            },
            "index": 2,
            "name": new GameText("Soil_Exp_Boost"),
            "description": new GameText("Each_land_gains_+{%_extra_Rank_EXP_per_rank_of_the_previous_land"),
            "value": 25,
            "rankRequired": 20,
            "curveMost": 1.7,
            "curveHalf": 80
        }),
        new FarmingLandRankUpgradeBase(3, <FarmingLandRankUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1020,
                "x2": 80,
                "round": "",
                "formula": ""
            },
            "index": 3,
            "name": new GameText("Evolution_Megaboost"),
            "description": new GameText("Increases_next_crop_chance_by_+{%_multiplicatively!"),
            "value": 600,
            "rankRequired": 30,
            "curveMost": 1.7,
            "curveHalf": 80
        }),
        new FarmingLandRankUpgradeBase(4, <FarmingLandRankUpgradeModel>{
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
            "index": 4,
            "name": new GameText("Seed_of_Stealth"),
            "description": new GameText("Increases_the_Stealth_of_all_Ninja_Twins_by_+{%_per_Farming_LV"),
            "value": 2,
            "rankRequired": 60,
            "curveMost": undefined,
            "curveHalf": undefined
        }),
        new FarmingLandRankUpgradeBase(5, <FarmingLandRankUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 153,
                "x2": 80,
                "round": "",
                "formula": ""
            },
            "index": 5,
            "name": new GameText("Farmtastic_Boost"),
            "description": new GameText("Increases_Farming_Skill_EXP_gained_by_+{%"),
            "value": 90,
            "rankRequired": 80,
            "curveMost": 1.7,
            "curveHalf": 80
        }),
        new FarmingLandRankUpgradeBase(6, <FarmingLandRankUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 340,
                "x2": 80,
                "round": "",
                "formula": ""
            },
            "index": 6,
            "name": new GameText("Soil_Exp_Megaboost"),
            "description": new GameText("All_plots_of_land_gain_+{%_more_Rank_EXP"),
            "value": 200,
            "rankRequired": 125,
            "curveMost": 1.7,
            "curveHalf": 80
        }),
        new FarmingLandRankUpgradeBase(7, <FarmingLandRankUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 204,
                "x2": 80,
                "round": "",
                "formula": ""
            },
            "index": 7,
            "name": new GameText("Overgrowth_Boost"),
            "description": new GameText("Increases_chance_for_Overgrowth_by_+{%"),
            "value": 120,
            "rankRequired": 180,
            "curveMost": 1.7,
            "curveHalf": 80
        }),
        new FarmingLandRankUpgradeBase(8, <FarmingLandRankUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 170,
                "x2": 80,
                "round": "",
                "formula": ""
            },
            "index": 8,
            "name": new GameText("Production_Megaboost"),
            "description": new GameText("Increases_the_amount_of_crops_harvested_by_+{%"),
            "value": 100,
            "rankRequired": 250,
            "curveMost": 1.7,
            "curveHalf": 80
        }),
        new FarmingLandRankUpgradeBase(9, <FarmingLandRankUpgradeModel>{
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
            "index": 9,
            "name": new GameText("Seed_of_Loot"),
            "description": new GameText("Increases_the_Drop_Rate_of_all_characters_by_+{%"),
            "value": 10,
            "rankRequired": 400,
            "curveMost": undefined,
            "curveHalf": undefined
        }),
        new FarmingLandRankUpgradeBase(10, <FarmingLandRankUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 5100,
                "x2": 80,
                "round": "",
                "formula": ""
            },
            "index": 10,
            "name": new GameText("Evolution_Superboost"),
            "description": new GameText("Increases_next_crop_chance_by_+{%_multiplicatively!"),
            "value": 3000,
            "rankRequired": 500,
            "curveMost": 1.7,
            "curveHalf": 80
        }),
        new FarmingLandRankUpgradeBase(11, <FarmingLandRankUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 578,
                "x2": 80,
                "round": "",
                "formula": ""
            },
            "index": 11,
            "name": new GameText("Overgrowth_Megaboost"),
            "description": new GameText("Increases_chance_for_Overgrowth_by_+{%"),
            "value": 340,
            "rankRequired": 600,
            "curveMost": 1.7,
            "curveHalf": 80
        }),
        new FarmingLandRankUpgradeBase(12, <FarmingLandRankUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 187,
                "x2": 80,
                "round": "",
                "formula": ""
            },
            "index": 12,
            "name": new GameText("Farmtastic_Megaboost"),
            "description": new GameText("Increases_Farming_Skill_EXP_gained_by_+{%"),
            "value": 110,
            "rankRequired": 700,
            "curveMost": 1.7,
            "curveHalf": 80
        }),
        new FarmingLandRankUpgradeBase(13, <FarmingLandRankUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 884,
                "x2": 80,
                "round": "",
                "formula": ""
            },
            "index": 13,
            "name": new GameText("Soil_Exp_Superboost"),
            "description": new GameText("All_plots_of_land_gain_+{%_more_Rank_EXP"),
            "value": 520,
            "rankRequired": 900,
            "curveMost": 1.7,
            "curveHalf": 80
        }),
        new FarmingLandRankUpgradeBase(14, <FarmingLandRankUpgradeModel>{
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
            "index": 14,
            "name": new GameText("Seed_of_Damage"),
            "description": new GameText("Gives_a_+{%_Total_Damage_bonus_to_all_characters"),
            "value": 20,
            "rankRequired": 1200,
            "curveMost": undefined,
            "curveHalf": undefined
        }),
        new FarmingLandRankUpgradeBase(15, <FarmingLandRankUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 68000,
                "x2": 80,
                "round": "",
                "formula": ""
            },
            "index": 15,
            "name": new GameText("Evolution_Ultraboost"),
            "description": new GameText("Increases_next_crop_chance_by_+{%_multiplicatively!"),
            "value": 40000,
            "rankRequired": 1300,
            "curveMost": 1.7,
            "curveHalf": 80
        }),
        new FarmingLandRankUpgradeBase(16, <FarmingLandRankUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 374,
                "x2": 80,
                "round": "",
                "formula": ""
            },
            "index": 16,
            "name": new GameText("Farmtastic_Superboost"),
            "description": new GameText("Increases_Farming_Skill_EXP_gained_by_+{%"),
            "value": 220,
            "rankRequired": 1500,
            "curveMost": 1.7,
            "curveHalf": 80
        }),
        new FarmingLandRankUpgradeBase(17, <FarmingLandRankUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1020,
                "x2": 80,
                "round": "",
                "formula": ""
            },
            "index": 17,
            "name": new GameText("Production_Superboost"),
            "description": new GameText("Increases_the_amount_of_crops_harvested_by_+{%"),
            "value": 600,
            "rankRequired": 1750,
            "curveMost": 1.7,
            "curveHalf": 80
        }),
        new FarmingLandRankUpgradeBase(18, <FarmingLandRankUpgradeModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 2550,
                "x2": 80,
                "round": "",
                "formula": ""
            },
            "index": 18,
            "name": new GameText("Overgrowth_Superboost"),
            "description": new GameText("Increases_chance_for_Overgrowth_by_+{%"),
            "value": 1500,
            "rankRequired": 2000,
            "curveMost": 1.7,
            "curveHalf": 80
        }),
        new FarmingLandRankUpgradeBase(19, <FarmingLandRankUpgradeModel>{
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
            "index": 19,
            "name": new GameText("Seed_of_Stats"),
            "description": new GameText("Gives_a_+{%_All_Stat_bonus_to_your_characters"),
            "value": 5,
            "rankRequired": 3500,
            "curveMost": undefined,
            "curveHalf": undefined
        })    
]
}
