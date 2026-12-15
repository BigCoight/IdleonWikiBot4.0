import { GambitBonusModel } from '../model/gambitBonusModel';
import { GameText } from '../model/gameText';

export class GambitBonusBase { constructor(public index: number, public data: GambitBonusModel) { } }



export const initGambitBonusRepo = () => {
    return [    
        new GambitBonusBase(0, <GambitBonusModel>{
            "index": 0,
            "value": 1,
            "growsWithPoints": true,
            "note": new GameText("Press_the_star_button_in_a_summoning_upgrade_to_DOUBLE_it!_Get_more_Gambit_Points_to_get_more_doublers!_You_have_$_left,_and_can_reset_them_at_The_Lamp"),
            "description": new GameText("{_Summoning_Doublers_(TAP_ME)"),
            "choosable": true
        }),
        new GambitBonusBase(1, <GambitBonusModel>{
            "index": 1,
            "value": 1,
            "growsWithPoints": true,
            "note": new GameText("You_know_how_POW_10_works!_You'll_get_an_opal_at_10_total_score,_then_100,_then_1000,_then_10000,_etc..."),
            "description": new GameText("1_Opal_per_POW_10_Points_"),
            "choosable": true
        }),
        new GambitBonusBase(2, <GambitBonusModel>{
            "index": 2,
            "value": 20,
            "growsWithPoints": false,
            "note": new GameText("For_example,_having_a_party_of_4_people_would_give_1.80x_Flurbo_Gain_bonus"),
            "description": new GameText("+{%_Flurbos_per_party_member_"),
            "choosable": true
        }),
        new GambitBonusBase(3, <GambitBonusModel>{
            "index": 3,
            "value": 25,
            "growsWithPoints": true,
            "note": new GameText("This_bonus_INCREASES_the_more_Gambit_Points_you_have!"),
            "description": new GameText("+{%_Resources_from_Caverns_"),
            "choosable": true
        }),
        new GambitBonusBase(4, <GambitBonusModel>{
            "index": 4,
            "value": 20,
            "growsWithPoints": false,
            "note": undefined,
            "description": new GameText("+{%_Upgrade_Stone_Success"),
            "choosable": false
        }),
        new GambitBonusBase(5, <GambitBonusModel>{
            "index": 5,
            "value": 25,
            "growsWithPoints": true,
            "note": new GameText("This_bonus_INCREASES_the_more_Gambit_Points_you_have!"),
            "description": new GameText("}_Essence_Gain_"),
            "choosable": true
        }),
        new GambitBonusBase(6, <GambitBonusModel>{
            "index": 6,
            "value": 35,
            "growsWithPoints": false,
            "note": new GameText("For_example,_if_you_combined_two_T8_ribbons,_theres_a_35%_chance_for_a_T10_instead_of_T9."),
            "description": new GameText("{%_chance_for_2而_ribbon_combine_"),
            "choosable": true
        }),
        new GambitBonusBase(7, <GambitBonusModel>{
            "index": 7,
            "value": 10,
            "growsWithPoints": true,
            "note": new GameText("This_bonus_INCREASES_the_more_Gambit_Points_you_have!"),
            "description": new GameText("}_Coins_from_monsters_"),
            "choosable": true
        }),
        new GambitBonusBase(8, <GambitBonusModel>{
            "index": 8,
            "value": 100,
            "growsWithPoints": true,
            "note": new GameText("This_includes_Owl_Feathers_and_Roo_Fish._Also,_this_bonus_INCREASES_the_more_Gambit_Points_you_have!"),
            "description": new GameText("}_gains_from_clickers_"),
            "choosable": true
        }),
        new GambitBonusBase(9, <GambitBonusModel>{
            "index": 9,
            "value": 1,
            "growsWithPoints": false,
            "note": new GameText("Trim_Slot_means_the_gold_Trimmed_Construction_slot,_and_Wiz_means_Wizard_Towers_in_Construction."),
            "description": new GameText("+1_Trim_Slot_and_+100_Wiz_Max_LV_"),
            "choosable": true
        }),
        new GambitBonusBase(10, <GambitBonusModel>{
            "index": 10,
            "value": 1,
            "growsWithPoints": false,
            "note": undefined,
            "description": new GameText("2而_extra_Snail_Mail_every_day"),
            "choosable": false
        }),
        new GambitBonusBase(11, <GambitBonusModel>{
            "index": 11,
            "value": 25,
            "growsWithPoints": true,
            "note": new GameText("This_bonus_INCREASES_the_more_Gambit_Points_you_have!"),
            "description": new GameText("}_Ninja_Stealth_"),
            "choosable": true
        }),
        new GambitBonusBase(12, <GambitBonusModel>{
            "index": 12,
            "value": 1,
            "growsWithPoints": false,
            "note": undefined,
            "description": new GameText("2而_Extra_Bones_on_Deathbringer"),
            "choosable": false
        }),
        new GambitBonusBase(13, <GambitBonusModel>{
            "index": 13,
            "value": 1,
            "growsWithPoints": false,
            "note": undefined,
            "description": new GameText("2而_daily_particle_bubble_upg"),
            "choosable": false
        }),
        new GambitBonusBase(14, <GambitBonusModel>{
            "index": 14,
            "value": 250,
            "growsWithPoints": false,
            "note": new GameText("Spelunking_is_a_World_7_skill"),
            "description": new GameText("+{%_Spelunking_EXP_Gain"),
            "choosable": false
        }),
        new GambitBonusBase(15, <GambitBonusModel>{
            "index": 15,
            "value": 3,
            "growsWithPoints": false,
            "note": new GameText("Research_is_a_World_7_skill"),
            "description": new GameText("+{%_Research_AFK_Gains_rate"),
            "choosable": false
        }),
        new GambitBonusBase(16, <GambitBonusModel>{
            "index": 16,
            "value": 1,
            "growsWithPoints": false,
            "note": undefined,
            "description": new GameText("World_7_bonus..._what_will_it_be...?"),
            "choosable": false
        }),
        new GambitBonusBase(17, <GambitBonusModel>{
            "index": 17,
            "value": 1,
            "growsWithPoints": false,
            "note": undefined,
            "description": new GameText("World_8_bonus..._what_will_it_be...?"),
            "choosable": false
        }),
        new GambitBonusBase(18, <GambitBonusModel>{
            "index": 18,
            "value": 1,
            "growsWithPoints": false,
            "note": undefined,
            "description": new GameText("World_8_bonus..._what_will_it_be...?"),
            "choosable": false
        })    
]
}
