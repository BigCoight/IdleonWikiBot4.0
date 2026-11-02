import { CoralKidUpgradeModel } from '../model/coralKidUpgradeModel';
import { GameText } from '../model/gameText';
import { KidBonusModel } from '../model/kidBonusModel';

export class CoralKidUpgradeBase { constructor(public index: number, public data: CoralKidUpgradeModel) { } }



export const initCoralKidUpgradeRepo = () => {
    return [    
        new CoralKidUpgradeBase(0, <CoralKidUpgradeModel>{
            "index": 0,
            "description": new GameText("Lets_you_click_the_volcano,_linking_the_divinity_of_your_choice_to_ALL_players!_Also,_}x_Divinity_EXP_gain_for_all!"),
            "costGrowth": 1.1,
            "bonus": {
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
                "kind": "linear",
                "per": 10,
                "most": undefined,
                "half": undefined
            },
            "unlockLevel": 0
        }),
        new CoralKidUpgradeBase(1, <CoralKidUpgradeModel>{
            "index": 1,
            "description": new GameText("The_Max_Level_of_the_''Blessing''_upgrade_for_each_@_Divinity_is_+{_levels_higher!"),
            "costGrowth": 1.25,
            "bonus": {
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
                "kind": "linear",
                "per": 2,
                "most": undefined,
                "half": undefined
            },
            "unlockLevel": 600
        }),
        new CoralKidUpgradeBase(2, <CoralKidUpgradeModel>{
            "index": 2,
            "description": new GameText("God_Rank_now_also_gives_}x_Class_EXP_to_all_players!_@_Total_Bonus:$x_Class_EXP"),
            "costGrowth": 1.1,
            "bonus": {
                "bonusCurve": {
                    "kind": "decay",
                    "per": 0,
                    "base": 0,
                    "every": 0,
                    "x1": 20,
                    "x2": 25,
                    "round": "",
                    "formula": ""
                },
                "kind": "curve",
                "per": undefined,
                "most": 20,
                "half": 25
            },
            "unlockLevel": 900
        }),
        new CoralKidUpgradeBase(3, <CoralKidUpgradeModel>{
            "index": 3,
            "description": new GameText("Divinity_Skill_Lv_boosts_Minor_Link_Bonuses_a_bit_more!_@_(Your_Divinity_LV_of_$_boosts_Minor_Link_Bonuses_by_^x)"),
            "costGrowth": 1.1,
            "bonus": {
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
                "kind": "linear",
                "per": 1,
                "most": undefined,
                "half": undefined
            },
            "unlockLevel": 1200
        }),
        new CoralKidUpgradeBase(4, <CoralKidUpgradeModel>{
            "index": 4,
            "description": new GameText("Boosts_Divinity_PTS_gain_by_+{%_per_Coral_Reef_upgrade!_Total_Bonus:+$%_Divinity_PTS"),
            "costGrowth": 1.1,
            "bonus": {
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
                "kind": "linear",
                "per": 2,
                "most": undefined,
                "half": undefined
            },
            "unlockLevel": 1500
        }),
        new CoralKidUpgradeBase(5, <CoralKidUpgradeModel>{
            "index": 5,
            "description": new GameText("You_now_generate_{%_more_Daily_Coral_for_the_Coral_Reef_back_in_W7_town!"),
            "costGrowth": 1.1,
            "bonus": {
                "bonusCurve": {
                    "kind": "decay",
                    "per": 0,
                    "base": 0,
                    "every": 0,
                    "x1": 100,
                    "x2": 40,
                    "round": "",
                    "formula": ""
                },
                "kind": "curve",
                "per": undefined,
                "most": 100,
                "half": 40
            },
            "unlockLevel": 1750
        }),
        new CoralKidUpgradeBase(6, <CoralKidUpgradeModel>{
            "index": 6,
            "description": new GameText("You_can_Transmute_Divinity_PTS_into_Singularity_Spirals!_Get_Time_Elapse_by_claiming_Divinity_AFK._Also,_}x_Div_PTS"),
            "costGrowth": 1.13,
            "bonus": {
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
                "kind": "linear",
                "per": 100,
                "most": undefined,
                "half": undefined
            },
            "unlockLevel": 500
        }),
        new CoralKidUpgradeBase(7, <CoralKidUpgradeModel>{
            "index": 7,
            "description": new GameText("The_base_value_of_the_Transmute,_which_is_based_on_how_many_Divinity_PTS_you_have,_is_now_}x_higher!"),
            "costGrowth": 1.13,
            "bonus": {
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
                "kind": "linear",
                "per": 10,
                "most": undefined,
                "half": undefined
            },
            "unlockLevel": 3000
        }),
        new CoralKidUpgradeBase(8, <CoralKidUpgradeModel>{
            "index": 8,
            "description": new GameText("Your_Divinity_EXP_gain_for_all_characters_is_boosted_by_a_staggering_}x"),
            "costGrowth": 1.13,
            "bonus": {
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
                "kind": "linear",
                "per": 50,
                "most": undefined,
                "half": undefined
            },
            "unlockLevel": 5000
        }),
        new CoralKidUpgradeBase(9, <CoralKidUpgradeModel>{
            "index": 9,
            "description": new GameText("You_now_get_Time_Elapsed_when_claiming_any_AFK_Gains,_not_just_from_Divinity_skill!_However,_you_only_get_$%_as_many_hours."),
            "costGrowth": 1.13,
            "bonus": {
                "bonusCurve": {
                    "kind": "decay",
                    "per": 0,
                    "base": 0,
                    "every": 0,
                    "x1": 125,
                    "x2": 100,
                    "round": "",
                    "formula": ""
                },
                "kind": "curve",
                "per": undefined,
                "most": 125,
                "half": 100
            },
            "unlockLevel": 8000
        }),
        new CoralKidUpgradeBase(10, <CoralKidUpgradeModel>{
            "index": 10,
            "description": new GameText("Boosts_your_Lumi_hourly_gain_over_at_the_Luminous_Menagerie_by_a_massive_}x"),
            "costGrowth": 1.85,
            "bonus": {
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
                "kind": "linear",
                "per": 5,
                "most": undefined,
                "half": undefined
            },
            "unlockLevel": 10000
        }),
        new CoralKidUpgradeBase(11, <CoralKidUpgradeModel>{
            "index": 11,
            "description": new GameText("Each_God_Rank_above_25_now_also_gives_}x_DMG_to_all_players!_Total_Bonus:$x_DMG_Multi"),
            "costGrowth": 1.85,
            "bonus": {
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
                "kind": "linear",
                "per": 1,
                "most": undefined,
                "half": undefined
            },
            "unlockLevel": 12000
        })    
]
}
