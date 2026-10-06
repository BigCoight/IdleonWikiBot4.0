import { CoralKidUpgradeModel } from '../model/coralKidUpgradeModel';
import { GameText } from '../model/gameText';
import { KidBonusModel } from '../model/kidBonusModel';

export class CoralKidUpgradeBase { constructor(public index: number, public data: CoralKidUpgradeModel) { } }



export const initCoralKidUpgradeRepo = () => {
    return [    
        new CoralKidUpgradeBase(0, <CoralKidUpgradeModel>{
            "index": 0,
            "description": new GameText("Lets_you_click_the_volcano,_linking_the_divinity_of_your_choice_to_ALL_players!_Also,_+{%_Divinity_EXP_gain_for_all!"),
            "costGrowth": 1.1,
            "bonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 10,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": ""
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
                    "round": ""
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
                    "round": ""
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
                    "round": ""
                },
                "kind": "linear",
                "per": 1,
                "most": undefined,
                "half": undefined
            },
            "unlockLevel": 1250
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
                    "round": ""
                },
                "kind": "linear",
                "per": 2,
                "most": undefined,
                "half": undefined
            },
            "unlockLevel": 1700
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
                    "round": ""
                },
                "kind": "curve",
                "per": undefined,
                "most": 100,
                "half": 40
            },
            "unlockLevel": 2200
        })    
]
}
