import { ComponentKindEnum } from '../enum/componentKindEnum';
import { ComponentModel } from '../model/componentModel';
import { ConstructionBuildingModel } from '../model/constructionBuildingModel';
import { GameText } from '../model/gameText';

export class ConstructionBuildingBase { constructor(public index: number, public data: ConstructionBuildingModel) { } }



export const initConstructionBuildingRepo = () => {
    return [    
        new ConstructionBuildingBase(0, <ConstructionBuildingModel>{
            "name": new GameText("3D_Printer"),
            "description": new GameText("Using_the_new_Star_Talent_(on_the_2nd_tab_of_Star_Talents),_you_can_collect_samples_to_start_printing_resources!_"),
            "bonus": new GameText("_$_Player_Slots_Unlocked"),
            "levelUpReq": [
                {
                    "item": "Refinery1",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 11,
            "costIncrement": 1,
            "bonusIncrement": [
                1,
                30
            ],
            "misc": 10,
            "buildRequirementBase": 3,
            "unbuiltDescription": new GameText("Build_this_space_to_unlock_the_3D_Printer.")
        }),
        new ConstructionBuildingBase(1, <ConstructionBuildingModel>{
            "name": new GameText("Talent_Book_Library"),
            "description": new GameText("Relive_your_youth_by_checking_out_books,_and_further_relive_your_youth_by_never_returning_them!_Instead,_use_them_to_boost_your_talent_max_levels._"),
            "bonus": new GameText("_+{%_Checkout_Refresh_Speed"),
            "levelUpReq": [
                {
                    "item": "Refinery1",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 101,
            "costIncrement": 1.18,
            "bonusIncrement": [
                5,
                30
            ],
            "misc": 201,
            "buildRequirementBase": 200,
            "unbuiltDescription": new GameText("Build_this_space_to_unlock_the_Library._Wow!_What_a_game_changer!")
        }),
        new ConstructionBuildingBase(2, <ConstructionBuildingModel>{
            "name": new GameText("Death_Note"),
            "description": new GameText("Defeat_TONS_of_monsters_to_boost_your_Multikill_Rate_for_each_world._Upgrading_this_tower_also_boosts_your_base_Multikill_Bonus_in_all_worlds._"),
            "bonus": new GameText("_+{%_Multikill_Bonus"),
            "levelUpReq": [
                {
                    "item": "Refinery2",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 51,
            "costIncrement": 1.23,
            "bonusIncrement": [
                2,
                50
            ],
            "misc": 51,
            "buildRequirementBase": 2250,
            "unbuiltDescription": new GameText("Build_this_space_to_get_your_very_own_Death_Note_thingy._Anime_doesn't_actually_exist_around_here,_so_wipe_that_smirk_off_your_face!")
        }),
        new ConstructionBuildingBase(3, <ConstructionBuildingModel>{
            "name": new GameText("Salt_Lick"),
            "description": new GameText("Spend_refinery_salts_and_other_World_3_Resources_in_return_for_bonuses_from_the_hungry_blobulytes!_"),
            "bonus": new GameText("_$_Available_Upgrades"),
            "levelUpReq": [
                {
                    "item": "Refinery2",
                    "quantity": 20,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 11,
            "costIncrement": 2,
            "bonusIncrement": [
                1,
                30
            ],
            "misc": 10,
            "buildRequirementBase": 12000,
            "unbuiltDescription": new GameText("Build_this_space_to_unlock_a_way_to_unlock_other_bonuses_using_Salt!_Its_almost_like_you're_Summoning_more_bonuses_with_Salt,_so_you_can_speedrun_the_game_faster!")
        }),
        new ConstructionBuildingBase(4, <ConstructionBuildingModel>{
            "name": new GameText("Chest_Space"),
            "description": new GameText("Just_gives_more_Storage_Chest_slots,_straight_up._I_gotchu_dawg,_yeh._(Passive_Upgrade)_"),
            "bonus": new GameText("_+2_Storage_Chest_Slots_@_+{_more_Storage_Chest_Slots"),
            "levelUpReq": [
                {
                    "item": "Refinery2",
                    "quantity": 25,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 25,
            "costIncrement": 1.27,
            "bonusIncrement": [
                2,
                30
            ],
            "misc": 25,
            "buildRequirementBase": 25000,
            "unbuiltDescription": new GameText("Build_this_space_to_get_more_Storage_Chest_slots!_I_KNOW_RIGHT?_It's_about_time!!")
        }),
        new ConstructionBuildingBase(5, <ConstructionBuildingModel>{
            "name": new GameText("Cost_Cruncher"),
            "description": new GameText("Reduces_the_resource_costs_of_upgrading_buildings._Doesn't_affect_'building'_phase_cost_(Passive_Upgrade)_"),
            "bonus": new GameText("_-10%_Resource_Cost_@_-{%_more_Resource_Cost"),
            "levelUpReq": [
                {
                    "item": "Refinery3",
                    "quantity": 20,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 60,
            "costIncrement": 1.106,
            "bonusIncrement": [
                1,
                30
            ],
            "misc": 60,
            "buildRequirementBase": 60000,
            "unbuiltDescription": new GameText("Build_this_space_to_make_upgrading_other_Buildings_way_easier._Ok,_maybe_just_easier,_not_'way_easier'.")
        }),
        new ConstructionBuildingBase(6, <ConstructionBuildingModel>{
            "name": new GameText("Trapper_Drone"),
            "description": new GameText("Remotely_deploy_AND_collect_traps_to_and_from_any_discovered_critter_location!_Collect-all_is_based_on_Hunter's_Eagle_Eye_Talent._"),
            "bonus": new GameText("_+{%_Extra_critters_from_all_traps"),
            "levelUpReq": [
                {
                    "item": "Refinery3",
                    "quantity": 30,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 15,
            "costIncrement": 1.95,
            "bonusIncrement": [
                10,
                1
            ],
            "misc": 50,
            "buildRequirementBase": 100000,
            "unbuiltDescription": new GameText("Build_this_space_to_remotely_place,_collect_and_remove_Critter_Traps_to_and_from_any_location!_This_done_changin'_the_Trap_Game_fo'_real_yo!")
        }),
        new ConstructionBuildingBase(7, <ConstructionBuildingModel>{
            "name": new GameText("Automation_Arm"),
            "description": new GameText("Automate_some_of_the_more_tedious_actions_with_the_flip_of_a_switch!_Let_the_robots_do_the_dirty_work!_"),
            "bonus": new GameText("_+{_Automated_System,_controlled_via_@_the_Robotic_Arm."),
            "levelUpReq": [
                {
                    "item": "Refinery3",
                    "quantity": 50,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 5,
            "costIncrement": 4,
            "bonusIncrement": [
                1,
                1
            ],
            "misc": 5,
            "buildRequirementBase": 150000,
            "unbuiltDescription": new GameText("Build_this_space_to_harness_the_power_of_Automation!_Good_thing_you're_a_gamer,_thats_a_job_that_robots_will_never_replace.")
        }),
        new ConstructionBuildingBase(8, <ConstructionBuildingModel>{
            "name": new GameText("Atom_Collider"),
            "description": new GameText("Accelerate_enough_material_to_high_speeds,_and_you_can_create_the_first_physical_atoms_in_this_pixellated_world!_"),
            "bonus": new GameText("_Upgrade_costs_for_atoms_are_{%_cheaper_(Increases_every_10_lvs)."),
            "levelUpReq": [
                {
                    "item": "Refinery6",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 200,
            "costIncrement": 1.14,
            "bonusIncrement": [
                0.1,
                0.1
            ],
            "misc": 200,
            "buildRequirementBase": 50000000,
            "unbuiltDescription": new GameText("Build_this_space_because_it's_the_last_one..._I_mean_what_else_are_you_gonna_do?")
        }),
        new ConstructionBuildingBase(9, <ConstructionBuildingModel>{
            "name": new GameText("Pulse_Mage"),
            "description": new GameText("Zaps_a_single_nearby_monster._@_Has_fast_speed,_and_low_damage._"),
            "bonus": new GameText("_+{%_Damage_@_+}%_Lower_Upgrade_Costs_in_Worship"),
            "levelUpReq": [
                {
                    "item": "Refinery1",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 50,
            "costIncrement": 1.365,
            "bonusIncrement": [
                15,
                1.4
            ],
            "misc": 130,
            "buildRequirementBase": 5,
            "unbuiltDescription": new GameText("Build_this_space_to_get_your_first_Wizard_Defender._This_one_will_zap_nearby_monsters_as_they_run_by!")
        }),
        new ConstructionBuildingBase(10, <ConstructionBuildingModel>{
            "name": new GameText("Fireball_Lobber"),
            "description": new GameText("Lobs_exploding_fireballs._@_Has_medium_speed,_and_medium_damage._"),
            "bonus": new GameText("_+{%_Damage_@_+}%_Lower_Upgrade_Costs_in_Worship"),
            "levelUpReq": [
                {
                    "item": "Refinery1",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 50,
            "costIncrement": 1.33,
            "bonusIncrement": [
                20,
                1.5
            ],
            "misc": 130,
            "buildRequirementBase": 100,
            "unbuiltDescription": new GameText("Build_this_space_to_get_your_second_Wizard_Defender._This_one_will_throw_exploding_fireballs_toward_monsters,_which_explode!_Did_I_mention_the_fireballs_EXPLODE!")
        }),
        new ConstructionBuildingBase(11, <ConstructionBuildingModel>{
            "name": new GameText("Boulder_Roller"),
            "description": new GameText("Rolls_a_boulder_forward._@_Has_slow_speed,_and_medium_damage,_but_reliably_hits_multiple_enemies._"),
            "bonus": new GameText("_+{%_Damage_@_+}%_Lower_Upgrade_Costs_in_Worship"),
            "levelUpReq": [
                {
                    "item": "Refinery2",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 50,
            "costIncrement": 1.276,
            "bonusIncrement": [
                25,
                1.6
            ],
            "misc": 130,
            "buildRequirementBase": 700,
            "unbuiltDescription": new GameText("Build_this_space_to_get_your_third_Wizard_Defender._This_one_will_roll_a_boulder_at_the_monsters,_squashing_them_into_inedible_pancakes!")
        }),
        new ConstructionBuildingBase(12, <ConstructionBuildingModel>{
            "name": new GameText("Frozone_Malone"),
            "description": new GameText("Casts_a_wave_of_freezing_snow._@_Has_slow_speed,_but_can_stack_it's_effect_with_other_Freeze_Towers._"),
            "bonus": new GameText("_+{%_Range_@_+}%_Lower_Upgrade_Costs_in_Worship"),
            "levelUpReq": [
                {
                    "item": "Refinery2",
                    "quantity": 7,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 50,
            "costIncrement": 1.246,
            "bonusIncrement": [
                1.5,
                1.6
            ],
            "misc": 130,
            "buildRequirementBase": 5000,
            "unbuiltDescription": new GameText("Build_this_space_to_get_your_fourth_Wizard_Defender._This_one_will_freeze_monsters..._pretty_cool,_right?")
        }),
        new ConstructionBuildingBase(13, <ConstructionBuildingModel>{
            "name": new GameText("Stormcaller"),
            "description": new GameText("Smites_enemies_with_lightning_@_Has_super_slow_speed,_but_high_damage._"),
            "bonus": new GameText("_+{%_Damage_@_+}%_Lower_Upgrade_Costs_in_Worship"),
            "levelUpReq": [
                {
                    "item": "Refinery3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 50,
            "costIncrement": 1.23,
            "bonusIncrement": [
                30,
                1.7
            ],
            "misc": 130,
            "buildRequirementBase": 40000,
            "unbuiltDescription": new GameText("Build_this_space_to_get_your_fifth_Wizard_Defender._This_one_will_smite_the_monsters_for_their_sins!_I_mean,_sure,_you're_the_one_murdering_them,_but_they're_monsters!")
        }),
        new ConstructionBuildingBase(14, <ConstructionBuildingModel>{
            "name": new GameText("Party_Starter"),
            "description": new GameText("Confetti!_@_Has_no_function_other_than_its_Trait_Boosts._"),
            "bonus": new GameText("_+{%_Range_@_+}%_Lower_Upgrade_Costs_in_Worship"),
            "levelUpReq": [
                {
                    "item": "Refinery3",
                    "quantity": 9,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 50,
            "costIncrement": 1.222,
            "bonusIncrement": [
                4,
                1.7
            ],
            "misc": 130,
            "buildRequirementBase": 125000,
            "unbuiltDescription": new GameText("Build_this_space_to_get_your_sixth_Wizard_Defender._This_one_will_rock_and_roll_all_night,_and_party_every_day!_I_don't_know_how_he_got_his_wizarding_license,_but_he_did_and_now_that's_your_problem!")
        }),
        new ConstructionBuildingBase(15, <ConstructionBuildingModel>{
            "name": new GameText("Kraken_Cosplayer"),
            "description": new GameText("Summons_eyeball_defenders._@_Has_slow_speed,_and_just_keeps_monsters_away._"),
            "bonus": new GameText("_+{%_Spawn_Rate_@_+}%_Lower_Upgrade_Costs_in_Worship"),
            "levelUpReq": [
                {
                    "item": "Refinery4",
                    "quantity": 7,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 50,
            "costIncrement": 1.22,
            "bonusIncrement": [
                3,
                1.6
            ],
            "misc": 130,
            "buildRequirementBase": 400000,
            "unbuiltDescription": new GameText("Build_this_space_to_get_your_seventh_Wizard_Defender._This_one_will_summon_giant_eyeballs,_which_boop_into_enemies!_Eye_think_you're_gonna_love_this_one!")
        }),
        new ConstructionBuildingBase(16, <ConstructionBuildingModel>{
            "name": new GameText("Poisonic_Elder"),
            "description": new GameText("Poisons_enemies._@_Has_slow_speed,_but_great_AoE_for_hitting_large_crowds_of_mobs._"),
            "bonus": new GameText("_+{%_Damage_@_+}%_Lower_Upgrade_Costs_in_Worship"),
            "levelUpReq": [
                {
                    "item": "Refinery5",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 50,
            "costIncrement": 1.21,
            "bonusIncrement": [
                15,
                1.6
            ],
            "misc": 130,
            "buildRequirementBase": 1000000,
            "unbuiltDescription": new GameText("Build_this_space_to_get_your_eigth_Wizard_Defender._This_one_is_real_smelly._That's_his_thing,_he_stinks.")
        }),
        new ConstructionBuildingBase(17, <ConstructionBuildingModel>{
            "name": new GameText("Voidinator"),
            "description": new GameText("Casts_a_wave_of_null_and_void,_removing_enemy_colours._"),
            "bonus": new GameText("_+{%_Range_@_+}%_Lower_Upgrade_Costs_in_Worship"),
            "levelUpReq": [
                {
                    "item": "Refinery6",
                    "quantity": 20,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 50,
            "costIncrement": 1.4,
            "bonusIncrement": [
                0.7,
                0.8
            ],
            "misc": 130,
            "buildRequirementBase": 3500000,
            "unbuiltDescription": new GameText("Build_this_space_to_get_your_last_Wizard_Defender._This_one_is_crazy_good..._kinda_makes_all_the_other_tower_wizards_pointless.")
        }),
        new ConstructionBuildingBase(18, <ConstructionBuildingModel>{
            "name": new GameText("Woodular_Shrine"),
            "description": new GameText("This_shrine_increases_the_Total_Damage_of_all_characters_on_the_same_map._Level_it_up_by_claiming_AFK_Gains_on_the_same_map._"),
            "bonus": new GameText("_+{%_Level_Up_Rate"),
            "levelUpReq": [
                {
                    "item": "Refinery1",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 100,
            "costIncrement": 1.16,
            "bonusIncrement": [
                10,
                30
            ],
            "misc": 200,
            "buildRequirementBase": 10,
            "unbuiltDescription": new GameText("Build_this_space_to_get_your_first_Shrine._You_can_place_it_anywhere_in_the_game,_and_it_will_boost_all_characters_in_that_map!_This_one_boosts_damage!")
        }),
        new ConstructionBuildingBase(19, <ConstructionBuildingModel>{
            "name": new GameText("Isaccian_Shrine"),
            "description": new GameText("This_shrine_increases_the_Max_HP_and_Total_Defence_of_characters_on_the_same_map._Level_it_up_by_claiming_AFK_Gains_on_the_same_map._"),
            "bonus": new GameText("_+{%_Level_Up_Rate"),
            "levelUpReq": [
                {
                    "item": "Refinery1",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 100,
            "costIncrement": 1.15,
            "bonusIncrement": [
                10,
                30
            ],
            "misc": 200,
            "buildRequirementBase": 250,
            "unbuiltDescription": new GameText("Build_this_space_to_get_your_second_Shrine._This_one_is_full_of_life,_as_well_as_pulmonary_veins_and_arteries.")
        }),
        new ConstructionBuildingBase(20, <ConstructionBuildingModel>{
            "name": new GameText("Crystal_Shrine"),
            "description": new GameText("This_shrine_increases_Shrine_Level_Up_Rate_for_all_other_shrines_on_the_same_map._Level_it_up_by_claiming_AFK_Gains_on_the_same_map._"),
            "bonus": new GameText("_+{%_Level_Up_Rate"),
            "levelUpReq": [
                {
                    "item": "Refinery2",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 100,
            "costIncrement": 1.13,
            "bonusIncrement": [
                10,
                30
            ],
            "misc": 200,
            "buildRequirementBase": 1000,
            "unbuiltDescription": new GameText("Build_this_space_to_get_your_third_Shrine!_This_one_is_a_bit_of_a_brain_bender,_it's_kinda_like_a_shrine_for_shrines.")
        }),
        new ConstructionBuildingBase(21, <ConstructionBuildingModel>{
            "name": new GameText("Pantheon_Shrine"),
            "description": new GameText("This_shrine_increases_the_Carry_Capacity_of_all_characters_on_the_same_map._Level_it_up_by_claiming_AFK_Gains_on_the_same_map._"),
            "bonus": new GameText("_+{%_Level_Up_Rate"),
            "levelUpReq": [
                {
                    "item": "Refinery2",
                    "quantity": 7,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 100,
            "costIncrement": 1.115,
            "bonusIncrement": [
                10,
                30
            ],
            "misc": 200,
            "buildRequirementBase": 7500,
            "unbuiltDescription": new GameText("Build_this_space_to_get_your_fourth_Shrine._This_one's_for_all_you_institutional_bankers_out_there!_I'm_sure_I_speak_for_everyone_born_after_2008_when_I_say,_you're_the_best!")
        }),
        new ConstructionBuildingBase(22, <ConstructionBuildingModel>{
            "name": new GameText("Clover_Shrine"),
            "description": new GameText("This_shrine_increases_the_Drop_Rate_of_all_characters_on_the_same_map._Level_it_up_by_claiming_AFK_Gains_on_the_same_map._"),
            "bonus": new GameText("_+{%_Level_Up_Rate"),
            "levelUpReq": [
                {
                    "item": "Refinery3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 100,
            "costIncrement": 1.11,
            "bonusIncrement": [
                10,
                30
            ],
            "misc": 200,
            "buildRequirementBase": 40000,
            "unbuiltDescription": new GameText("Build_this_space_to_get_your_fifth_Shrine._This_one_is_green.")
        }),
        new ConstructionBuildingBase(23, <ConstructionBuildingModel>{
            "name": new GameText("Summereading_Shrine"),
            "description": new GameText("This_shrine_increases_all_EXP_gain_for_all_characters_on_the_same_map._Level_it_up_by_claiming_AFK_Gains_on_the_same_map._"),
            "bonus": new GameText("_+{%_Level_Up_Rate"),
            "levelUpReq": [
                {
                    "item": "Refinery3",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 100,
            "costIncrement": 1.106,
            "bonusIncrement": [
                10,
                30
            ],
            "misc": 200,
            "buildRequirementBase": 200000,
            "unbuiltDescription": new GameText("Build_this_space_to_get_your_sixth_Shrine._This_one_is_a_pile_of_books,_which_will_somehow_give_you_a_boost_even_though_we_both_know_you_don't_read.")
        }),
        new ConstructionBuildingBase(24, <ConstructionBuildingModel>{
            "name": new GameText("Crescent_Shrine"),
            "description": new GameText("This_shrine_increases_Crystal_and_Giant_Spawn_chance,_and_Active_EXP_gain,_of_all_characters_on_the_same_map._"),
            "bonus": new GameText("_+{%_Level_Up_Rate"),
            "levelUpReq": [
                {
                    "item": "Refinery4",
                    "quantity": 12,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 100,
            "costIncrement": 1.106,
            "bonusIncrement": [
                10,
                30
            ],
            "misc": 200,
            "buildRequirementBase": 2000000,
            "unbuiltDescription": new GameText("Build_this_space_to_get_your_seventh_Shrine._This_one_is_practically_worthless,_and_will_be_forgotten_about_within_a_week_of_being_unlocked.")
        }),
        new ConstructionBuildingBase(25, <ConstructionBuildingModel>{
            "name": new GameText("Undead_Shrine"),
            "description": new GameText("This_shrine_increases_the_Respawn_rate_of_all_monsters_on_the_same_map._"),
            "bonus": new GameText("_+{%_Level_Up_Rate"),
            "levelUpReq": [
                {
                    "item": "Refinery5",
                    "quantity": 14,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 100,
            "costIncrement": 1.1,
            "bonusIncrement": [
                10,
                30
            ],
            "misc": 200,
            "buildRequirementBase": 7000000,
            "unbuiltDescription": new GameText("Build_this_space_to_get_your_eigth_Shrine!_Dang,_we're_close_to_the_end,_I'm_gonna_miss_vaguely_describing_upcoming_shrines_to_you!_Anyway,_this_one's_spooky_and_scary.")
        }),
        new ConstructionBuildingBase(26, <ConstructionBuildingModel>{
            "name": new GameText("Primordial_Shrine"),
            "description": new GameText("This_shrine_increases_the_AFK_Gain_Rate_of_all_characters_on_the_same_map._"),
            "bonus": new GameText("_+{%_Level_Up_Rate"),
            "levelUpReq": [
                {
                    "item": "Refinery6",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 100,
            "costIncrement": 1.09,
            "bonusIncrement": [
                10,
                30
            ],
            "misc": 200,
            "buildRequirementBase": 60000000,
            "unbuiltDescription": new GameText("Build_this_space_to_get_your_last_Shrine._Yep,_definitely_the_last_one._No_need_to_look_for_a_10th_shrine_anywhere..._yet...")
        })    
]
}
