import { ComponentKindEnum } from '../enum/componentKindEnum';
import { ComponentModel } from '../model/componentModel';
import { GameText } from '../model/gameText';
import { LabChipModel } from '../model/labChipModel';

export class LabChipBase { constructor(public index: number, public data: LabChipModel) { } }



export const initLabChipRepo = () => {
    return [    
        new LabChipBase(0, <LabChipModel>{
            "name": new GameText("Grounded_Nanochip"),
            "bonus": new GameText("+{%_Total_Defence"),
            "description": new GameText("Boosts_total_defence"),
            "requirements": [
                {
                    "item": "Copper",
                    "quantity": 20000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "0",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "0",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": false,
            "stat": new GameText("def"),
            "baseValue": 10
        }),
        new LabChipBase(1, <LabChipModel>{
            "name": new GameText("Grounded_Motherboard"),
            "bonus": new GameText("+{%_Move_Speed_if_total_is_less_than_170%"),
            "description": new GameText("Boosts_total_movement_speed"),
            "requirements": [
                {
                    "item": "OakTree",
                    "quantity": 30000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "0",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": false,
            "stat": new GameText("move"),
            "baseValue": 30
        }),
        new LabChipBase(2, <LabChipModel>{
            "name": new GameText("Grounded_Software"),
            "bonus": new GameText("+{%_Total_Accuracy"),
            "description": new GameText("Boosts_total_accuracy"),
            "requirements": [
                {
                    "item": "Fish1",
                    "quantity": 20000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "1",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": false,
            "stat": new GameText("acc"),
            "baseValue": 10
        }),
        new LabChipBase(3, <LabChipModel>{
            "name": new GameText("Grounded_Processor"),
            "bonus": new GameText("+{%_Drop_Rate_if_total_is_less_than_5.00x"),
            "description": new GameText("Boosts_total_drop_rate"),
            "requirements": [
                {
                    "item": "DesertA1",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "1",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": false,
            "stat": new GameText("dr"),
            "baseValue": 60
        }),
        new LabChipBase(4, <LabChipModel>{
            "name": new GameText("Potato_Chip"),
            "bonus": new GameText("+{%_Basic_Attack_spd._*Can_Only_Equip_1_per_player*"),
            "description": new GameText("Boosts_attack_speed"),
            "requirements": [
                {
                    "item": "Bug1",
                    "quantity": 20000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "6",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "2",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": true,
            "stat": new GameText("atkspd"),
            "baseValue": 20
        }),
        new LabChipBase(5, <LabChipModel>{
            "name": new GameText("Conductive_Nanochip"),
            "bonus": new GameText("+{%_Lab_EXP_Gain"),
            "description": new GameText("Boosts_lab_exp_gain"),
            "requirements": [
                {
                    "item": "StumpTree",
                    "quantity": 100000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "9",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "3",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": false,
            "stat": new GameText("labexp"),
            "baseValue": 30
        }),
        new LabChipBase(6, <LabChipModel>{
            "name": new GameText("Conductive_Motherboard"),
            "bonus": new GameText("+{%_Line_Width_within_Mainframe"),
            "description": new GameText("Boosts_mainframe_line_width"),
            "requirements": [
                {
                    "item": "Gold",
                    "quantity": 100000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "12",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "4",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": false,
            "stat": new GameText("linewidth"),
            "baseValue": 12
        }),
        new LabChipBase(7, <LabChipModel>{
            "name": new GameText("Conductive_Software"),
            "bonus": new GameText("+{%_Fighting_AFK_Gain_Rate_*Can_Only_Equip_1_per_player*"),
            "description": new GameText("Boosts_Fighting_AFK_gain_rate"),
            "requirements": [
                {
                    "item": "Critter2",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "15",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "4",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": true,
            "stat": new GameText("fafk"),
            "baseValue": 15
        }),
        new LabChipBase(8, <LabChipModel>{
            "name": new GameText("Conductive_Processor"),
            "bonus": new GameText("+{%_Skilling_AFK_Gain_Rate_*Can_Only_Equip_1_per_player*"),
            "description": new GameText("Boosts_Skilling_AFK_gain_Rate"),
            "requirements": [
                {
                    "item": "Bug5",
                    "quantity": 100000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "18",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "5",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": true,
            "stat": new GameText("safk"),
            "baseValue": 15
        }),
        new LabChipBase(9, <LabChipModel>{
            "name": new GameText("Chocolatey_Chip"),
            "bonus": new GameText("{%_chance_to_spawn_a_crystal_mob_when_one_dies._*Can_Only_Equip_1_per_player*"),
            "description": new GameText("Chance_for_Crystal_Mob_revival"),
            "requirements": [
                {
                    "item": "CraftMat8",
                    "quantity": 200000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "21",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "6",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": true,
            "stat": new GameText("crys"),
            "baseValue": 75
        }),
        new LabChipBase(10, <LabChipModel>{
            "name": new GameText("Galvanic_Nanochip"),
            "bonus": new GameText("+{%_Monster_Respawn_Rate"),
            "description": new GameText("Boosts_Mob_respawn_rate"),
            "requirements": [
                {
                    "item": "SnowC1",
                    "quantity": 100000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "24",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "7",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": false,
            "stat": new GameText("resp"),
            "baseValue": 10
        }),
        new LabChipBase(11, <LabChipModel>{
            "name": new GameText("Galvanic_Motherboard"),
            "bonus": new GameText("+{%_Total_Skilling_Efficiency_for_all_skills"),
            "description": new GameText("Boosts_skilling_efficiency"),
            "requirements": [
                {
                    "item": "Fish5",
                    "quantity": 250000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "27",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "8",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": false,
            "stat": new GameText("toteff"),
            "baseValue": 20
        }),
        new LabChipBase(12, <LabChipModel>{
            "name": new GameText("Galvanic_Software"),
            "bonus": new GameText("+{%_Total_Damage"),
            "description": new GameText("Boosts_total_damage"),
            "requirements": [
                {
                    "item": "Dementia",
                    "quantity": 300000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "29",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "9",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": false,
            "stat": new GameText("dmg"),
            "baseValue": 10
        }),
        new LabChipBase(13, <LabChipModel>{
            "name": new GameText("Galvanic_Processor"),
            "bonus": new GameText("+{_Base_Efficiency_for_all_skills"),
            "description": new GameText("Boosts_base_skilling_efficiency"),
            "requirements": [
                {
                    "item": "GalaxyB2",
                    "quantity": 100000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "31",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "10",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": false,
            "stat": new GameText("eff"),
            "baseValue": 250
        }),
        new LabChipBase(14, <LabChipModel>{
            "name": new GameText("Wood_Chip"),
            "bonus": new GameText("+{%_Multikill_per_Damage_Tier_for_all_worlds"),
            "description": new GameText("Boosts_multikill"),
            "requirements": [
                {
                    "item": "Tree8",
                    "quantity": 250000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "33",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "11",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": false,
            "stat": new GameText("mkill"),
            "baseValue": 15
        }),
        new LabChipBase(15, <LabChipModel>{
            "name": new GameText("Silkrode_Nanochip"),
            "bonus": new GameText("Doubles_the_bonuses_of_all_active_Star_Signs._*Can_Only_Equip_1_per_player*"),
            "description": new GameText("Bolsters_active_star_signs"),
            "requirements": [
                {
                    "item": "CraftMat10",
                    "quantity": 2000000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "35",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "12",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": true,
            "stat": new GameText("star"),
            "baseValue": 1
        }),
        new LabChipBase(16, <LabChipModel>{
            "name": new GameText("Silkrode_Motherboard"),
            "bonus": new GameText("Doubles_MISC_bonuses_of_currently_equipped_Trophy._*Can_Only_Equip_1_per_player*"),
            "description": new GameText("Bolsters_equipped_trophy"),
            "requirements": [
                {
                    "item": "Soul5",
                    "quantity": 2000000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "37",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "13",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": true,
            "stat": new GameText("troph"),
            "baseValue": 1
        }),
        new LabChipBase(17, <LabChipModel>{
            "name": new GameText("Silkrode_Software"),
            "bonus": new GameText("Doubles_MISC_bonuses_of_keychain_equipped_in_the_upper_keychain_slot._*Can_Only_Equip_1_per_player*"),
            "description": new GameText("Bolsters_equipped_keychain"),
            "requirements": [
                {
                    "item": "Bug8",
                    "quantity": 2000000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "39",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "13",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": true,
            "stat": new GameText("key1"),
            "baseValue": 1
        }),
        new LabChipBase(18, <LabChipModel>{
            "name": new GameText("Silkrode_Processor"),
            "bonus": new GameText("Doubles_MISC_bonuses_of_currently_equipped_Pendant._*Can_Only_Equip_1_per_player*"),
            "description": new GameText("Bolsters_equipped_pendant"),
            "requirements": [
                {
                    "item": "Critter10",
                    "quantity": 2000000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "41",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "14",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": true,
            "stat": new GameText("pend"),
            "baseValue": 1
        }),
        new LabChipBase(19, <LabChipModel>{
            "name": new GameText("Poker_Chip"),
            "bonus": new GameText("Your_weapon_gives_1.{x_more_Weapon_Power._*Can_Only_Equip_1_per_player*"),
            "description": new GameText("Bolsters_equipped_Weapon"),
            "requirements": [
                {
                    "item": "CraftMat14",
                    "quantity": 2000000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "43",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "14",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": true,
            "stat": new GameText("weppow"),
            "baseValue": 25
        }),
        new LabChipBase(20, <LabChipModel>{
            "name": new GameText("Omega_Nanochip"),
            "bonus": new GameText("Doubles_bonus_of_card_equipped_in_top_left_slot._*Can_Only_Equip_1_per_player*"),
            "description": new GameText("Bolsters_an_equipped_card"),
            "requirements": [
                {
                    "item": "Bug8",
                    "quantity": 10000000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "45",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "15",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": true,
            "stat": new GameText("card1"),
            "baseValue": 1
        }),
        new LabChipBase(21, <LabChipModel>{
            "name": new GameText("Omega_Motherboard"),
            "bonus": new GameText("Doubles_bonus_of_card_equipped_in_bottom_right_slot._*Can_Only_Equip_1_per_player*"),
            "description": new GameText("Bolsters_an_equipped_card"),
            "requirements": [
                {
                    "item": "Fish8",
                    "quantity": 10000000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "47",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "16",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                }
            ],
            "bool1": true,
            "stat": new GameText("card2"),
            "baseValue": 1
        })    
]
}
