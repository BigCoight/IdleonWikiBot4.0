import { CoralKidUpgradeModel } from '../model/coralKidUpgradeModel';
import { GameText } from '../model/gameText';

export class CoralKidUpgradeBase { constructor(public index: number, public data: CoralKidUpgradeModel) { } }



export const initCoralKidUpgradeRepo = () => {
    return [    
        new CoralKidUpgradeBase(0, <CoralKidUpgradeModel>{
            "index": 0,
            "description": new GameText("Lets_you_click_the_volcano,_linking_the_divinity_of_your_choice_to_ALL_players!_Also,_+{%_Divinity_EXP_gain_for_all!")
        }),
        new CoralKidUpgradeBase(1, <CoralKidUpgradeModel>{
            "index": 1,
            "description": new GameText("The_Max_Level_of_the_''Blessing''_upgrade_for_each_@_Divinity_is_+{_levels_higher!")
        }),
        new CoralKidUpgradeBase(2, <CoralKidUpgradeModel>{
            "index": 2,
            "description": new GameText("God_Rank_now_also_gives_}x_Class_EXP_to_all_players!_@_Total_Bonus:$x_Class_EXP")
        }),
        new CoralKidUpgradeBase(3, <CoralKidUpgradeModel>{
            "index": 3,
            "description": new GameText("Divinity_Skill_Lv_boosts_Minor_Link_Bonuses_a_bit_more!_@_(Your_Divinity_LV_of_$_boosts_Minor_Link_Bonuses_by_^x)")
        }),
        new CoralKidUpgradeBase(4, <CoralKidUpgradeModel>{
            "index": 4,
            "description": new GameText("Boosts_Divinity_PTS_gain_by_+{%_per_Coral_Reef_upgrade!_Total_Bonus:+$%_Divinity_PTS")
        }),
        new CoralKidUpgradeBase(5, <CoralKidUpgradeModel>{
            "index": 5,
            "description": new GameText("You_now_generate_{%_more_Daily_Coral_for_the_Coral_Reef_back_in_W7_town!")
        })    
]
}
