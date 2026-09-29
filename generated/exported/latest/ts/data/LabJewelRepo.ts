import { ComponentKindEnum } from '../enum/componentKindEnum';
import { ComponentModel } from '../model/componentModel';
import { GameText } from '../model/gameText';
import { LabJewelModel } from '../model/labJewelModel';

export class LabJewelBase { constructor(public index: number, public data: LabJewelModel) { } }



export const initLabJewelRepo = () => {
    return [    
        new LabJewelBase(0, <LabJewelModel>{
            "name": new GameText("Amethyst_Rhinestone"),
            "x": 76,
            "y": 134,
            "reach": 90,
            "effect": new GameText("Meal_cooking_is_}x_faster._This_bonus_is_applied_TWICE_if_all_3_purple_jewels_are_active."),
            "description": new GameText("Boosts_Meal_Cooking_speed"),
            "bonusGiven": 1.5,
            "requirements": [
                {
                    "item": "Quest66",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 2000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "0",
                    "quantity": 200,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new LabJewelBase(1, <LabJewelModel>{
            "name": new GameText("Purple_Navette"),
            "x": 164,
            "y": 412,
            "reach": 90,
            "effect": new GameText("'Animal_Farm'_mainframe_bonus_gives_an_additional_+}%_per_species._If_Animal_Farm_is_not_active,_then_this_does_nothing."),
            "description": new GameText("Bolsters_'Animal_Farm'"),
            "bonusGiven": 0.5,
            "requirements": [
                {
                    "item": "Quest35",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 2000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "1",
                    "quantity": 200,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new LabJewelBase(2, <LabJewelModel>{
            "name": new GameText("Purple_Rhombol"),
            "x": 163,
            "y": 218,
            "reach": 90,
            "effect": new GameText("All_players_get_+}%_Lab_EXP_gain."),
            "description": new GameText("Boosts_Lab_EXP_gain"),
            "bonusGiven": 40,
            "requirements": [
                {
                    "item": "Timecandy1",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "5",
                    "quantity": 2000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "2",
                    "quantity": 200,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new LabJewelBase(3, <LabJewelModel>{
            "name": new GameText("Sapphire_Rhinestone"),
            "x": 246,
            "y": 110,
            "reach": 90,
            "effect": new GameText("Construction_slot_1_is_now_trimmed_up,_and_has_}x_building_Speed._Also_trims_slot_2_if_all_4_blue_jewels_are_active."),
            "description": new GameText("Trims_up_a_construction_slot"),
            "bonusGiven": 3,
            "requirements": [
                {
                    "item": "Quest15",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "7",
                    "quantity": 5000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "3",
                    "quantity": 400,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new LabJewelBase(4, <LabJewelModel>{
            "name": new GameText("Sapphire_Navette"),
            "x": 277,
            "y": 394,
            "reach": 90,
            "effect": new GameText("All_players_get_+}%_All_Stat._STR,_AGI,_WIS,_and_LUCK_to_boot."),
            "description": new GameText("Boosts_all_stats"),
            "bonusGiven": 3,
            "requirements": [
                {
                    "item": "TreeInterior1b",
                    "quantity": 25,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "9",
                    "quantity": 5000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "4",
                    "quantity": 400,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new LabJewelBase(5, <LabJewelModel>{
            "name": new GameText("Sapphire_Rhombol"),
            "x": 470,
            "y": 294,
            "reach": 90,
            "effect": new GameText("Even_if_this_jewel_is_off,_all_players_within_a_150px_radius_of_this_jewel,_shown_by_the_circle,_have_+25%_Line_Width._@_Also_gives_+}%_Breeding_EXP,_but_only_when_active."),
            "description": new GameText("Emits_a_'Line_Width'_Aura"),
            "bonusGiven": 25,
            "requirements": [
                {
                    "item": "Sewers1b",
                    "quantity": 30,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "11",
                    "quantity": 5000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "5",
                    "quantity": 400,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new LabJewelBase(6, <LabJewelModel>{
            "name": new GameText("Sapphire_Pyramite"),
            "x": 490,
            "y": 112,
            "reach": 90,
            "effect": new GameText("Every_24_hours,_the_}_lowest_level_Kitchen_Upgrades_across_all_owned_kitchens_gain_+1_Lv."),
            "description": new GameText("Automatically_levels_up_kitchens"),
            "bonusGiven": 2,
            "requirements": [
                {
                    "item": "Quest38",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "13",
                    "quantity": 5000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "6",
                    "quantity": 400,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new LabJewelBase(7, <LabJewelModel>{
            "name": new GameText("Pyrite_Rhinestone"),
            "x": 552,
            "y": 163,
            "reach": 90,
            "effect": new GameText("'No_Bubble_Left_Behind'_mainframe_bonus_gives_+}_levels_instead_of_+1,_and_does_so_for_the_lowest_4_bubbles_instead_of_3."),
            "description": new GameText("Bolsters_'No_Bubble_Left_Behind'"),
            "bonusGiven": 2,
            "requirements": [
                {
                    "item": "DesertA1b",
                    "quantity": 50,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "15",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "7",
                    "quantity": 1500,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new LabJewelBase(8, <LabJewelModel>{
            "name": new GameText("Pyrite_Navette"),
            "x": 646,
            "y": 407,
            "reach": 90,
            "effect": new GameText("All_players_get_}x_'non-consume'_chance,_and_raises_the_max_chance_from_90%_to_98%,_allowing_for_longer_AFK_with_food."),
            "description": new GameText("Boosts_'non-consume'_chance"),
            "bonusGiven": 3,
            "requirements": [
                {
                    "item": "EquipmentPants19",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "17",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "8",
                    "quantity": 1500,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new LabJewelBase(9, <LabJewelModel>{
            "name": new GameText("Pyrite_Rhombol"),
            "x": 680,
            "y": 319,
            "reach": 90,
            "effect": new GameText("All_mainframe_bonuses_and_jewels_have_a_}%_larger_connection_range,_except_for_this_jewel._This_jewel_has_an_80px_connection_range_no_matter_what!"),
            "description": new GameText("Boosts_mainframe_connection_range"),
            "bonusGiven": 30,
            "requirements": [
                {
                    "item": "DesertA3b",
                    "quantity": 50,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "19",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "9",
                    "quantity": 1500,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new LabJewelBase(10, <LabJewelModel>{
            "name": new GameText("Pyrite_Pyramite"),
            "x": 847,
            "y": 105,
            "reach": 90,
            "effect": new GameText("All_players_deal_1.}x_more_damage._This_bonus_is_applied_TWICE_if_all_4_Orange_Jewels_are_active."),
            "description": new GameText("Boosts_player_damage"),
            "bonusGiven": 10,
            "requirements": [
                {
                    "item": "DesertC2b",
                    "quantity": 50,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "21",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "10",
                    "quantity": 1500,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new LabJewelBase(11, <LabJewelModel>{
            "name": new GameText("Emerald_Rhinestone"),
            "x": 998,
            "y": 404,
            "reach": 90,
            "effect": new GameText("}%_reduced_incubation_egg_time._Mo_eggs_mo_problems_tho,_fo_sho."),
            "description": new GameText("Reduces_egg_incubation_time"),
            "bonusGiven": 28,
            "requirements": [
                {
                    "item": "BabaYagaETC",
                    "quantity": 1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "23",
                    "quantity": 25000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "11",
                    "quantity": 5000,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new LabJewelBase(12, <LabJewelModel>{
            "name": new GameText("Emerald_Navette"),
            "x": 1079,
            "y": 233,
            "reach": 90,
            "effect": new GameText("All_players_have_}_higher_base_efficiency_in_all_skills,_and_+10%_skill_action_speed._This_bonus_is_applied_TWICE_if_all_5_Green_Jewels_are_active."),
            "description": new GameText("Boosts_player_efficiency"),
            "bonusGiven": 200,
            "requirements": [
                {
                    "item": "SnowA2a",
                    "quantity": 80,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "25",
                    "quantity": 25000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "12",
                    "quantity": 5000,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new LabJewelBase(13, <LabJewelModel>{
            "name": new GameText("Emerald_Rhombol"),
            "x": 1085,
            "y": 121,
            "reach": 90,
            "effect": new GameText("'Fungi_Finger_Pocketer'_mainframe_bonus_gives_an_additional_+}%_cash_bonus_per_million_mushroom_kills"),
            "description": new GameText("Bolsters_'Fungi_Finger_Pocketer'"),
            "bonusGiven": 1,
            "requirements": [
                {
                    "item": "SnowB2a",
                    "quantity": 120,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "27",
                    "quantity": 25000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "13",
                    "quantity": 5000,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new LabJewelBase(14, <LabJewelModel>{
            "name": new GameText("Emerald_Pyramite"),
            "x": 1167,
            "y": 390,
            "reach": 90,
            "effect": new GameText("Meal_cooking_is_}%_faster_for_every_25_total_upgrade_levels_across_all_kitchens._@_Total_Bonus:_{%_speed"),
            "description": new GameText("Boosts_Meal_Cooking_speed"),
            "bonusGiven": 1,
            "requirements": [
                {
                    "item": "SnowC4a",
                    "quantity": 150,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "29",
                    "quantity": 25000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "14",
                    "quantity": 5000,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new LabJewelBase(15, <LabJewelModel>{
            "name": new GameText("Emerald_Ulthurite"),
            "x": 1300,
            "y": 208,
            "reach": 90,
            "effect": new GameText("Shiny_Mobs_in_the_Fenceyard_level_up_their_Passive_Bonuses_+}%_faster"),
            "description": new GameText("Boosts_Shiny_Mob_level_up_rate"),
            "bonusGiven": 30,
            "requirements": [
                {
                    "item": "GalaxyA2b",
                    "quantity": 200,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "31",
                    "quantity": 25000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "15",
                    "quantity": 5000,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new LabJewelBase(16, <LabJewelModel>{
            "name": new GameText("Black_Diamond_Rhinestone"),
            "x": 1365,
            "y": 100,
            "reach": 90,
            "effect": new GameText("All_meals_now_give_a_1.}x_higher_bonus!_Go_ahead_and_check_it_out_at_the_Dinner_Menu!_@_Doesn't_apply_to_the_meal_that_gives_Line_Width_bonus."),
            "description": new GameText("Bolsters_meals"),
            "bonusGiven": 16,
            "requirements": [
                {
                    "item": "GalaxyC1b",
                    "quantity": 300,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "33",
                    "quantity": 100000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "15",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new LabJewelBase(17, <LabJewelModel>{
            "name": new GameText("Black_Diamond_Ulthurite"),
            "x": 1389,
            "y": 408,
            "reach": 90,
            "effect": new GameText("'Unadulterated_Banking_Fury'_gives_an_additional_+}%_Total_Damage_per_greened_stack."),
            "description": new GameText("Bolsters_'Unadulterated_Banking_Fury'"),
            "bonusGiven": 1,
            "requirements": [
                {
                    "item": "Critter10A",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "35",
                    "quantity": 100000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "16",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new LabJewelBase(18, <LabJewelModel>{
            "name": new GameText("Pure_Opal_Rhinestone"),
            "x": 1619,
            "y": 203,
            "reach": 90,
            "effect": new GameText("'Slab_Sovereignty'_gives_an_additional_}%_boost_to_all_Slab_Bonuses!"),
            "description": new GameText("Bolsters_'Slab_Sovereignty'"),
            "bonusGiven": 20,
            "requirements": [
                {
                    "item": "SpiA1",
                    "quantity": 3000000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "53",
                    "quantity": 1000000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "20",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new LabJewelBase(19, <LabJewelModel>{
            "name": new GameText("Pure_Opal_Navette"),
            "x": 1846,
            "y": 410,
            "reach": 80,
            "effect": new GameText("+}%_higher_effects_from_all_active_bonuses_and_jewels_within_the_Mainframe,_except_for_Spelunker_Obol._@_This_is_a_multiplier,_so_+10%_would_be_1.10x,_ya_feel_me?_@_This_bonus_always_has_a_80px_connection_range_no_matter_what!"),
            "description": new GameText("Boosts_entire_Lab"),
            "bonusGiven": 10,
            "requirements": [
                {
                    "item": "SpiB2b",
                    "quantity": 1000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "58",
                    "quantity": 10000000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "21",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new LabJewelBase(20, <LabJewelModel>{
            "name": new GameText("Pure_Opal_Rhombol"),
            "x": 2040,
            "y": 96,
            "reach": 90,
            "effect": new GameText("'Depot_Studies_PhD'_gives_an_additional_}%_boost_to_all_Crop_Depot_bonuses!"),
            "description": new GameText("Bolsters_'Depot_Studies_PhD'"),
            "bonusGiven": 10,
            "requirements": [
                {
                    "item": "Critter11A",
                    "quantity": 5000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "62",
                    "quantity": 100000000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "22",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new LabJewelBase(21, <LabJewelModel>{
            "name": new GameText("Deadly_Wrath_Jewel"),
            "x": 1815,
            "y": 96,
            "reach": 100,
            "effect": new GameText("+}%_extra_Deathbringer_Bones._@_This_bonus_always_has_a_100px_connection_range_no_matter_what!"),
            "description": new GameText("Boosts_entire_Lab"),
            "bonusGiven": 50,
            "requirements": [
                {
                    "item": "SpiB2b",
                    "quantity": 1000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "58",
                    "quantity": 10000000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "21",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new LabJewelBase(22, <LabJewelModel>{
            "name": new GameText("North_Winds_Jewel"),
            "x": 1728,
            "y": 421,
            "reach": 100,
            "effect": new GameText("+}%_extra_Windwalker_Dust._@_This_bonus_always_has_a_100px_connection_range_no_matter_what!"),
            "description": new GameText("Boosts_entire_Lab"),
            "bonusGiven": 50,
            "requirements": [
                {
                    "item": "SpiB2b",
                    "quantity": 1000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "58",
                    "quantity": 10000000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "21",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new LabJewelBase(23, <LabJewelModel>{
            "name": new GameText("Eternal_Energy_Jewel"),
            "x": 2042,
            "y": 410,
            "reach": 100,
            "effect": new GameText("+}%_extra_Arcane_Cultist_Tachyons._@_This_bonus_always_has_a_100px_connection_range_no_matter_what!"),
            "description": new GameText("Boosts_entire_Lab"),
            "bonusGiven": 50,
            "requirements": [
                {
                    "item": "SpiB2b",
                    "quantity": 1000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "58",
                    "quantity": 10000000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "21",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        })    
]
}
