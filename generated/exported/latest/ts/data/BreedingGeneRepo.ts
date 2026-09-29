import { AbilityTypeEnum } from '../enum/abilityTypeEnum';
import { BreedingGeneModel } from '../model/breedingGeneModel';
import { GameText } from '../model/gameText';

export class BreedingGeneBase { constructor(public index: number, public data: BreedingGeneModel) { } }



export const initBreedingGeneRepo = () => {
    return [    
        new BreedingGeneBase(0, <BreedingGeneModel>{
            "name": new GameText("Fighter"),
            "abilityType": AbilityTypeEnum.Red,
            "abilityCooldown": 5,
            "lowerLetter": "a",
            "upperLetter": "A",
            "description": new GameText("Throws_a_Rusty_Sword,_which_deals_200%_Damage"),
            "combatDescription": new GameText("When_in_combat,_all_Mobs_on_team_deal_1.20x_Damage")
        }),
        new BreedingGeneBase(1, <BreedingGeneModel>{
            "name": new GameText("Defender"),
            "abilityType": AbilityTypeEnum.Red,
            "abilityCooldown": 10,
            "lowerLetter": "b",
            "upperLetter": "B",
            "description": new GameText("Throws_an_Armored_Shield,_which_gives_85%_block_chance_to_Mobs_it_passes_over,_and_deals_50%_Damage"),
            "combatDescription": new GameText("When_in_combat,_all_Mobs_have_+12%_Block_Chance")
        }),
        new BreedingGeneBase(2, <BreedingGeneModel>{
            "name": new GameText("Forager"),
            "abilityType": AbilityTypeEnum.Green,
            "abilityCooldown": 12,
            "lowerLetter": "c",
            "upperLetter": "C",
            "description": new GameText("Heals_all_Mobs_by_25%_HP"),
            "combatDescription": new GameText("When_foraging,_this_Mob_contributes_2x_Foraging_Speed")
        }),
        new BreedingGeneBase(3, <BreedingGeneModel>{
            "name": new GameText("Fleeter"),
            "abilityType": AbilityTypeEnum.Green,
            "abilityCooldown": 13,
            "lowerLetter": "d",
            "upperLetter": "D",
            "description": new GameText("Boosts_ability_recharge_rate_for_all_Mobs_by_+30%_for_8_sec._Doesn't_boost_other_Fleeter_Mobs_though."),
            "combatDescription": new GameText("When_foraging,_all_Mobs_contribute_1.30x_more_Foraging_Speed")
        }),
        new BreedingGeneBase(4, <BreedingGeneModel>{
            "name": new GameText("Breeder"),
            "abilityType": AbilityTypeEnum.Special,
            "abilityCooldown": 17,
            "lowerLetter": "e",
            "upperLetter": "E",
            "description": new GameText("Every_1_sec,_heal_whatever_Mob_you_are_holding_down_on_for_10%_HP._On_PC,_you_just_need_you_mouse_over_the_Mob._On_Phones,_your_finger_must_be_on_the_Mob._This_lasts_15_seconds."),
            "combatDescription": new GameText("When_in_Fence_Yard,_increases_Breedability_Multiplier_of_this_Mob_species")
        }),
        new BreedingGeneBase(5, <BreedingGeneModel>{
            "name": new GameText("Shiny"),
            "abilityType": AbilityTypeEnum.Unsure,
            "abilityCooldown": 15,
            "lowerLetter": "f",
            "upperLetter": "F",
            "description": new GameText("Thinks_very_happy_thoughts._You_can't_see_this_of_course,_but_trust_me_that_lil'_guy_out_there_is_happy!"),
            "combatDescription": new GameText("When_in_Fence_Yard,_levels_up_the_Shiny_Passive_Bonus_of_this_Mob_species_over_time")
        }),
        new BreedingGeneBase(6, <BreedingGeneModel>{
            "name": new GameText("Mercenary"),
            "abilityType": AbilityTypeEnum.Red,
            "abilityCooldown": 4,
            "lowerLetter": "g",
            "upperLetter": "G",
            "description": new GameText("Throws_2-3_small_daggers_which_deal_150%_Damage"),
            "combatDescription": new GameText("No_bonus.")
        }),
        new BreedingGeneBase(7, <BreedingGeneModel>{
            "name": new GameText("Boomer"),
            "abilityType": AbilityTypeEnum.Red,
            "abilityCooldown": 7,
            "lowerLetter": "h",
            "upperLetter": "H",
            "description": new GameText("Throws_a_boomerang,_which_deals_60%_Damage_and_has_an_80%_chance_to_bounce"),
            "combatDescription": new GameText("When_in_combat,_the_Mob_in_front_of_this_one_has_ability_reset_to_30%")
        }),
        new BreedingGeneBase(8, <BreedingGeneModel>{
            "name": new GameText("Sniper"),
            "abilityType": AbilityTypeEnum.Red,
            "abilityCooldown": 9,
            "lowerLetter": "i",
            "upperLetter": "I",
            "description": new GameText("Fires_a_bullet_at_farthest_enemy._200%_Damage,_+30%_Crit_chance,_4x_Crit_DMG"),
            "combatDescription": new GameText("When_in_combat,_all_Mobs_have_+25%_Crit_DMG")
        }),
        new BreedingGeneBase(9, <BreedingGeneModel>{
            "name": new GameText("Amplifier"),
            "abilityType": AbilityTypeEnum.Red,
            "abilityCooldown": 10,
            "lowerLetter": "j",
            "upperLetter": "J",
            "description": new GameText("Summons_a_spiral,_which_deals_100%_Damage,_and_+50%_more_Damage_for_each_attack_that_moves_through_it"),
            "combatDescription": new GameText("When_in_combat,_all_Mobs_have_+10%_Crit_Chance")
        }),
        new BreedingGeneBase(10, <BreedingGeneModel>{
            "name": new GameText("Tsar"),
            "abilityType": AbilityTypeEnum.Red,
            "abilityCooldown": 40,
            "lowerLetter": "k",
            "upperLetter": "K",
            "description": new GameText("Drop_da_bomba..."),
            "combatDescription": new GameText("No_bonus,_only_boom.")
        }),
        new BreedingGeneBase(11, <BreedingGeneModel>{
            "name": new GameText("Rattler"),
            "abilityType": AbilityTypeEnum.Red,
            "abilityCooldown": 4,
            "lowerLetter": "l",
            "upperLetter": "L",
            "description": new GameText("Throws_5_bones._Bones_deal_5%_Damage,_+1%_more_damage_for_each_bone_ever_thrown"),
            "combatDescription": new GameText("When_in_combat,_this_Mob's_Basic_Attack_is_now_a_Bone_instead_of_a_Fist")
        }),
        new BreedingGeneBase(12, <BreedingGeneModel>{
            "name": new GameText("Cursory"),
            "abilityType": AbilityTypeEnum.Red,
            "abilityCooldown": 3,
            "lowerLetter": "m",
            "upperLetter": "M",
            "description": new GameText("Shoots_a_Cursed_Skull,_which_deals_50%_Damage,_and_makes_all_future_attacks_deal_+5%_more_dmg"),
            "combatDescription": new GameText("When_in_combat,_Mobs_in_front_and_behind_this_one_deal_1.50x_Damage")
        }),
        new BreedingGeneBase(13, <BreedingGeneModel>{
            "name": new GameText("Fastidious"),
            "abilityType": AbilityTypeEnum.Green,
            "abilityCooldown": 10,
            "lowerLetter": "n",
            "upperLetter": "N",
            "description": new GameText("Permanently_gives_all_Mobs_+1%_Crit_Chance,_+5%_Crit_DMG,_and_+2%_ability_regen_speed._After_20_stacks,_additional_stacks_give_less_bonus."),
            "combatDescription": new GameText("When_foraging,_all_Mobs_contribute_1.50x_more_Foraging_Speed_if_there_is_at_least_1_Combat_Pet_in_team")
        }),
        new BreedingGeneBase(14, <BreedingGeneModel>{
            "name": new GameText("Flashy"),
            "abilityType": AbilityTypeEnum.Green,
            "abilityCooldown": 18,
            "lowerLetter": "o",
            "upperLetter": "O",
            "description": new GameText("Duplicates_all_friendly_attacks_instantly,_almost_like_magic!"),
            "combatDescription": new GameText("When_foraging,_all_Mobs_contribute_1.50x_more_Foraging_Speed_if_there_are_no_Combat_Pets_in_team")
        }),
        new BreedingGeneBase(15, <BreedingGeneModel>{
            "name": new GameText("Opticular"),
            "abilityType": AbilityTypeEnum.Green,
            "abilityCooldown": 7,
            "lowerLetter": "p",
            "upperLetter": "P",
            "description": new GameText("Permanently_boosts_the_Crit_Chance_of_all_Mobs._Only_recharges_when_an_attack_Critical_Hits"),
            "combatDescription": new GameText("When_foraging,_this_Mob_contributes_3x_Foraging_Speed_if_it_has_the_largest_Number_on_the_team")
        }),
        new BreedingGeneBase(16, <BreedingGeneModel>{
            "name": new GameText("Monolithic"),
            "abilityType": AbilityTypeEnum.Green,
            "abilityCooldown": 20,
            "lowerLetter": "q",
            "upperLetter": "Q",
            "description": new GameText("Freezes_time_for_6_seconds._During_this,_Mob_continue_to_shoot_Basic_Attacks_and_regenerate_abilities"),
            "combatDescription": new GameText("When_foraging,_the_requirement_to_fill_the_reward_bar_goes_up_less_every_time_it_is_filled")
        }),
        new BreedingGeneBase(17, <BreedingGeneModel>{
            "name": new GameText("Alchemic"),
            "abilityType": AbilityTypeEnum.Green,
            "abilityCooldown": 9,
            "lowerLetter": "r",
            "upperLetter": "R",
            "description": new GameText("Turns_all_friendly_attacks_into_Cursed_Skulls"),
            "combatDescription": new GameText("When_foraging,_there_is_a_50%_chance_for_2_spices_when_filling_the_reward_bar")
        }),
        new BreedingGeneBase(18, <BreedingGeneModel>{
            "name": new GameText("Badumdum"),
            "abilityType": AbilityTypeEnum.Green,
            "abilityCooldown": 7,
            "lowerLetter": "s",
            "upperLetter": "S",
            "description": new GameText("Permanently_boost_the_Basic_Attack_speed_of_all_Mobs._Only_recharges_when_a_Basic_Attack_hits"),
            "combatDescription": new GameText("When_foraging,_the_Mobs_in_the_territory_above_and_below_contribute_1.20x_Foraging_Speed")
        }),
        new BreedingGeneBase(19, <BreedingGeneModel>{
            "name": new GameText("Defstone"),
            "abilityType": AbilityTypeEnum.Red,
            "abilityCooldown": 5,
            "lowerLetter": "t",
            "upperLetter": "T",
            "description": new GameText("Shoots_multiple_rocks_based_on_the_total_number_of_blocks_by_your_team._Rocks_deal_250%_Damage._Resets_total_number_of_blocks_when_activated"),
            "combatDescription": new GameText("When_in_combat,_all_Mobs_start_2x_max_HP._Multiplies_with_other_defstone_Mobs.")
        }),
        new BreedingGeneBase(20, <BreedingGeneModel>{
            "name": new GameText("Targeter"),
            "abilityType": AbilityTypeEnum.Green,
            "abilityCooldown": 8,
            "lowerLetter": "u",
            "upperLetter": "U",
            "description": new GameText("The_next_non_Basic_Attack_fired_will_deal_x2.50_Damage."),
            "combatDescription": new GameText("When_foraging,_this_Mob_contributes_5x_Foraging_Speed_if_the_Mob_above_this_one_is_also_a_Targeter")
        }),
        new BreedingGeneBase(21, <BreedingGeneModel>{
            "name": new GameText("Looter"),
            "abilityType": AbilityTypeEnum.Green,
            "abilityCooldown": 6,
            "lowerLetter": "v",
            "upperLetter": "V",
            "description": new GameText("Activates_a_random_ability,_selected_from_all_the_abilites_across_all_Mobs_you've_ever_unlocked"),
            "combatDescription": new GameText("When_foraging,_there_is_a_small_chance_to_find_extra_spices_when_filling_the_reward_bar_many_times_before_claiming")
        }),
        new BreedingGeneBase(22, <BreedingGeneModel>{
            "name": new GameText("Refiller"),
            "abilityType": AbilityTypeEnum.Green,
            "abilityCooldown": 30,
            "lowerLetter": "w",
            "upperLetter": "W",
            "description": new GameText("For_5_seconds,_every_non_Basic_Attack_that_hits_a_monster_refills_a_random_ability_on_the_team_by_5%"),
            "combatDescription": new GameText("When_in_combat,_all_abilites_start_at_+25%_filled")
        }),
        new BreedingGeneBase(23, <BreedingGeneModel>{
            "name": new GameText("Eggshell"),
            "abilityType": AbilityTypeEnum.Green,
            "abilityCooldown": 12,
            "lowerLetter": "x",
            "upperLetter": "X",
            "description": new GameText("For_10_seconds,_every_critical_hit_boosts_the_block_chance_of_all_Mobs_by_1%"),
            "combatDescription": new GameText("When_in_Fence_Yard,_randomly_lays_eggs_which_can_be_picked_up_and_will_appear_in_your_incubator._Egg_laying_time_takes_MANY_hours,_but_will_stay_until_you_revisit_the_Mob_yard_personally,_you_don't_need_to_stand_around_personally_and_wait.")
        }),
        new BreedingGeneBase(24, <BreedingGeneModel>{
            "name": new GameText("Lazarus"),
            "abilityType": AbilityTypeEnum.Red,
            "abilityCooldown": 5,
            "lowerLetter": "y",
            "upperLetter": "Y",
            "description": new GameText("Fires_a_laser,_dealing_100%_Damage_to_all_enemies_every_1_sec._Strangely_enough,_the_laser_will_continue_zapping_as_long_as_you_dont_click_anything."),
            "combatDescription": new GameText("When_in_combat,_all_Mobs_have_their_abilities_fill_up_+10%_faster")
        }),
        new BreedingGeneBase(25, <BreedingGeneModel>{
            "name": new GameText("Trasher"),
            "abilityType": AbilityTypeEnum.Green,
            "abilityCooldown": 20,
            "lowerLetter": "z",
            "upperLetter": "Z",
            "description": new GameText("The_next_6_taps_delete_any_enemy_attack_you_tap_on._This_ability_will_not_refill_while_you_have_taps_remaining"),
            "combatDescription": new GameText("When_in_Fence_Yard,_+25_daily_spice_claims._Only_works_if_Mob_is_in_Fence_Yard_before_the_start_of_the_day.")
        }),
        new BreedingGeneBase(26, <BreedingGeneModel>{
            "name": new GameText("Miasma"),
            "abilityType": AbilityTypeEnum.Green,
            "abilityCooldown": 60,
            "lowerLetter": "1",
            "upperLetter": "0",
            "description": new GameText("Fully_heal_all_Mobs._Also,_for_60_sec_all_enemies_have_-100%_crit_chance_and_all_Mobs_have_+20%_block_chance._Always_starts_100%_filled"),
            "combatDescription": new GameText("When_foraging,_all_Mobs_on_the_team_contribute_4.00x_more_Foraging_Speed_if_there_aren't_two_Mobs_of_the_same_type.")
        }),
        new BreedingGeneBase(27, <BreedingGeneModel>{
            "name": new GameText("Converter"),
            "abilityType": AbilityTypeEnum.Green,
            "abilityCooldown": 25,
            "lowerLetter": "3",
            "upperLetter": "2",
            "description": new GameText("For_15_seconds,_all_basic_fist_attacks_have_a_30%_chance_to_turn_into_the_weapon_of_that_Mob's_ability,_but_only_if_their_ability_is_a_weapon."),
            "combatDescription": new GameText("When_foraging,_there_is_a_50%_chance_to_not_reset_trekking_progress_when_claiming,_essentially_giving_you_FREE_SPICE!_Multiple_converter_Mobs_won't_stack._@_WARNING:_Placing_this_Mob_in_a_territory_will_reset_that_territory's_trekking_progress.")
        }),
        new BreedingGeneBase(28, <BreedingGeneModel>{
            "name": new GameText("Heavyweight"),
            "abilityType": AbilityTypeEnum.Red,
            "abilityCooldown": 10,
            "lowerLetter": "5",
            "upperLetter": "4",
            "description": new GameText("Shoots_a_giant_fist_that_deals_300%_Damage._The_giant_fist_itself_shoots_a_basic_fist_attack_every_1_sec."),
            "combatDescription": new GameText("When_in_combat,_all_Mobs_shoot_their_basic_fist_attacks_+10%_faster")
        }),
        new BreedingGeneBase(29, <BreedingGeneModel>{
            "name": new GameText("Fastihoop"),
            "abilityType": AbilityTypeEnum.Red,
            "abilityCooldown": 13,
            "lowerLetter": "7",
            "upperLetter": "6",
            "description": new GameText("Shoots_a_gold_hoop,_which_deals_50%_Damage._Each_bullet_that_passes_through_the_hoop_has_a_30%_chance_to_give_a_permanent_+1_Fastidious_buff."),
            "combatDescription": new GameText("When_in_combat,_all_Mobs_have_a_+20%_crit_chance")
        }),
        new BreedingGeneBase(30, <BreedingGeneModel>{
            "name": new GameText("Ninja"),
            "abilityType": AbilityTypeEnum.Red,
            "abilityCooldown": 5,
            "lowerLetter": "9",
            "upperLetter": "8",
            "description": new GameText("Shoots_4_ninja_stars,_which_deal_175%_Damage_each"),
            "combatDescription": new GameText("When_in_combat,_adjacent_Mobs_and_this_one_throw_ninja_stars_instead_of_basic_attacks")
        }),
        new BreedingGeneBase(31, <BreedingGeneModel>{
            "name": new GameText("Superboomer"),
            "abilityType": AbilityTypeEnum.Red,
            "abilityCooldown": 9,
            "lowerLetter": "!",
            "upperLetter": "@",
            "description": new GameText("Throws_2_super_boomerangs,_which_deal_100%_Damage_and_has_an_80%_chance_to_bounce"),
            "combatDescription": new GameText("When_in_combat,_all_Mobs_deal_1.40x_Damage")
        }),
        new BreedingGeneBase(32, <BreedingGeneModel>{
            "name": new GameText("Peapeapod"),
            "abilityType": AbilityTypeEnum.Red,
            "abilityCooldown": 6,
            "lowerLetter": "#",
            "upperLetter": "$",
            "description": new GameText("Shoot_10_tiny_peas_which_deal_75%_damage._Pow_pow_pow_pow_pow_pow_pow_pow_pow_pow!!!"),
            "combatDescription": new GameText("When_in_combat,_all_Mobs_have_a_25%_chance_to_shoot_another_basic_attack._This_can_happen_multiple_times_in_a_row.")
        }),
        new BreedingGeneBase(33, <BreedingGeneModel>{
            "name": new GameText("Borger"),
            "abilityType": AbilityTypeEnum.Green,
            "abilityCooldown": 7,
            "lowerLetter": "%",
            "upperLetter": "^",
            "description": new GameText("Shoots_2_basic_attacks,_but_would_much_rather_have_shot_2_burgers_into_its_mouth"),
            "combatDescription": new GameText("When_in_combat,_this_Mob_has_+2000%_hp._Big_borger,_big_health._@_When_foraging,_this_Mob_contributes_10x_more_foraging_speed_if_the_territory_above_has_at_least_one_Forager_type_(the_Green_Leaf_type)_Mob.")
        }),
        new BreedingGeneBase(34, <BreedingGeneModel>{
            "name": new GameText("GeneName"),
            "abilityType": AbilityTypeEnum.Green,
            "abilityCooldown": 20,
            "lowerLetter": "&",
            "upperLetter": "*",
            "description": new GameText("Filler_Description"),
            "combatDescription": new GameText("Filler_Description")
        }),
        new BreedingGeneBase(35, <BreedingGeneModel>{
            "name": new GameText("GeneName"),
            "abilityType": AbilityTypeEnum.Green,
            "abilityCooldown": 20,
            "lowerLetter": "(",
            "upperLetter": ")",
            "description": new GameText("Filler_Description"),
            "combatDescription": new GameText("Filler_Description")
        })    
]
}
