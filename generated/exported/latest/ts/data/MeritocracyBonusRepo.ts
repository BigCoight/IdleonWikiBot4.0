import { GameText } from '../model/gameText';
import { MeritocracyBonusModel } from '../model/meritocracyBonusModel';

export class MeritocracyBonusBase { constructor(public index: number, public data: MeritocracyBonusModel) { } }



export const initMeritocracyBonusRepo = () => {
    return [    
        new MeritocracyBonusBase(0, <MeritocracyBonusModel>{
            "index": 0,
            "description": new GameText("Multiplies_everything_in_the_game_by_1.00x"),
            "bonus": 0
        }),
        new MeritocracyBonusBase(1, <MeritocracyBonusModel>{
            "index": 1,
            "description": new GameText("Multiplies_all_Gaming_Bits_gained_by_}x"),
            "bonus": 700
        }),
        new MeritocracyBonusBase(2, <MeritocracyBonusModel>{
            "index": 2,
            "description": new GameText("Multiplies_your_chance_to_get_Double_Snail_Mail_each_day_by_}x"),
            "bonus": 150
        }),
        new MeritocracyBonusBase(3, <MeritocracyBonusModel>{
            "index": 3,
            "description": new GameText("Kattlekruk_gives_}x_more_Bubble_LVs_than_normal_each_day"),
            "bonus": 200
        }),
        new MeritocracyBonusBase(4, <MeritocracyBonusModel>{
            "index": 4,
            "description": new GameText("Multiplies_how_many_Shiny_Critters_you_get_from_Trapping_by_}x"),
            "bonus": 400
        }),
        new MeritocracyBonusBase(5, <MeritocracyBonusModel>{
            "index": 5,
            "description": new GameText("Multiplies_your_Total_Damage_dealt_to_monsters_by_}x"),
            "bonus": 200
        }),
        new MeritocracyBonusBase(6, <MeritocracyBonusModel>{
            "index": 6,
            "description": new GameText("Multiplies_all_the_Jade_your_ninja_twins_find_by_}x"),
            "bonus": 900
        }),
        new MeritocracyBonusBase(7, <MeritocracyBonusModel>{
            "index": 7,
            "description": new GameText("Multiplies_your_Monument_Reward_Multi_by_}x"),
            "bonus": 200
        }),
        new MeritocracyBonusBase(8, <MeritocracyBonusModel>{
            "index": 8,
            "description": new GameText("Multiplies_your_total_Palette_Luck_in_Gaming_by_}x"),
            "bonus": 200
        }),
        new MeritocracyBonusBase(9, <MeritocracyBonusModel>{
            "index": 9,
            "description": new GameText("The_Bonus_Ballo..._ugh,_THAT_guy..._the_Bonus_Ballot's_stuff_is_like_}x_more_or_whatever..."),
            "bonus": 100
        }),
        new MeritocracyBonusBase(10, <MeritocracyBonusModel>{
            "index": 10,
            "description": new GameText("Multiplies_Skill_EXP_gain_by_}x"),
            "bonus": 125
        }),
        new MeritocracyBonusBase(11, <MeritocracyBonusModel>{
            "index": 11,
            "description": new GameText("You_get_}x_more_Ribbons_added_to_your_Ribbon_Shelf_every_day"),
            "bonus": 100
        }),
        new MeritocracyBonusBase(12, <MeritocracyBonusModel>{
            "index": 12,
            "description": new GameText("Multiplies_Feather_and_Fish_production_Rate_by_}x_for_your_friends_Orion_and_Poppy"),
            "bonus": 9900
        }),
        new MeritocracyBonusBase(13, <MeritocracyBonusModel>{
            "index": 13,
            "description": new GameText("Your_Beryllium_atom_creates_}x_more_PO_Boxes_each_day_while_still_using_up_just_1_Silver_Pen"),
            "bonus": 200
        }),
        new MeritocracyBonusBase(14, <MeritocracyBonusModel>{
            "index": 14,
            "description": new GameText("All_material_costs_for_upgrading_Stamp_Max_LV_are_}x_lower"),
            "bonus": 100
        }),
        new MeritocracyBonusBase(15, <MeritocracyBonusModel>{
            "index": 15,
            "description": new GameText("You're_guaranteed_}x_more_Crystal_Mobs_than_normal_to_start_each_day"),
            "bonus": 100
        }),
        new MeritocracyBonusBase(16, <MeritocracyBonusModel>{
            "index": 16,
            "description": new GameText("Get_}x_more_Worship_PTS_while_playing_Tower_Defence"),
            "bonus": 100
        }),
        new MeritocracyBonusBase(17, <MeritocracyBonusModel>{
            "index": 17,
            "description": new GameText("Stamina_Regeneration_Rate_in_Spelunking_is_}x_faster"),
            "bonus": 200
        }),
        new MeritocracyBonusBase(18, <MeritocracyBonusModel>{
            "index": 18,
            "description": new GameText("Multiplies_the_chance_for_Killroy_Skulls_to_drop_by_}x"),
            "bonus": 200
        }),
        new MeritocracyBonusBase(19, <MeritocracyBonusModel>{
            "index": 19,
            "description": new GameText("When_you_claim_48hrs_or_less_of_AFK_gains_on_a_Masterclass,_you_get_}x_more_AFK_items"),
            "bonus": 200
        }),
        new MeritocracyBonusBase(20, <MeritocracyBonusModel>{
            "index": 20,
            "description": new GameText("All_of_your_Vials_give_}x_higher_bonuses_than_normal"),
            "bonus": 50
        }),
        new MeritocracyBonusBase(21, <MeritocracyBonusModel>{
            "index": 21,
            "description": new GameText("All_of_your_Sigils_give_}x_higher_bonuses_than_normal"),
            "bonus": 40
        }),
        new MeritocracyBonusBase(22, <MeritocracyBonusModel>{
            "index": 22,
            "description": new GameText("All_of_your_Starsigns_give_}x_higher_bonuses_than_normal"),
            "bonus": 60
        }),
        new MeritocracyBonusBase(23, <MeritocracyBonusModel>{
            "index": 23,
            "description": new GameText("All_of_your_Slab_give_}x_higher_bonuses_than_normal"),
            "bonus": 30
        }),
        new MeritocracyBonusBase(24, <MeritocracyBonusModel>{
            "index": 24,
            "description": new GameText("Your_Brain_Coral_gives_}x_more_daily_LVs_for_your_Grind_Time_bubble"),
            "bonus": 200
        }),
        new MeritocracyBonusBase(25, <MeritocracyBonusModel>{
            "index": 25,
            "description": new GameText("All_masterclasses_find_}x_more_Bones,_Dust,_and_Tachyons"),
            "bonus": 200
        }),
        new MeritocracyBonusBase(26, <MeritocracyBonusModel>{
            "index": 26,
            "description": new GameText("All_of_your_Statues_give_}x_higher_bonuses_than_normal"),
            "bonus": 50
        }),
        new MeritocracyBonusBase(27, <MeritocracyBonusModel>{
            "index": 27,
            "description": new GameText("Multiplies_Class_EXP_gain_by_}x"),
            "bonus": 150
        })    
]
}
