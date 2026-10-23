import { GameText } from '../model/gameText';
import { MenagerieUnlockModel } from '../model/menagerieUnlockModel';

export class MenagerieUnlockBase { constructor(public index: number, public data: MenagerieUnlockModel) { } }



export const initMenagerieUnlockRepo = () => {
    return [    
        new MenagerieUnlockBase(0, <MenagerieUnlockModel>{
            "position": 0,
            "text": new GameText("You_can_now_find_the_Verisimilitude_Artifacts"),
            "hover": new GameText("This_is_a_new_Sailing_Artifact_Tier!_It_now_goes_Ancient,_Eldritch,_Sovereign,_Omnipotent,_Transcendent,_then_Verisimilitude!"),
            "cost": 10,
            "rank": 1,
            "odds": undefined
        }),
        new MenagerieUnlockBase(1, <MenagerieUnlockModel>{
            "position": 1,
            "text": new GameText("Spelunking_Caverns_get_a_Shortcut_every_50_Depths"),
            "hover": new GameText("Shortcut_are_for_normal_mode_only,_not_Manic_mode!"),
            "cost": 27,
            "rank": 2,
            "odds": undefined
        }),
        new MenagerieUnlockBase(2, <MenagerieUnlockModel>{
            "position": 2,
            "text": new GameText("Unlock_Singularity_Mode_for_the_Coral_Kid"),
            "hover": new GameText("The_Coral_Kid_can_now_turn_Divinity_PTS_into_Singularity_Spirals_for_new_upgrades!_Remember_to_drop_the_Fishbowl_on_him_if_you_haven't_already!"),
            "cost": 82,
            "rank": 3,
            "odds": undefined
        }),
        new MenagerieUnlockBase(3, <MenagerieUnlockModel>{
            "position": 3,
            "text": new GameText("Unlock_the_Pink_Jellyfish_within_the_Menagerie"),
            "hover": new GameText("The_Menagerie_is_located_in_the_Molten_Edge_map,_15_maps_away_from_town!"),
            "cost": 259,
            "rank": 4,
            "odds": undefined
        }),
        new MenagerieUnlockBase(4, <MenagerieUnlockModel>{
            "position": 4,
            "text": new GameText("New_Musselini_Upgrades_at_The_Clamworks"),
            "hover": undefined,
            "cost": 793,
            "rank": 5,
            "odds": undefined
        }),
        new MenagerieUnlockBase(5, <MenagerieUnlockModel>{
            "position": 5,
            "text": new GameText("Unlock_the_Blue_Jellyfish_within_the_Menagerie"),
            "hover": new GameText("The_Menagerie_is_located_in_the_Molten_Edge_map,_15_maps_away_from_town!"),
            "cost": 2315,
            "rank": 6,
            "odds": undefined
        }),
        new MenagerieUnlockBase(6, <MenagerieUnlockModel>{
            "position": 6,
            "text": new GameText("Mobs_drop_Omega_Arcade_Balls,_1_in_$_chance"),
            "hover": new GameText("Omega_Balls_SIXTUPLE_the_bonus_of_upgrades_in_the_Gold_Ball_Arcade_Shop!_You_must_upgrade_to_'Super'_first_with_Cosmic_Balls_though!"),
            "cost": 6377,
            "rank": 7,
            "odds": 5000
        }),
        new MenagerieUnlockBase(7, <MenagerieUnlockModel>{
            "position": 7,
            "text": new GameText("Unlock_the_Red_Jellyfish_within_the_Menagerie"),
            "hover": new GameText("The_Menagerie_is_located_in_the_Molten_Edge_map,_15_maps_away_from_town!"),
            "cost": 16565,
            "rank": 9,
            "odds": undefined
        }),
        new MenagerieUnlockBase(8, <MenagerieUnlockModel>{
            "position": 8,
            "text": new GameText("Unlock_the_Crucible_Mode_in_the_Breeding_Arena"),
            "hover": new GameText("This_is_the_Hardmode_version_of_the_Breeding_Arena,_with_enemies_having_more_HP,_dealing_more_DMG,_and_giving_a_NEW_set_of_bonuses!"),
            "cost": 40608,
            "rank": 11,
            "odds": undefined
        }),
        new MenagerieUnlockBase(9, <MenagerieUnlockModel>{
            "position": 9,
            "text": new GameText("Increases_Max_LV_of_the_'Pillar'_Coral_Reef_by_+3"),
            "hover": undefined,
            "cost": 94112,
            "rank": 13,
            "odds": undefined
        }),
        new MenagerieUnlockBase(10, <MenagerieUnlockModel>{
            "position": 10,
            "text": new GameText("Unlock_the_Silver_Jellyfish_within_the_Menagerie"),
            "hover": new GameText("The_Menagerie_is_located_in_the_Molten_Edge_map,_15_maps_away_from_town!"),
            "cost": 206529,
            "rank": 15,
            "odds": undefined
        }),
        new MenagerieUnlockBase(11, <MenagerieUnlockModel>{
            "position": 11,
            "text": new GameText("+10_Max_Shiny_LV_in_Breeding"),
            "hover": new GameText("Each_Shiny_LV_above_20_is_+1_OverLV,_which_multiply_Mob_DMG_and_Shiny_LV_Up_Rate"),
            "cost": 429697,
            "rank": 17,
            "odds": undefined
        }),
        new MenagerieUnlockBase(12, <MenagerieUnlockModel>{
            "position": 12,
            "text": new GameText("Unlock_the_Yellow_Jellyfish_within_the_Menagerie"),
            "hover": new GameText("The_Menagerie_is_located_in_the_Molten_Edge_map,_15_maps_away_from_town!"),
            "cost": 848334,
            "rank": 19,
            "odds": undefined
        }),
        new MenagerieUnlockBase(13, <MenagerieUnlockModel>{
            "position": 13,
            "text": new GameText("Lv.600+_Sailing_Ships_become_Nightmariners"),
            "hover": new GameText("Each_LV_of_a_Nightmariner_above_600_boosts_the_Nightmariner_Bonuses,_shown_in_the_Top-Left_of_the_Sailing_Crew_Tab"),
            "cost": 1590082,
            "rank": 21,
            "odds": undefined
        }),
        new MenagerieUnlockBase(14, <MenagerieUnlockModel>{
            "position": 14,
            "text": new GameText("Adds_2_new_White_Legend_Talents_to_Whallamus"),
            "hover": undefined,
            "cost": 2830132,
            "rank": 23,
            "odds": undefined
        }),
        new MenagerieUnlockBase(15, <MenagerieUnlockModel>{
            "position": 15,
            "text": new GameText("Never_lose_Stim_from_starting_Spelunking_Delves"),
            "hover": undefined,
            "cost": 4782925,
            "rank": 25,
            "odds": undefined
        }),
        new MenagerieUnlockBase(16, <MenagerieUnlockModel>{
            "position": 16,
            "text": new GameText("Adds_a_new_Atom_type_to_the_Atom_Collider"),
            "hover": undefined,
            "cost": 7672542,
            "rank": 27,
            "odds": undefined
        }),
        new MenagerieUnlockBase(17, <MenagerieUnlockModel>{
            "position": 17,
            "text": new GameText("Boosts_max_Flair_LV_of_Statues_to_Elegant"),
            "hover": undefined,
            "cost": 11676373,
            "rank": 29,
            "odds": undefined
        }),
        new MenagerieUnlockBase(18, <MenagerieUnlockModel>{
            "position": 18,
            "text": new GameText("Doubles_the_1st_trait_for_Wizards"),
            "hover": new GameText("During_Worship,_the_first_Trait_you_select_for_each_Wizard_counts_for_DOUBLE,_and_is_shown_in_gold."),
            "cost": 16845275,
            "rank": 31,
            "odds": undefined
        }),
        new MenagerieUnlockBase(19, <MenagerieUnlockModel>{
            "position": 19,
            "text": new GameText("Boost_the_Max_LV_of_various_Legend_Talents"),
            "hover": undefined,
            "cost": 23017008,
            "rank": 33,
            "odds": undefined
        }),
        new MenagerieUnlockBase(20, <MenagerieUnlockModel>{
            "position": 20,
            "text": new GameText("Boost_the_Max_Cooking_LV_by_+10"),
            "hover": undefined,
            "cost": 29753964,
            "rank": 35,
            "odds": undefined
        }),
        new MenagerieUnlockBase(21, <MenagerieUnlockModel>{
            "position": 21,
            "text": new GameText("Boost_the_Max_Tiny_Cog_Tier_to_T11"),
            "hover": new GameText("Each_Tier_is_2x_rarer_than_the_last,_making_a_T11_Tiny_Cog_about_a_1_in_2000_chance!"),
            "cost": 36342829,
            "rank": 37,
            "odds": undefined
        }),
        new MenagerieUnlockBase(22, <MenagerieUnlockModel>{
            "position": 22,
            "text": new GameText("Maize_and_Muffin_Sticker_Bonuses_are_now_Multi"),
            "hover": new GameText("This_means_the_Laissez_Maize_and_Chocotastic_Muffin_now_give_multiplicative_bonuses_instead_of_additive!"),
            "cost": 41884448,
            "rank": 39,
            "odds": undefined
        }),
        new MenagerieUnlockBase(23, <MenagerieUnlockModel>{
            "position": 23,
            "text": new GameText("Unlock_the_Green_Jellyfish_within_the_Menagerie"),
            "hover": new GameText("The_Menagerie_is_located_in_the_Molten_Edge_map,_15_maps_away_from_town!"),
            "cost": 45473550,
            "rank": 41,
            "odds": undefined
        }),
        new MenagerieUnlockBase(24, <MenagerieUnlockModel>{
            "position": 24,
            "text": new GameText("Adds_a_new_Magnifier_to_use_on_Research_Observations"),
            "hover": undefined,
            "cost": 46427703,
            "rank": 43,
            "odds": undefined
        })    
]
}
