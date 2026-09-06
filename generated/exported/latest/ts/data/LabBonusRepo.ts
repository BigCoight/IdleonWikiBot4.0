import { GameText } from '../model/gameText';
import { LabBonusModel } from '../model/labBonusModel';

export class LabBonusBase { constructor(public index: number, public data: LabBonusModel) { } }



export const initLabBonusRepo = () => {
    return [    
        new LabBonusBase(0, <LabBonusModel>{
            "number": 0,
            "x": 91,
            "y": 353,
            "reach": 90,
            "bonusOff": 0,
            "bonusOn": 1,
            "name": new GameText("Animal_Farm"),
            "description": new GameText("+1%_Total_Damage_for_every_different_species_you_have_bred_within_Mob_Breeding._You_just_need_to_breed_the_Mob_type_one_time_for_it_to_count!_@_-_@_Total_Bonus:_{%")
        }),
        new LabBonusBase(1, <LabBonusModel>{
            "number": 1,
            "x": 250,
            "y": 310,
            "reach": 90,
            "bonusOff": 1,
            "bonusOn": 2,
            "name": new GameText("Wired_In"),
            "description": new GameText("All_Uploaded_Players_print_2x_more_resources_from_their_section_of_the_3D_Printer._The_displayed_amount_will_NOT_appear_doubled,_just_to_avoid_confusion_as_to_what_your_actual_base_Sampling_Rate_is,_but_it_will_be_displayed_in_blue.")
        }),
        new LabBonusBase(2, <LabBonusModel>{
            "number": 2,
            "x": 356,
            "y": 147,
            "reach": 90,
            "bonusOff": 1,
            "bonusOn": 3,
            "name": new GameText("Gilded_Cyclical_Tubing"),
            "description": new GameText("All_refinery_cycles_occur_3x_faster._Faster_cycles_means_more_salts!")
        }),
        new LabBonusBase(3, <LabBonusModel>{
            "number": 3,
            "x": 450,
            "y": 220,
            "reach": 90,
            "bonusOff": 0,
            "bonusOn": 1,
            "name": new GameText("No_Bubble_Left_Behind"),
            "description": new GameText("Every_24_hours,_your_3_lowest_level_Alchemy_Bubbles_gets_+1_Lv._This_only_applies_to_bubbles_Lv_5_or_higher,_so_it's_more_like_'your_lowest_level_bubble_that_is_at_least_level_5'._ALSO,_it_only_works_on_the_first_15_bubbles_of_each_colour!_@_Doesn't_trigger_on_days_that_you_don't_login.")
        }),
        new LabBonusBase(4, <LabBonusModel>{
            "number": 4,
            "x": 538,
            "y": 362,
            "reach": 90,
            "bonusOff": 1,
            "bonusOn": 2,
            "name": new GameText("Killer's_Brightside"),
            "description": new GameText("All_monster_kills_count_for_2x_more_than_normal_for_things_like_opening_portals_and_Death_Note._Doesn't_increase_resource_drops_or_exp_gain.")
        }),
        new LabBonusBase(5, <LabBonusModel>{
            "number": 5,
            "x": 651,
            "y": 200,
            "reach": 90,
            "bonusOff": 0,
            "bonusOn": 1,
            "name": new GameText("Shrine_World_Tour"),
            "description": new GameText("If_a_shrine_is_placed_within_town,_instead_of_in_a_monster_map,_it_will_act_as_though_it_is_placed_in_EVERY_map_in_that_entire_world!")
        }),
        new LabBonusBase(6, <LabBonusModel>{
            "number": 6,
            "x": 753,
            "y": 113,
            "reach": 90,
            "bonusOff": 1,
            "bonusOn": 5,
            "name": new GameText("Viaduct_of_the_Gods"),
            "description": new GameText("All_alchemy_liquids_have_x5_higher_max_capacity._However,_you_regenerate_alchemy_liquids_-30%_slower.")
        }),
        new LabBonusBase(7, <LabBonusModel>{
            "number": 7,
            "x": 824,
            "y": 377,
            "reach": 90,
            "bonusOff": 1,
            "bonusOn": 2,
            "name": new GameText("Certified_Stamp_Book"),
            "description": new GameText("All_Stamps,_except_for_MISC_tab_stamps,_give_DOUBLE_the_bonus.")
        }),
        new LabBonusBase(8, <LabBonusModel>{
            "number": 8,
            "x": 945,
            "y": 326,
            "reach": 90,
            "bonusOff": 1,
            "bonusOn": 1.5,
            "name": new GameText("Spelunker_Obol"),
            "description": new GameText("1.50x_higher_effects_from_all_active_Jewels_within_the_Mainframe,_and_gives_you_+50%_rememberance_of_the_game_Idle_Skilling._@_This_bonus_always_has_a_80px_connection_range_no_matter_what!")
        }),
        new LabBonusBase(9, <LabBonusModel>{
            "number": 9,
            "x": 990,
            "y": 148,
            "reach": 90,
            "bonusOff": 0,
            "bonusOn": 2,
            "name": new GameText("Fungi_Finger_Pocketer"),
            "description": new GameText("+2%_extra_cash_from_monsters_for_every_1_million_Green_Mushroom_kills_your_account_has,_which_can_be_viewed_at_Death_Note._@_-_@_Total_Bonus:_{%")
        }),
        new LabBonusBase(10, <LabBonusModel>{
            "number": 10,
            "x": 1177,
            "y": 163,
            "reach": 90,
            "bonusOff": 1,
            "bonusOn": 2,
            "name": new GameText("My_1st_Chemistry_Set"),
            "description": new GameText("All_Vials_in_Alchemy_give_DOUBLE_the_bonus._The_bonus_description_will_reflect_this_doubling.")
        }),
        new LabBonusBase(11, <LabBonusModel>{
            "number": 11,
            "x": 1300,
            "y": 380,
            "reach": 90,
            "bonusOff": 0,
            "bonusOn": 2,
            "name": new GameText("Unadulterated_Banking_Fury"),
            "description": new GameText("+2%_Total_Damage_for_each_'green_stack'_of_resources_in_your_bank._A_'green_stack'_is_a_stack_in_your_Storage_Chest_with_10_million_or_more_items,_since_the_number_turns_Green_after_10M!_@_-_@_Total_Bonus:_{%")
        }),
        new LabBonusBase(12, <LabBonusModel>{
            "number": 12,
            "x": 400,
            "y": 390,
            "reach": 90,
            "bonusOff": 0,
            "bonusOn": 1,
            "name": new GameText("Sigils_of_Olden_Alchemy"),
            "description": new GameText("Allows_you_to_level_up_Alchemy_Sigils_by_assigning_players_in_alchemy,_at_a_base_rate_of_1_sigil_xp_per_hour._@_Sigils_can_be_leveled_up_just_twice:_Once_to_unlock_their_bonus,_and_once_more_to_boost_their_bonus._Their_bonuses_are_passive,_and_apply_to_all_characters_always.")
        }),
        new LabBonusBase(13, <LabBonusModel>{
            "number": 13,
            "x": 1430,
            "y": 265,
            "reach": 90,
            "bonusOff": 0,
            "bonusOn": 50,
            "name": new GameText("Viral_Connection"),
            "description": new GameText("All_mainframe_bonuses_and_jewels_have_a_50%_larger_connection_range,_unless_it_states_otherwise._@_This_bonus_always_has_a_80px_connection_range_no_matter_what!")
        }),
        new LabBonusBase(14, <LabBonusModel>{
            "number": 14,
            "x": 1530,
            "y": 105,
            "reach": 90,
            "bonusOff": 0,
            "bonusOn": 50,
            "name": new GameText("Artifact_Attraction"),
            "description": new GameText("Artifact_find_chance_is_1.5x_higher!_If_you've_found_all_artifacts_at_max_rarity,_then_this_bonus_changes_to_1,000x_artifact_find_chance!")
        }),
        new LabBonusBase(15, <LabBonusModel>{
            "number": 15,
            "x": 1630,
            "y": 365,
            "reach": 90,
            "bonusOff": 0,
            "bonusOn": 25,
            "name": new GameText("Slab_Sovereignty"),
            "description": new GameText("All_bonuses_given_by_the_Slab_are_1.25x_higher!")
        }),
        new LabBonusBase(16, <LabBonusModel>{
            "number": 16,
            "x": 1790,
            "y": 250,
            "reach": 90,
            "bonusOff": 0,
            "bonusOn": 50,
            "name": new GameText("Spiritual_Growth"),
            "description": new GameText("Boosts_EXP_multi_for_all_three_World_6_skills_by_+50%!")
        }),
        new LabBonusBase(17, <LabBonusModel>{
            "number": 17,
            "x": 1950,
            "y": 195,
            "reach": 90,
            "bonusOff": 0,
            "bonusOn": 30,
            "name": new GameText("Depot_Studies_PhD"),
            "description": new GameText("All_bonuses_given_at_the_Crop_Depot_are_1.30x_higher!")
        })    
]
}
