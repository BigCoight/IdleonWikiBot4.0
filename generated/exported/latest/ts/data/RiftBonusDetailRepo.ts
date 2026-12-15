import { RiftBonusDetailModel } from '../model/riftBonusDetailModel';

export class RiftBonusDetailBase { constructor(public index: number, public data: RiftBonusDetailModel) { } }



export const initRiftBonusDetailRepo = () => {
    return [    
        new RiftBonusDetailBase(0, <RiftBonusDetailModel>{
            "index": 0,
            "name": "Trap Box Vacuum",
            "opensAt": 6,
            "description": "The_trapper_drone_in_World_3_will_automatically_collect_traps_every_24_hours,_and_will_deposit_the_critters_into_your_Storage_Chest_if_there_is_space._@_The_EXP_from_the_Traps_goes_to_the_owner_of_the_traps."
        }),
        new RiftBonusDetailBase(1, <RiftBonusDetailModel>{
            "index": 1,
            "name": "Infinite Stars",
            "opensAt": 11,
            "description": "Permanently_transforms_Star_Signs_into_Infinite_Star_Signs,_which_always_give_their_bonus_AND_don't_give_the_negatives._Infinite_Star_Signs_are_indicated_by_a_little_infinity_icon,_and_are_transformed_in_a_specific_order,_so_you_don't_get_to_choose._Get_more_from_Shiny_Pets_in_Breeding..."
        }),
        new RiftBonusDetailBase(2, <RiftBonusDetailModel>{
            "index": 2,
            "name": "Skill Mastery",
            "opensAt": 16,
            "description": undefined
        }),
        new RiftBonusDetailBase(3, <RiftBonusDetailModel>{
            "index": 3,
            "name": "Eclipse Skulls",
            "opensAt": 21,
            "description": "You_can_now_get_Eclipse_Skulls_in_Deathnote,_unlocked_at_1,000,000,000_kills._Eclipse_Skulls_are_worth_20_points,_and_you_also_get_+5%_Multiplicative_Damage."
        }),
        new RiftBonusDetailBase(4, <RiftBonusDetailModel>{
            "index": 4,
            "name": "Stamp Mastery",
            "opensAt": 26,
            "description": "Every_100_total_levels_of_all_your_stamps,_you_get_a_1%_chance_to_get_a_'Gilded_Stamp'_95%_Reduction_in_Stamp_Upgrade_costs._This_chance_happens_every_day_you_log_in,_and_they_stack_for_whenever_you_want_to_use_them!"
        }),
        new RiftBonusDetailBase(5, <RiftBonusDetailModel>{
            "index": 5,
            "name": "Eldritch Artifact",
            "opensAt": 31,
            "description": "You_can_now_get_Eldritch_Artifacts_from_sailing,_but_only_if_you've_found_the_Ancient_form_first."
        }),
        new RiftBonusDetailBase(6, <RiftBonusDetailModel>{
            "index": 6,
            "name": "Vial Mastery",
            "opensAt": 36,
            "description": "Each_Lv_13_'Gold_Crown_Vial'_you_have_now_gives_you_a_1.02x_boost_to_ALL_Vial_Bonuses!"
        }),
        new RiftBonusDetailBase(7, <RiftBonusDetailModel>{
            "index": 7,
            "name": "Construct Mastery",
            "opensAt": 41,
            "description": undefined
        }),
        new RiftBonusDetailBase(8, <RiftBonusDetailModel>{
            "index": 8,
            "name": "Ruby Cards",
            "opensAt": 46,
            "description": "You_can_now_level_up_your_cards_to_Lv_6._Yea,_you'd_think_it_would_be_Lv_5_but_remember,_0_stars_is_actually_Lv_1._So_yea,_Ruby_Cards_are_5_star_cards,_which_means_they_are_technically_lv_6!"
        }),
        new RiftBonusDetailBase(9, <RiftBonusDetailModel>{
            "index": 9,
            "name": "Killroy Prime",
            "opensAt": 51,
            "description": "The_most_kills_you_have_on_each_monster_type_in_Killroy's_Slaughterhouse_is_added_up,_resulting_in_your_TOTAL_KILLS_score._The_higher_this_is,_the_higher_your_Damage_Multiplier_bonus_below_is,_which_applies_to_all_characters_all_the_time!"
        }),
        new RiftBonusDetailBase(10, <RiftBonusDetailModel>{
            "index": 10,
            "name": "Sneak Mastery",
            "opensAt": 56,
            "description": "Once_you_reach_the_top_floor_of_the_Ninja_Castle,_you_can_restart_from_the_bottom_on_a_higher_difficulty_for_increased_Jade_and_Sneaking_EXP_gain,_as_well_as_a_new_Mastery_Bonus_tier!_@___@_You_can_change_which_Mastery_Difficulty_you're_on_whenever_you_want_with_no_penalty,_don't_worry."
        }),
        new RiftBonusDetailBase(11, <RiftBonusDetailModel>{
            "index": 11,
            "name": "Cooking Mastery",
            "opensAt": 61,
            "description": "The_Meal_Menu_in_W4_now_has_the_MASTERY_shelf!_Gain_Mastery_EXP_to_rank_up,_each_rank_gives_you_Pink_and_Yellow_PTS._Pink_are_spent_boosting_Cooking_in_various_ways,_Yellow_are_spent_boosting_Meals_directly._@_Your_Max_Ribbon_Rank_has_been_raised_by_+5"
        }),
        new RiftBonusDetailBase(12, <RiftBonusDetailModel>{
            "index": 12,
            "name": "Celestial Skulls",
            "opensAt": 66,
            "description": undefined
        }),
        new RiftBonusDetailBase(13, <RiftBonusDetailModel>{
            "index": 13,
            "name": "Rift Guy",
            "opensAt": 71,
            "description": "Hey,_it's_me,_the_Rift_Guy._I_know_I_know,_I'm_kind_of_a_big_deal..._anyway,_so_like,_there_isn't_anything_else_to_unlock_in_the_Rift_at_the_moment._But_it_won't_be_this_way_forever,_so_don't_forget_about_me._Not_like_you_would,_I_mean_who_could_forget_this_handsome_face."
        })    
]
}
