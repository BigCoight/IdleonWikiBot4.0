import { CoveUpgradeModel } from '../model/coveUpgradeModel';
import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';

export class CoveUpgradeBase { constructor(public index: number, public data: CoveUpgradeModel) { } }



export const initCoveUpgradeRepo = () => {
    return [    
        new CoveUpgradeBase(0, <CoveUpgradeModel>{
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
            "index": 0,
            "page": 0,
            "name": new GameText("Opal_Find"),
            "description": new GameText("Get_+1_opal_to_invest_into_Villagers!"),
            "bonusPerLevel": 1,
            "costBase": 7.5,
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
        new CoveUpgradeBase(1, <CoveUpgradeModel>{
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
            "index": 1,
            "page": 0,
            "name": new GameText("Slop_Drop"),
            "description": new GameText("Boost_Drop_Rate_here_in_The_Cove_by_{%"),
            "bonusPerLevel": 15,
            "costBase": 1.35,
            "dollarCurve": {
                "kind": "cheaper",
                "per": 15,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new CoveUpgradeBase(2, <CoveUpgradeModel>{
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
            "index": 2,
            "page": 0,
            "name": new GameText("Reslime"),
            "description": new GameText("Increase_Crystal_Glunko_respawn_rate_by_+{%"),
            "bonusPerLevel": 2,
            "costBase": 2.5,
            "dollarCurve": {
                "kind": "cheaper",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new CoveUpgradeBase(3, <CoveUpgradeModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 8,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 3,
            "page": 0,
            "name": new GameText("Droplier"),
            "description": new GameText("Mulitply_Drop_Rate_here_in_this_Cove_by_}x"),
            "bonusPerLevel": 8,
            "costBase": 1.55,
            "dollarCurve": {
                "kind": "cheaper",
                "per": 8,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new CoveUpgradeBase(4, <CoveUpgradeModel>{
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
            "index": 4,
            "page": 0,
            "name": new GameText("Killionaire"),
            "description": new GameText("+{%_DR_here_in_The_Cove_per_POW_10_Glunko_kills"),
            "bonusPerLevel": 3,
            "costBase": 1.6,
            "dollarCurve": {
                "kind": "cheaper",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new CoveUpgradeBase(5, <CoveUpgradeModel>{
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
            "index": 5,
            "page": 0,
            "name": new GameText("Insta-Ribbon"),
            "description": new GameText("Get_a_Rank_15_Ribbon_for_Cooking,_instantly!"),
            "bonusPerLevel": 1,
            "costBase": 5,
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
        new CoveUpgradeBase(6, <CoveUpgradeModel>{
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
            "index": 6,
            "page": 0,
            "name": new GameText("Big_Hit_Multkill"),
            "description": new GameText("Boost_your_Multikill_Per_Dmg_Tier_here_to_{%"),
            "bonusPerLevel": 1,
            "costBase": 2,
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
        new CoveUpgradeBase(7, <CoveUpgradeModel>{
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
            "index": 7,
            "page": 0,
            "name": new GameText("Active_Drops"),
            "description": new GameText("Decrease_the_cost_of_all_upgrades_here_by_$%"),
            "bonusPerLevel": 3,
            "costBase": 1.5,
            "dollarCurve": {
                "kind": "cheaper",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new CoveUpgradeBase(8, <CoveUpgradeModel>{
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
            "index": 8,
            "page": 0,
            "name": new GameText("Sleepy_Drops"),
            "description": new GameText("Boost_AFK_Gains_rate_here_by_+{%"),
            "bonusPerLevel": 1,
            "costBase": 1.75,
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
        new CoveUpgradeBase(9, <CoveUpgradeModel>{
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
            "page": 0,
            "name": new GameText("One_Big_Blue"),
            "description": new GameText("}x_Drop_Value_for_your_specified_blue_shape"),
            "bonusPerLevel": 10,
            "costBase": 1.45,
            "dollarCurve": {
                "kind": "cheaper",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new CoveUpgradeBase(10, <CoveUpgradeModel>{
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
            "index": 10,
            "page": 0,
            "name": new GameText("Blue_Collector"),
            "description": new GameText("+{%_DR_here,_per_digit_of_Blue_Shapes_owned"),
            "bonusPerLevel": 1,
            "costBase": 1.85,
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
        new CoveUpgradeBase(11, <CoveUpgradeModel>{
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
            "index": 11,
            "page": 0,
            "name": new GameText("Researchy"),
            "description": new GameText("}x_Research_EXP_gain_for_outside_this_cove"),
            "bonusPerLevel": 1,
            "costBase": 1.25,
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
        new CoveUpgradeBase(12, <CoveUpgradeModel>{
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
            "index": 12,
            "page": 1,
            "name": new GameText("Droplier+"),
            "description": new GameText("Mulitply_Drop_Rate_here_in_this_Cove_by_}x"),
            "bonusPerLevel": 25,
            "costBase": 1.7,
            "dollarCurve": {
                "kind": "cheaper",
                "per": 25,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new CoveUpgradeBase(13, <CoveUpgradeModel>{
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
            "index": 13,
            "page": 1,
            "name": new GameText("Sleepy_Drops+"),
            "description": new GameText("Boost_AFK_Gains_rate_here_by_+{%"),
            "bonusPerLevel": 3,
            "costBase": 2,
            "dollarCurve": {
                "kind": "cheaper",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new CoveUpgradeBase(14, <CoveUpgradeModel>{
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
            "index": 14,
            "page": 1,
            "name": new GameText("Cavernicus"),
            "description": new GameText("Earn_}x_more_resources_from_all_caverns"),
            "bonusPerLevel": 10,
            "costBase": 3,
            "dollarCurve": {
                "kind": "cheaper",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new CoveUpgradeBase(15, <CoveUpgradeModel>{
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
            "index": 15,
            "page": 1,
            "name": new GameText("Multikill"),
            "description": new GameText("Boost_base_Multikill_here_by_+{%"),
            "bonusPerLevel": 100,
            "costBase": 1.75,
            "dollarCurve": {
                "kind": "cheaper",
                "per": 100,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new CoveUpgradeBase(16, <CoveUpgradeModel>{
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
            "index": 16,
            "page": 1,
            "name": new GameText("One_Big_Purp"),
            "description": new GameText("}x_Drop_Value_for_your_specified_purp_shape"),
            "bonusPerLevel": 10,
            "costBase": 1.45,
            "dollarCurve": {
                "kind": "cheaper",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new CoveUpgradeBase(17, <CoveUpgradeModel>{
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
            "index": 17,
            "page": 1,
            "name": new GameText("Slop_Drop+"),
            "description": new GameText("Boost_Drop_Rate_here_by_+{%"),
            "bonusPerLevel": 25,
            "costBase": 1.35,
            "dollarCurve": {
                "kind": "cheaper",
                "per": 25,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new CoveUpgradeBase(18, <CoveUpgradeModel>{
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
            "index": 18,
            "page": 1,
            "name": new GameText("Rich_Get_Rich"),
            "description": new GameText("Boost_DR_here_by_+{%_per_POW_10_normal_DR"),
            "bonusPerLevel": 2,
            "costBase": 3,
            "dollarCurve": {
                "kind": "cheaper",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new CoveUpgradeBase(19, <CoveUpgradeModel>{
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
            "index": 19,
            "page": 1,
            "name": new GameText("DeEmGe"),
            "description": new GameText("Boost_Total_Damage_for_all_chars_by_}x"),
            "bonusPerLevel": 1,
            "costBase": 1.5,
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
        new CoveUpgradeBase(20, <CoveUpgradeModel>{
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
            "index": 20,
            "page": 1,
            "name": new GameText("Grandioso"),
            "description": new GameText("Boost_Grand_Discovery_Chance_in_Spelunking_by_}x"),
            "bonusPerLevel": 5,
            "costBase": 1.12,
            "dollarCurve": {
                "kind": "cheaper",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new CoveUpgradeBase(21, <CoveUpgradeModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 150,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "index": 21,
            "page": 1,
            "name": new GameText("Slop_Drop++"),
            "description": new GameText("Boost_Drop_Rate_here_in_Cavern_18_by_{%"),
            "bonusPerLevel": 150,
            "costBase": 1.4,
            "dollarCurve": {
                "kind": "cheaper",
                "per": 150,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new CoveUpgradeBase(22, <CoveUpgradeModel>{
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
            "index": 22,
            "page": 1,
            "name": new GameText("Purp_Collector"),
            "description": new GameText("+{%_DR_here,_per_digit_of_Purp_Shapes_owned"),
            "bonusPerLevel": 2,
            "costBase": 1.95,
            "dollarCurve": {
                "kind": "cheaper",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            }
        }),
        new CoveUpgradeBase(23, <CoveUpgradeModel>{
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
            "index": 23,
            "page": 1,
            "name": new GameText("IDK_Broh"),
            "description": new GameText("World_7_Skill_3_my_man,_not_yet."),
            "bonusPerLevel": 1,
            "costBase": 5,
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
        })    
]
}
