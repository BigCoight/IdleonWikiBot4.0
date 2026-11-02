import { AtomColliderModel } from '../model/atomColliderModel';
import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';

export class AtomColliderBase { constructor(public index: number, public data: AtomColliderModel) { } }



export const initAtomColliderRepo = () => {
    return [    
        new AtomColliderBase(0, <AtomColliderModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Hydrogen_-_Stamp_Decreaser"),
            "growthFactor": 1,
            "baseExponent": 1.35,
            "baseCost": 2,
            "bonusPerLv": 1,
            "desc": new GameText("Every_day_you_log_in,_the_resource_cost_to_upgrade_a_stamp's_max_lv_decreases_by_{%_up_to_a_max_of_90%._This_reduction_resets_back_to_0%_when_upgrading_any_stamp_max_lv.")
        }),
        new AtomColliderBase(1, <AtomColliderModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Helium_-_Talent_Power_Stacker"),
            "growthFactor": 0,
            "baseExponent": 10,
            "baseCost": 10,
            "bonusPerLv": 1,
            "desc": new GameText("All_talents_that_give_more_bonus_per_'Power_of_10_resources_you_own'_will_count_+{_more_powers_of_10_than_you_actually_own_when_giving_the_bonus.")
        }),
        new AtomColliderBase(2, <AtomColliderModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Lithium_-_Bubble_Insta_Expander"),
            "growthFactor": 10,
            "baseExponent": 1.25,
            "baseCost": 25,
            "bonusPerLv": 1,
            "desc": new GameText("No_Bubble_Left_Behind_bonus_now_has_a_15%_chance_to_level_up_the_lowest_bubble_out_of_ALL_bubbles,_not_just_the_first_15_of_each_colour._Also,_+{%_chance_to_give_+1_additional_Lv.")
        }),
        new AtomColliderBase(3, <AtomColliderModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 7,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Beryllium_-_Post_Office_Penner"),
            "growthFactor": 20,
            "baseExponent": 1.26,
            "baseCost": 75,
            "bonusPerLv": 7,
            "desc": new GameText("Every_day,_1_silver_pen_from_your_Post_Office_will_instantly_convert_into_1_PO_Box_for_all_characters._This_conversion_happens_{_times_per_day.")
        }),
        new AtomColliderBase(4, <AtomColliderModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Boron_-_Particle_Upgrader"),
            "growthFactor": 70,
            "baseExponent": 1.37,
            "baseCost": 175,
            "bonusPerLv": 2,
            "desc": new GameText("When_a_bubble_has_a_cost_of_100M_or_more_to_upgrade,_you_can_instead_spend_particles._However,_you_can_only_do_this_{_times_a_day,_after_which_the_cost_will_return_to_resources.")
        }),
        new AtomColliderBase(5, <AtomColliderModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Carbon_-_Wizard_Maximizer"),
            "growthFactor": 250,
            "baseExponent": 1.27,
            "baseCost": 500,
            "bonusPerLv": 2,
            "desc": new GameText("All_wizard_towers_in_construction_get_+{_max_levels._Also,_all_wizards_get_a_+2%_damage_bonus_for_each_wizard_tower_level_above_50_in_construction._Total_bonus:_}%_wizard_dmg.")
        }),
        new AtomColliderBase(6, <AtomColliderModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 15,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Nitrogen_-_Construction_Trimmer"),
            "growthFactor": 500,
            "baseExponent": 1.25,
            "baseCost": 1000,
            "bonusPerLv": 15,
            "desc": new GameText("Gold_trimmed_construction_slots_give_+{%_more_build_rate_than_before._Also,_you_now_have_1_additional_trimmed_slot.")
        }),
        new AtomColliderBase(7, <AtomColliderModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Oxygen_-_Library_Booker"),
            "growthFactor": 1000,
            "baseExponent": 1.24,
            "baseCost": 3250,
            "bonusPerLv": 2,
            "desc": new GameText("Increases_the_Checkout_Refresh_Speed_of_the_Talent_Library_by_+{%._Also,_the_Minimum_Talent_LV_is_increased_by_+<,_and_the_Maximum_Talent_LV_is_increased_by_+10.")
        }),
        new AtomColliderBase(8, <AtomColliderModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Fluoride_-_Void_Plate_Chef"),
            "growthFactor": 2500,
            "baseExponent": 1.23,
            "baseCost": 2500,
            "bonusPerLv": 1,
            "desc": new GameText("Multiplies_your_cooking_speed_by_+{%_for_every_meal_at_Lv_30+._In_other_words,_every_plate_with_a_studded_black_void_plate._Total_bonus:_>%_cooking_speed")
        }),
        new AtomColliderBase(9, <AtomColliderModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Neon_-_Damage_N'_Cheapener"),
            "growthFactor": 5000,
            "baseExponent": 1.22,
            "baseCost": 5000,
            "bonusPerLv": 1,
            "desc": new GameText("Increases_your_total_damage_by_+{%._Also,_reduces_the_cost_of_all_atom_upgrades_by_{%_too.")
        }),
        new AtomColliderBase(10, <AtomColliderModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Sodium_-_Snail_Kryptonite"),
            "growthFactor": 12000,
            "baseExponent": 2,
            "baseCost": 12000,
            "bonusPerLv": 5,
            "desc": new GameText("When_you_fail_a_snail_upgrade,_it's_LV_gets_reset_to_the_nearest_5_(Up_to_Lv_{)_instead_of_back_to_0,_like_failing_at_Lv_7_will_reset_to_Lv_5.")
        }),
        new AtomColliderBase(11, <AtomColliderModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Magnesium_-_Trap_Compounder"),
            "growthFactor": 30000,
            "baseExponent": 1.6,
            "baseCost": 30000,
            "bonusPerLv": 1,
            "desc": new GameText("Every_day,_critters_gained_from_traps_increases_by_+{%._This_bonus_is_capped_at_60_days,_and_resets_back_to_+0%_when_a_new_trap_is_placed.")
        }),
        new AtomColliderBase(12, <AtomColliderModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Aluminium_-_Stamp_Supercharger"),
            "growthFactor": 200000,
            "baseExponent": 1.45,
            "baseCost": 200000,
            "bonusPerLv": 1,
            "desc": new GameText("Stamp_Doublers_give_an_extra_+{%_MORE_bonus_than_the_normal_+100%_they_give!")
        }),
        new AtomColliderBase(13, <AtomColliderModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Silicon_-_Minehead_Currency_Printer"),
            "growthFactor": 50000,
            "baseExponent": 1.3,
            "baseCost": 250000,
            "bonusPerLv": 1,
            "desc": new GameText("Boosts_your_Minehead_Currency_gain_by_+{%!_This_is_a_new_multiplier,_so_it's_always_relevant!")
        }),
        new AtomColliderBase(14, <AtomColliderModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Phosphorus_-_Sushi_Bucks_Generator"),
            "growthFactor": 100000,
            "baseExponent": 1.45,
            "baseCost": 400000,
            "bonusPerLv": 1,
            "desc": new GameText("Boosts_your_Sushi_Station_Bucks_gain_by_+{%!_This_is_a_new_multiplier,_so_it's_always_relevant!")
        }),
        new AtomColliderBase(15, <AtomColliderModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Sulfur_-_Jelly_Bloodcell_Juicer"),
            "growthFactor": 500000,
            "baseExponent": 1.5,
            "baseCost": 1500000,
            "bonusPerLv": 1,
            "desc": new GameText("Boosts_your_Jelly_Operator_Bloodcell_gain_by_+{%!_Can_you_guess_whether_this_is_a_new_multiplier?_I'll_give_you_a_hint,_it's_always_relevant...")
        }),
        new AtomColliderBase(16, <AtomColliderModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Chlorine_-_Lumi_Gainer"),
            "growthFactor": 5000000,
            "baseExponent": 1.65,
            "baseCost": 10000000,
            "bonusPerLv": 2,
            "desc": new GameText("Boosts_your_hourly_Lumi_Gain_over_at_the_Luminous_Menagerie_by_+{%!_This_is_NOT_a_new_multiplier,_you'll_have_to_live_with_an_additive_atom_bonus,_womp_womp.")
        })    
]
}
