import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';
import { SushiStationUpgradeModel } from '../model/sushiStationUpgradeModel';

export class SushiStationUpgradeBase { constructor(public index: number, public data: SushiStationUpgradeModel) { } }



export const initJellyUpgradeRepo = () => {
    return [    
        new SushiStationUpgradeBase(0, <SushiStationUpgradeModel>{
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
            "name": new GameText("Amoeba_Cell_Cultivation"),
            "maxLevel": 1,
            "costExponent": 1,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Unlock_the_Amoeba_Cell!_Drag_it_from_the_Petri_Dish_onto_any_Jelly_Slot,_and_it'll_automatically_attack_during_the_Operation!_@_Its_passive_effect_of_+10%_Cell_DMG_affects_all_cells!"),
            "displayOrder": 0,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(1, <SushiStationUpgradeModel>{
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
            "name": new GameText("Plasmid_Cell_Cultivation"),
            "maxLevel": 1,
            "costExponent": 1,
            "bonusPerLevel": 1,
            "costMultiplier": 2,
            "description": new GameText("Unlock_the_Plasmid_Cell!_It's_bigger_than_the_Amoeba,_but_has_better_stats_and_a_different_Passive_Effect,_which_boosts_all_Cell_SPD_by_+15%"),
            "displayOrder": 3,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(2, <SushiStationUpgradeModel>{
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
            "name": new GameText("Ribosome_Cell_Cultivation"),
            "maxLevel": 1,
            "costExponent": 1,
            "bonusPerLevel": 1,
            "costMultiplier": 3,
            "description": new GameText("Unlock_the_Ribosome_Cell!_Tall,_slender,_with_a_massive_+50%_all_Cell_DMG_passive_effect!"),
            "displayOrder": 8,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(3, <SushiStationUpgradeModel>{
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
            "name": new GameText("Organelle_Cell_Cultivation"),
            "maxLevel": 1,
            "costExponent": 1,
            "bonusPerLevel": 1,
            "costMultiplier": 1.3,
            "description": new GameText("Unlock_the_Organelle_Cell!_This_oddly_shaped_unit_multiplies_the_attack_SPD_of_all_nearby_cells_it_touches_by_1.50x,_not_to_mention_its_passive_effect_of_+25%_all_Cell_SPD!"),
            "displayOrder": 14,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(4, <SushiStationUpgradeModel>{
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
            "name": new GameText("Immunoid_Cell_Cultivation"),
            "maxLevel": 1,
            "costExponent": 1,
            "bonusPerLevel": 1,
            "costMultiplier": 5,
            "description": new GameText("Unlock_the_Immunoid_Cell!_It_takes_aggro_during_Critical_Condition,_while_also_inflicting_a_stun_effect_on_the_obstruction,_delaying_its_next_attack_further!"),
            "displayOrder": 20,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(5, <SushiStationUpgradeModel>{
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
            "name": new GameText("Virus_Cell_Cultivation"),
            "maxLevel": 1,
            "costExponent": 1,
            "bonusPerLevel": 1,
            "costMultiplier": 20,
            "description": new GameText("Unlock_the_Virus_Cell!_These_infect_every_slot_of_nearby_cells,_with_each_infected_slot_multiplying_all_unit_damage_by_1.10x"),
            "displayOrder": 25,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(6, <SushiStationUpgradeModel>{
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
            "name": new GameText("Mitochondria_Cell_Cultivation"),
            "maxLevel": 1,
            "costExponent": 1,
            "bonusPerLevel": 1,
            "costMultiplier": 30,
            "description": new GameText("Unlock_the_Mitochondria_Cell!_Their_passive_effect_is_a_massive_1.50x_all_Cell_SPD_multiplier!"),
            "displayOrder": 30,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(7, <SushiStationUpgradeModel>{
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
            "name": new GameText("Gigacyst_Cell_Cultivation"),
            "maxLevel": 1,
            "costExponent": 1,
            "bonusPerLevel": 1,
            "costMultiplier": 50,
            "description": new GameText("Unlock_the_Gigacyst_Cell!_Their_passive_effect_is_a_gigantic_3x_all_Cell_DMG_multiplier!"),
            "displayOrder": 34,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(8, <SushiStationUpgradeModel>{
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
            "name": new GameText("Another_Unlock"),
            "maxLevel": 25,
            "costExponent": 11.5,
            "bonusPerLevel": 1,
            "costMultiplier": 7,
            "description": new GameText("Gives_you_+1_more_'slot_unlocks'_to_use!"),
            "displayOrder": 6,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(9, <SushiStationUpgradeModel>{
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
            "name": new GameText("Slot_Unlocking"),
            "maxLevel": 1,
            "costExponent": 1,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("You_can_now_unlock_more_slots_to_place_Cells_in!_@_You_currently_have_$_slot_unlocks_left,_use_them_wisely!"),
            "displayOrder": 5,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(10, <SushiStationUpgradeModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 20,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Cell_Biology"),
            "maxLevel": 9999,
            "costExponent": 1.21,
            "bonusPerLevel": 20,
            "costMultiplier": 0,
            "description": new GameText("Cells_now_gain_+$_EXP_every_time_they_attack!_@_Each_LV_boosts_that_cell's_damage_permanently_by_1.01x_@_Also_this_upgrade_gives_+{%_Cell_EXP_gain,_why_not_right?"),
            "displayOrder": 12,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(11, <SushiStationUpgradeModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Cell_Evolution"),
            "maxLevel": 9999,
            "costExponent": 1.65,
            "bonusPerLevel": 10,
            "costMultiplier": 0,
            "description": new GameText("Multiply_the_EXP_gain_for_all_cells_by_}x_when_dealing_damage!"),
            "displayOrder": 38,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(12, <SushiStationUpgradeModel>{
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
            "name": new GameText("DPS_Biometrics"),
            "maxLevel": 1,
            "costExponent": 1,
            "bonusPerLevel": 1,
            "costMultiplier": 1.5,
            "description": new GameText("Adds_the_DPS_Biometer!_Get_a_permanent_multiplier_to_Bloodcell_gain_based_on_your_best_ever_DPS!"),
            "displayOrder": 9,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(13, <SushiStationUpgradeModel>{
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
            "name": new GameText("Proximity_Stimulus"),
            "maxLevel": 5,
            "costExponent": 2000,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("During_the_Operation,_cells_whose_core_are_in_any_slot_next_to_the_obstruction_deal_}x_DMG_and_SPD._This_is_designated_by_the_green_symbol!"),
            "displayOrder": 31,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(14, <SushiStationUpgradeModel>{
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
            "name": new GameText("Cells_of_Three,_Better_They_Be!"),
            "maxLevel": 1,
            "costExponent": 1,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Every_3rd,_6th,_9th,_12th,_etc,_of_a_specific_cell_type_placed_in_the_Jelly_gives_2x_more_passive_effect_than_normal!_@_For_example,_the_3rd_Amoeba_gives_+20%_not_+10%_DMG!"),
            "displayOrder": 21,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(15, <SushiStationUpgradeModel>{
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
            "name": new GameText("Viral_Injection"),
            "maxLevel": 4,
            "costExponent": 10000,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Increases_the_total_number_of_Virus_Cells_you_can_place_in_the_Jelly!_Currently,_you_can_only_place_$_Virus_Cells."),
            "displayOrder": 26,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(16, <SushiStationUpgradeModel>{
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
            "name": new GameText("Feverizer"),
            "maxLevel": 6,
            "costExponent": 250,
            "bonusPerLevel": 1,
            "costMultiplier": 0.04,
            "description": new GameText("Unlock_the_Fever_Inducer_tool,_allowing_you_to_freely_select_from_{_different_effects_which_last_for_the_whole_Operation!"),
            "displayOrder": 18,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(17, <SushiStationUpgradeModel>{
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
            "name": new GameText("Cell_Mutilation"),
            "maxLevel": 20,
            "costExponent": 40,
            "bonusPerLevel": 1,
            "costMultiplier": 0.2,
            "description": new GameText("Cells_now_get_a_+$%_DMG_multi_per_Cell_LV!"),
            "displayOrder": 15,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(18, <SushiStationUpgradeModel>{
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
            "name": new GameText("Cell_Destruction_I"),
            "maxLevel": 9999,
            "costExponent": 1.15,
            "bonusPerLevel": 5,
            "costMultiplier": 0,
            "description": new GameText("Boost_the_damage_of_all_Cells_by_+{%_during_the_Operation"),
            "displayOrder": 4,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(19, <SushiStationUpgradeModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Cell_Destruction_II"),
            "maxLevel": 9999,
            "costExponent": 1.22,
            "bonusPerLevel": 10,
            "costMultiplier": 0,
            "description": new GameText("Boost_the_damage_of_all_Cells_by_an_extra_+{%_during_the_Operation"),
            "displayOrder": 10,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(20, <SushiStationUpgradeModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 25,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Cell_Destruction_III"),
            "maxLevel": 9999,
            "costExponent": 1.51,
            "bonusPerLevel": 25,
            "costMultiplier": 0,
            "description": new GameText("Boost_the_damage_of_all_Cells_by_a_further_+{%_during_the_Operation"),
            "displayOrder": 22,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(21, <SushiStationUpgradeModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Cell_Desolation_I"),
            "maxLevel": 9999,
            "costExponent": 1.35,
            "bonusPerLevel": 3,
            "costMultiplier": 0,
            "description": new GameText("Multiply_the_damage_of_all_Cells_by_}x_during_the_Operation"),
            "displayOrder": 28,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(22, <SushiStationUpgradeModel>{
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
            "name": new GameText("Cell_Desolation_II"),
            "maxLevel": 9999,
            "costExponent": 2.1,
            "bonusPerLevel": 15,
            "costMultiplier": 0,
            "description": new GameText("Multiply_the_damage_of_all_Cells_by_}x_during_the_Operation"),
            "displayOrder": 36,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(23, <SushiStationUpgradeModel>{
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
            "name": new GameText("Bloodcell_Coagulation"),
            "maxLevel": 9999,
            "costExponent": 1.1,
            "bonusPerLevel": 5,
            "costMultiplier": 0,
            "description": new GameText("You_now_get_+$_Bloodcells_every_1_DMG_dealt!_@_This_is_currency,_spend_them_on_upgrades!_@_This_upgrade_gives_+{%_Bloodcell_Gain."),
            "displayOrder": 1,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(24, <SushiStationUpgradeModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Bloodletting_I"),
            "maxLevel": 9999,
            "costExponent": 1.15,
            "bonusPerLevel": 10,
            "costMultiplier": 0,
            "description": new GameText("Earn_+{%_more_Bloodcells_during_the_Operation"),
            "displayOrder": 7,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(25, <SushiStationUpgradeModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 25,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Bloodletting_II"),
            "maxLevel": 9999,
            "costExponent": 1.32,
            "bonusPerLevel": 25,
            "costMultiplier": 0,
            "description": new GameText("Earn_an_extra_+{%_more_Bloodcells_during_the_Operation"),
            "displayOrder": 19,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(26, <SushiStationUpgradeModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Blood_Tribunal_I"),
            "maxLevel": 9999,
            "costExponent": 1.4,
            "bonusPerLevel": 3,
            "costMultiplier": 0,
            "description": new GameText("Multiply_all_Bloodcells_gained_during_the_Operation_by_}x"),
            "displayOrder": 37,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(27, <SushiStationUpgradeModel>{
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
            "name": new GameText("Blood_Tribunal_II"),
            "maxLevel": 9999,
            "costExponent": 1.85,
            "bonusPerLevel": 5,
            "costMultiplier": 0,
            "description": new GameText("Multiply_all_Bloodcells_gained_during_the_Operation_by_}x"),
            "displayOrder": 29,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(28, <SushiStationUpgradeModel>{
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
            "name": new GameText("Immuno_Weakening"),
            "maxLevel": 1,
            "costExponent": 1,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Each_individual_hit_from_Amoeba_Cell_attacks_weakens_the_obstruction,_increasing_all_DMG_by_1.01x_for_the_rest_of_the_operation!_This_is_shown_in_the_top-left."),
            "displayOrder": 16,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(29, <SushiStationUpgradeModel>{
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
            "name": new GameText("Stronkroid"),
            "maxLevel": 150,
            "costExponent": 1.3,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Unlock_the_Steroid_button!_When_pressed_during_the_Operation,_all_cells_attack_$x_faster_for_5_seconds"),
            "displayOrder": 23,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(30, <SushiStationUpgradeModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Cell_Adaptation_I"),
            "maxLevel": 9999,
            "costExponent": 1.12,
            "bonusPerLevel": 3,
            "costMultiplier": 0,
            "description": new GameText("Boost_the_EXP_gain_of_all_cells_by_+{%"),
            "displayOrder": 32,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(31, <SushiStationUpgradeModel>{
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
            "name": new GameText("Cell_Adaptation_II"),
            "maxLevel": 9999,
            "costExponent": 1.18,
            "bonusPerLevel": 5,
            "costMultiplier": 0,
            "description": new GameText("Boost_the_EXP_gain_of_all_cells_by_+{%"),
            "displayOrder": 24,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(32, <SushiStationUpgradeModel>{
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
            "name": new GameText("Cell_Metabolism"),
            "maxLevel": 10,
            "costExponent": 65,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Boost_the_DMG_of_all_cells_by_+{%_for_every_10_combined_LVs_of_all_Cells!_@_Total_bonus:_+$%_all_Cell_DMG"),
            "displayOrder": 27,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(33, <SushiStationUpgradeModel>{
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
            "name": new GameText("Cell_Dialysis"),
            "maxLevel": 25,
            "costExponent": 5.5,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Boost_Bloodcell_gain_by_+{%_for_every_LV_of_all_Cells._@_Total_bonus:_+$%_Bloodcell_gain"),
            "displayOrder": 13,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(34, <SushiStationUpgradeModel>{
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
            "name": new GameText("Lower_Cholesterol"),
            "maxLevel": 9999,
            "costExponent": 1.45,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Reduce_the_cost_of_all_upgrades_by_$%"),
            "displayOrder": 33,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(35, <SushiStationUpgradeModel>{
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
            "name": new GameText("Revival_Shots"),
            "maxLevel": 5,
            "costExponent": 1500,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("You_can_now_click_on_dead_cells_during_'Critical_Condition'_of_the_Operation_to_revive_them,_up_to_{_times!"),
            "displayOrder": 35,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(36, <SushiStationUpgradeModel>{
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
            "name": new GameText("Critical_Status"),
            "maxLevel": 1,
            "costExponent": 1,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("When_you_run_out_of_time_during_the_Operation,_instead_of_immediate_failure,_the_Jelly_goes_into_'Critical_Condition'_wherein_your_cells_die_one_by_one_until_they're_all_gone."),
            "displayOrder": 17,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(37, <SushiStationUpgradeModel>{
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
            "name": new GameText("Rift_Guy's_Upgrade"),
            "maxLevel": 0,
            "costExponent": 1,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Huh?_What??_ME_again???_Get_real,_OF_COURSE_I'm_here!"),
            "displayOrder": 39,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(38, <SushiStationUpgradeModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "name": new GameText("Daily_Transfusion"),
            "maxLevel": 20,
            "costExponent": 2.5,
            "bonusPerLevel": 10,
            "costMultiplier": 0.15,
            "description": new GameText("Automatically_get_+$_Bloodcells_each_day_you_login!_@_This_amount_is_equal_to_{%_of_the_most_Bloodcells_you've_ever_earned_in_a_single_operation!"),
            "displayOrder": 11,
            "dollarCurve": undefined
        }),
        new SushiStationUpgradeBase(39, <SushiStationUpgradeModel>{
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
            "name": new GameText("Operational_Bonuses"),
            "maxLevel": 1,
            "costExponent": 1.1,
            "bonusPerLevel": 1,
            "costMultiplier": 0,
            "description": new GameText("Each_successful_operation_gives_a_new_IdleOn_bonus_for_the_REST_of_the_game!_Check_them_out_in_the_BONUS_tap,_top_right_corner."),
            "displayOrder": 2,
            "dollarCurve": undefined
        })    
]
}
