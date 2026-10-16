import { CoralKidUpgradeModel } from '../model/coralKidUpgradeModel';
import { GameText } from '../model/gameText';
import { KidBonusModel } from '../model/kidBonusModel';

export class CoralKidUpgradeBase { constructor(public index: number, public data: CoralKidUpgradeModel) { } }



export const initCoralKidUpgradeRepo = () => {
    return [    
        new CoralKidUpgradeBase(0, <CoralKidUpgradeModel>{
            "index": 0,
            "description": new GameText("Lets_you_click_the_volcano,_linking_the_divinity_of_your_choice_to_ALL_players!_Also,_}x_Divinity_EXP_gain_for_all!"),
            "costGrowth": undefined,
            "bonus": undefined,
            "unlockLevel": undefined
        }),
        new CoralKidUpgradeBase(1, <CoralKidUpgradeModel>{
            "index": 1,
            "description": new GameText("The_Max_Level_of_the_''Blessing''_upgrade_for_each_@_Divinity_is_+{_levels_higher!"),
            "costGrowth": undefined,
            "bonus": undefined,
            "unlockLevel": undefined
        }),
        new CoralKidUpgradeBase(2, <CoralKidUpgradeModel>{
            "index": 2,
            "description": new GameText("God_Rank_now_also_gives_}x_Class_EXP_to_all_players!_@_Total_Bonus:$x_Class_EXP"),
            "costGrowth": undefined,
            "bonus": undefined,
            "unlockLevel": undefined
        }),
        new CoralKidUpgradeBase(3, <CoralKidUpgradeModel>{
            "index": 3,
            "description": new GameText("Divinity_Skill_Lv_boosts_Minor_Link_Bonuses_a_bit_more!_@_(Your_Divinity_LV_of_$_boosts_Minor_Link_Bonuses_by_^x)"),
            "costGrowth": undefined,
            "bonus": undefined,
            "unlockLevel": undefined
        }),
        new CoralKidUpgradeBase(4, <CoralKidUpgradeModel>{
            "index": 4,
            "description": new GameText("Boosts_Divinity_PTS_gain_by_+{%_per_Coral_Reef_upgrade!_Total_Bonus:+$%_Divinity_PTS"),
            "costGrowth": undefined,
            "bonus": undefined,
            "unlockLevel": undefined
        }),
        new CoralKidUpgradeBase(5, <CoralKidUpgradeModel>{
            "index": 5,
            "description": new GameText("You_now_generate_{%_more_Daily_Coral_for_the_Coral_Reef_back_in_W7_town!"),
            "costGrowth": undefined,
            "bonus": undefined,
            "unlockLevel": undefined
        }),
        new CoralKidUpgradeBase(6, <CoralKidUpgradeModel>{
            "index": 6,
            "description": new GameText("You_can_Transmute_Divinity_PTS_into_Singularity_Spirals!_Get_Time_Elapse_by_claiming_Divinity_AFK._Also,_}x_Div_PTS"),
            "costGrowth": undefined,
            "bonus": undefined,
            "unlockLevel": undefined
        }),
        new CoralKidUpgradeBase(7, <CoralKidUpgradeModel>{
            "index": 7,
            "description": new GameText("The_base_value_of_the_Transmute,_which_is_based_on_how_many_Divinity_PTS_you_have,_is_now_}x_higher!"),
            "costGrowth": undefined,
            "bonus": undefined,
            "unlockLevel": undefined
        }),
        new CoralKidUpgradeBase(8, <CoralKidUpgradeModel>{
            "index": 8,
            "description": new GameText("Your_Divinity_EXP_gain_for_all_characters_is_boosted_by_a_staggering_}x"),
            "costGrowth": undefined,
            "bonus": undefined,
            "unlockLevel": undefined
        }),
        new CoralKidUpgradeBase(9, <CoralKidUpgradeModel>{
            "index": 9,
            "description": new GameText("You_now_get_Time_Elapsed_when_claiming_any_AFK_Gains,_not_just_from_Divinity_skill!_However,_you_only_get_$%_as_many_hours."),
            "costGrowth": undefined,
            "bonus": undefined,
            "unlockLevel": undefined
        }),
        new CoralKidUpgradeBase(10, <CoralKidUpgradeModel>{
            "index": 10,
            "description": new GameText("Boosts_your_Lumi_hourly_gain_over_at_the_Luminous_Menagerie_by_a_massive_}x"),
            "costGrowth": undefined,
            "bonus": undefined,
            "unlockLevel": undefined
        }),
        new CoralKidUpgradeBase(11, <CoralKidUpgradeModel>{
            "index": 11,
            "description": new GameText("Each_God_Rank_above_25_now_also_gives_}x_DMG_to_all_players!_Total_Bonus:$x_DMG_Multi"),
            "costGrowth": undefined,
            "bonus": undefined,
            "unlockLevel": undefined
        })    
]
}
