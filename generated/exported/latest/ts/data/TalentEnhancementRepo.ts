import { GameText } from '../model/gameText';
import { TalentEnhancementModel } from '../model/talentEnhancementModel';

export class TalentEnhancementBase { constructor(public index: number, public data: TalentEnhancementModel) { } }



export const initTalentEnhancementRepo = () => {
    return [    
        new TalentEnhancementBase(0, <TalentEnhancementModel>{
            "talent": 35,
            "description": new GameText("Lucky_Charms_also_gives_you_Skill_EXP_equal_to_the_Class_EXP_that_LUK_gives_you,_which_is_}%")
        }),
        new TalentEnhancementBase(1, <TalentEnhancementModel>{
            "talent": 42,
            "description": new GameText("Left_Hand_of_Learning_also_applies_for_you,_and_gives_double_its_bonus_to_you_specifically.")
        }),
        new TalentEnhancementBase(2, <TalentEnhancementModel>{
            "talent": 43,
            "description": new GameText("Right_Hand_of_Action_also_applies_for_you,_and_gives_double_its_bonus_to_you_specifically.")
        }),
        new TalentEnhancementBase(3, <TalentEnhancementModel>{
            "talent": 49,
            "description": new GameText(">")
        }),
        new TalentEnhancementBase(4, <TalentEnhancementModel>{
            "talent": 79,
            "description": new GameText("Sleepin_on_the_Job_also_counts_for_Skilling_AFK_Gains_rate,_as_opposed_to_just_Fighting_AFK_Gains.")
        }),
        new TalentEnhancementBase(5, <TalentEnhancementModel>{
            "talent": 146,
            "description": new GameText("Apocalypse_Chow_now_has_'Super_Chows'_at_100M_Blood_Berserker_kills._Each_one_gives_1.1x_cooking_spd_on_all_characters._{")
        }),
        new TalentEnhancementBase(6, <TalentEnhancementModel>{
            "talent": 165,
            "description": new GameText("Knightly_Disciple_lasts_20_sec_longer_than_normal.")
        }),
        new TalentEnhancementBase(7, <TalentEnhancementModel>{
            "talent": 318,
            "description": new GameText("Plunderous_mobs_spawn_twice_as_often._Also,_if_your_flag_has_more_than_100_coins,_you_get_a_guaranteed_Plunder_Mob_at_the_cost_of_25_coins.")
        }),
        new TalentEnhancementBase(8, <TalentEnhancementModel>{
            "talent": 362,
            "description": new GameText("+25_Max_to_whale_summons,_and_+500px_range._Also,_all_Beast_Master_kills_have_a_50%_chance_to_reduce_incubator_time_by_3_sec.")
        }),
        new TalentEnhancementBase(9, <TalentEnhancementModel>{
            "talent": 497,
            "description": new GameText("Radiant_Chainbolt_loses_less_dmg_every_bounce._More_specifically,_it_does_15%_less_dmg_per_bounce_instead_of_25%_less_per_bounce.")
        }),
        new TalentEnhancementBase(10, <TalentEnhancementModel>{
            "talent": 536,
            "description": new GameText("Green_Tube_now_boosts_'All_Skill_Exp'_instead_of_just_Lab_Exp_for_all_players_to_the_left.")
        })    
]
}
