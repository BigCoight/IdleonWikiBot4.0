import { ButtonTaskModel } from '../model/buttonTaskModel';
import { GameText } from '../model/gameText';
import { ScalingModel } from '../model/scalingModel';

export class ButtonTaskBase { constructor(public index: number, public data: ButtonTaskModel) { } }



export const initButtonTaskRepo = () => {
    return [    
        new ButtonTaskBase(0, <ButtonTaskModel>{
            "index": 0,
            "description": new GameText("Have_a_total_of_{_STR_or_more"),
            "scaling": {
                "func": "exponent",
                "x1": 1000,
                "x2": 1.045
            },
            "filler": 0,
            "cycles": [
                34,
                56
            ]
        }),
        new ButtonTaskBase(1, <ButtonTaskModel>{
            "index": 1,
            "description": new GameText("Have_a_total_of_{_AGI_or_more"),
            "scaling": {
                "func": "exponent",
                "x1": 1000,
                "x2": 1.045
            },
            "filler": 0,
            "cycles": [
                15,
                73
            ]
        }),
        new ButtonTaskBase(2, <ButtonTaskModel>{
            "index": 2,
            "description": new GameText("Have_a_total_of_{_WIS_or_more"),
            "scaling": {
                "func": "exponent",
                "x1": 1000,
                "x2": 1.045
            },
            "filler": 0,
            "cycles": [
                16,
                48
            ]
        }),
        new ButtonTaskBase(3, <ButtonTaskModel>{
            "index": 3,
            "description": new GameText("Have_a_total_of_{_LUK_or_more"),
            "scaling": {
                "func": "exponent",
                "x1": 400,
                "x2": 1.04
            },
            "filler": 0,
            "cycles": [
                6,
                86
            ]
        }),
        new ButtonTaskBase(4, <ButtonTaskModel>{
            "index": 4,
            "description": new GameText("Have_{_of_the_1st_type_of_Deathbringer_Bones_in_your_Grimoire"),
            "scaling": {
                "func": "exponent",
                "x1": 5000,
                "x2": 1.18
            },
            "filler": 0,
            "cycles": [
                29,
                61
            ]
        }),
        new ButtonTaskBase(5, <ButtonTaskModel>{
            "index": 5,
            "description": new GameText("Have_{_of_the_2nd_type_of_Windwalker_Dust_in_your_Compass"),
            "scaling": {
                "func": "exponent",
                "x1": 3000,
                "x2": 1.16
            },
            "filler": 0,
            "cycles": [
                26,
                69
            ]
        }),
        new ButtonTaskBase(6, <ButtonTaskModel>{
            "index": 6,
            "description": new GameText("Have_{_of_the_3rd_type_of_Arcane_Cultist_Tachyon_in_your_Tesseract"),
            "scaling": {
                "func": "exponent",
                "x1": 1500,
                "x2": 1.14
            },
            "filler": 0,
            "cycles": [
                3,
                55
            ]
        }),
        new ButtonTaskBase(7, <ButtonTaskModel>{
            "index": 7,
            "description": new GameText("Have_{_of_the_4rd_type_of_Arcane_Cultist_Tachyon_in_your_Tesseract"),
            "scaling": {
                "func": "exponent",
                "x1": 1000,
                "x2": 1.12
            },
            "filler": 0,
            "cycles": [
                41,
                81
            ]
        }),
        new ButtonTaskBase(8, <ButtonTaskModel>{
            "index": 8,
            "description": new GameText("Level_up_your_DRAGON_Statue_to_at_least_LV_{"),
            "scaling": {
                "func": "linear",
                "x1": 100,
                "x2": 1.5
            },
            "filler": 1,
            "cycles": [
                42,
                77
            ]
        }),
        new ButtonTaskBase(9, <ButtonTaskModel>{
            "index": 9,
            "description": new GameText("Level_up_your_MINING_Statue_to_at_least_LV_{"),
            "scaling": {
                "func": "linear",
                "x1": 100,
                "x2": 1.5
            },
            "filler": 1,
            "cycles": [
                20,
                21
            ]
        }),
        new ButtonTaskBase(10, <ButtonTaskModel>{
            "index": 10,
            "description": new GameText("Level_up_your_LUMBERBOB_Statue_to_at_least_LV_{"),
            "scaling": {
                "func": "linear",
                "x1": 100,
                "x2": 1.5
            },
            "filler": 1,
            "cycles": [
                60,
                68
            ]
        }),
        new ButtonTaskBase(11, <ButtonTaskModel>{
            "index": 11,
            "description": new GameText("Level_up_your_OCEANMAN_Statue_to_at_least_LV_{"),
            "scaling": {
                "func": "linear",
                "x1": 100,
                "x2": 1.5
            },
            "filler": 1,
            "cycles": [
                9,
                10
            ]
        }),
        new ButtonTaskBase(12, <ButtonTaskModel>{
            "index": 12,
            "description": new GameText("Level_up_your_OL_RELIABLE_Statue_to_at_least_LV_{"),
            "scaling": {
                "func": "linear",
                "x1": 100,
                "x2": 1.5
            },
            "filler": 1,
            "cycles": [
                47,
                51
            ]
        }),
        new ButtonTaskBase(13, <ButtonTaskModel>{
            "index": 13,
            "description": new GameText("Level_up_your_BOX_Statue_to_at_least_LV_{"),
            "scaling": {
                "func": "linear",
                "x1": 100,
                "x2": 1.5
            },
            "filler": 1,
            "cycles": [
                25,
                36
            ]
        }),
        new ButtonTaskBase(14, <ButtonTaskModel>{
            "index": 14,
            "description": new GameText("Level_up_your_TWOSOUL_Statue_to_at_least_LV_{"),
            "scaling": {
                "func": "linear",
                "x1": 100,
                "x2": 1.5
            },
            "filler": 1,
            "cycles": [
                19,
                82
            ]
        }),
        new ButtonTaskBase(15, <ButtonTaskModel>{
            "index": 15,
            "description": new GameText("Have_a_{x_Class_EXP_multi_or_higher"),
            "scaling": {
                "func": "exponent",
                "x1": 100,
                "x2": 1.15
            },
            "filler": 0,
            "cycles": [
                2,
                33
            ]
        }),
        new ButtonTaskBase(16, <ButtonTaskModel>{
            "index": 16,
            "description": new GameText("Have_a_{x_Drop_Rate_multi_or_higher"),
            "scaling": {
                "func": "exponent",
                "x1": 25,
                "x2": 1.031
            },
            "filler": 0,
            "cycles": [
                18,
                76
            ]
        }),
        new ButtonTaskBase(17, <ButtonTaskModel>{
            "index": 17,
            "description": new GameText("Level_up_your_Crystallin_Stamp_to_at_least_LV_{"),
            "scaling": {
                "func": "linear",
                "x1": 25,
                "x2": 1.6
            },
            "filler": 1,
            "cycles": [
                46,
                65
            ]
        }),
        new ButtonTaskBase(18, <ButtonTaskModel>{
            "index": 18,
            "description": new GameText("Level_up_your_Roid_Ragin_Bubble_to_at_least_LV_{"),
            "scaling": {
                "func": "exponent",
                "x1": 200,
                "x2": 1.035
            },
            "filler": 0,
            "cycles": [
                30,
                92
            ]
        }),
        new ButtonTaskBase(19, <ButtonTaskModel>{
            "index": 19,
            "description": new GameText("Level_up_your_Swift_Steppin_Bubble_to_at_least_LV_{"),
            "scaling": {
                "func": "exponent",
                "x1": 200,
                "x2": 1.035
            },
            "filler": 0,
            "cycles": [
                7,
                64
            ]
        }),
        new ButtonTaskBase(20, <ButtonTaskModel>{
            "index": 20,
            "description": new GameText("Level_up_your_Stable_Jenius_Bubble_to_at_least_LV_{"),
            "scaling": {
                "func": "exponent",
                "x1": 200,
                "x2": 1.035
            },
            "filler": 0,
            "cycles": [
                39,
                85
            ]
        }),
        new ButtonTaskBase(21, <ButtonTaskModel>{
            "index": 21,
            "description": new GameText("Have_a_Construction_Build_Rate_of_at_least_{/hr"),
            "scaling": {
                "func": "exponent",
                "x1": 50000000,
                "x2": 1.13
            },
            "filler": 0,
            "cycles": [
                40,
                75
            ]
        }),
        new ButtonTaskBase(22, <ButtonTaskModel>{
            "index": 22,
            "description": new GameText("Have_a_3d_Printer_sample_of_Copper_Ore_of_at_least_{/hr"),
            "scaling": {
                "func": "exponent",
                "x1": 100000,
                "x2": 1.15
            },
            "filler": 0,
            "cycles": [
                17,
                52
            ]
        }),
        new ButtonTaskBase(23, <ButtonTaskModel>{
            "index": 23,
            "description": new GameText("Save_up_{_Feathers_for_your_pal_Orion"),
            "scaling": {
                "func": "exponent",
                "x1": 1000000000,
                "x2": 1.5
            },
            "filler": 0,
            "cycles": [
                14,
                72
            ]
        }),
        new ButtonTaskBase(24, <ButtonTaskModel>{
            "index": 24,
            "description": new GameText("Have_a_total_of_{_Waves,_according_to_your_Miniature_Soul_Apparatus"),
            "scaling": {
                "func": "linear",
                "x1": 500,
                "x2": 3.5
            },
            "filler": 1,
            "cycles": [
                11,
                58
            ]
        }),
        new ButtonTaskBase(25, <ButtonTaskModel>{
            "index": 25,
            "description": new GameText("Have_a_Breeding_Mob_with_at_least_{_power_in_your_1st_storage_slot"),
            "scaling": {
                "func": "exponent",
                "x1": 25000,
                "x2": 1.023
            },
            "filler": 0,
            "cycles": [
                57,
                88
            ]
        }),
        new ButtonTaskBase(26, <ButtonTaskModel>{
            "index": 26,
            "description": new GameText("Have_a_Foraging_Speed_of_at_least_{_in_the_Desert_Oasis_Breeding_grounds"),
            "scaling": {
                "func": "exponent",
                "x1": 100000,
                "x2": 1.047
            },
            "filler": 0,
            "cycles": [
                22,
                28
            ]
        }),
        new ButtonTaskBase(27, <ButtonTaskModel>{
            "index": 27,
            "description": new GameText("Put_a_Tier_{_or_better_Ribbon_on_Yumi_Peachring_in_Cooking"),
            "scaling": {
                "func": "step",
                "x1": 5,
                "x2": 20
            },
            "filler": 1,
            "cycles": [
                79,
                80
            ]
        }),
        new ButtonTaskBase(28, <ButtonTaskModel>{
            "index": 28,
            "description": new GameText("Level_up_your_Sausy_Sausage_meal_to_at_least_LV_{"),
            "scaling": {
                "func": "step",
                "x1": 25,
                "x2": 2.5
            },
            "filler": 1,
            "cycles": [
                4,
                31
            ]
        }),
        new ButtonTaskBase(29, <ButtonTaskModel>{
            "index": 29,
            "description": new GameText("Have_a_Tome_Score_of_at_least_{_PTS"),
            "scaling": {
                "func": "exponent",
                "x1": 5000,
                "x2": 1.011
            },
            "filler": 0,
            "cycles": [
                66,
                94
            ]
        }),
        new ButtonTaskBase(30, <ButtonTaskModel>{
            "index": 30,
            "description": new GameText("Reach_Laboratory_LV_{_or_higher"),
            "scaling": {
                "func": "linear",
                "x1": 100,
                "x2": 3
            },
            "filler": 1,
            "cycles": [
                44,
                67
            ]
        }),
        new ButtonTaskBase(31, <ButtonTaskModel>{
            "index": 31,
            "description": new GameText("Reach_Sneaking_LV_{_or_higher"),
            "scaling": {
                "func": "linear",
                "x1": 200,
                "x2": 4.3
            },
            "filler": 1,
            "cycles": [
                23,
                49
            ]
        }),
        new ButtonTaskBase(32, <ButtonTaskModel>{
            "index": 32,
            "description": new GameText("Reach_Spelunking_LV_{_or_higher"),
            "scaling": {
                "func": "linear",
                "x1": 25,
                "x2": 1.3
            },
            "filler": 1,
            "cycles": [
                1,
                78
            ]
        }),
        new ButtonTaskBase(33, <ButtonTaskModel>{
            "index": 33,
            "description": new GameText("Reach_Mining_LV_{_or_higher"),
            "scaling": {
                "func": "step",
                "x1": 75,
                "x2": 2
            },
            "filler": 1,
            "cycles": [
                53,
                62
            ]
        }),
        new ButtonTaskBase(34, <ButtonTaskModel>{
            "index": 34,
            "description": new GameText("Reach_Choppin_LV_{_or_higher"),
            "scaling": {
                "func": "step",
                "x1": 75,
                "x2": 2
            },
            "filler": 1,
            "cycles": [
                5,
                32
            ]
        }),
        new ButtonTaskBase(35, <ButtonTaskModel>{
            "index": 35,
            "description": new GameText("Reach_Divinity_LV_{_or_higher"),
            "scaling": {
                "func": "linear",
                "x1": 100,
                "x2": 2.5
            },
            "filler": 1,
            "cycles": [
                37,
                87
            ]
        }),
        new ButtonTaskBase(36, <ButtonTaskModel>{
            "index": 36,
            "description": new GameText("Save_up_{_Divinity_PTS"),
            "scaling": {
                "func": "exponent",
                "x1": 1000000,
                "x2": 1.1
            },
            "filler": 0,
            "cycles": [
                70,
                84
            ]
        }),
        new ButtonTaskBase(37, <ButtonTaskModel>{
            "index": 37,
            "description": new GameText("Save_up_{_bars_of_gold_in_Sailing"),
            "scaling": {
                "func": "exponent",
                "x1": 1000000,
                "x2": 1.13
            },
            "filler": 0,
            "cycles": [
                13,
                54
            ]
        }),
        new ButtonTaskBase(38, <ButtonTaskModel>{
            "index": 38,
            "description": new GameText("Have_a_total_Artifact_Find_Chance_multi_of_{x_or_higher_in_Sailing"),
            "scaling": {
                "func": "exponent",
                "x1": 1000,
                "x2": 1.037
            },
            "filler": 0,
            "cycles": [
                12,
                91
            ]
        }),
        new ButtonTaskBase(39, <ButtonTaskModel>{
            "index": 39,
            "description": new GameText("Save_up_{_Gaming_Bits"),
            "scaling": {
                "func": "exponent",
                "x1": 1000000000,
                "x2": 3
            },
            "filler": 0,
            "cycles": [
                59,
                71
            ]
        }),
        new ButtonTaskBase(40, <ButtonTaskModel>{
            "index": 40,
            "description": new GameText("Evolve_a_total_of_{_Plants_in_Gaming,_as_shown_by_your_Elegant_Seashell"),
            "scaling": {
                "func": "exponent",
                "x1": 1000,
                "x2": 1.042
            },
            "filler": 0,
            "cycles": [
                38,
                90
            ]
        }),
        new ButtonTaskBase(41, <ButtonTaskModel>{
            "index": 41,
            "description": new GameText("Have_a_total_Palette_Multi_of_{x_or_higher_in_Gaming"),
            "scaling": {
                "func": "exponent",
                "x1": 10,
                "x2": 1.021
            },
            "filler": 0,
            "cycles": [
                27,
                74
            ]
        }),
        new ButtonTaskBase(42, <ButtonTaskModel>{
            "index": 42,
            "description": new GameText("Find_at_least_{_items,_as_shown_by_the_Slab"),
            "scaling": {
                "func": "linear",
                "x1": 500,
                "x2": 6
            },
            "filler": 1,
            "cycles": [
                0,
                43
            ]
        }),
        new ButtonTaskBase(43, <ButtonTaskModel>{
            "index": 43,
            "description": new GameText("Save_up_{_White_Essence_in_Summoning"),
            "scaling": {
                "func": "exponent",
                "x1": 1000000000,
                "x2": 1.3
            },
            "filler": 0,
            "cycles": [
                95
            ]
        }),
        new ButtonTaskBase(44, <ButtonTaskModel>{
            "index": 44,
            "description": new GameText("Reach_a_total_of_{_Total_Career_Wins_in_Summoning"),
            "scaling": {
                "func": "linear",
                "x1": 50,
                "x2": 2
            },
            "filler": 1,
            "cycles": [
                83
            ]
        }),
        new ButtonTaskBase(45, <ButtonTaskModel>{
            "index": 45,
            "description": new GameText("Check_a_Crop_Transfer_Ticket_worth_at_least_{_Magic_Beans"),
            "scaling": {
                "func": "exponent",
                "x1": 10000,
                "x2": 1.06
            },
            "filler": 0,
            "cycles": [
                50
            ]
        }),
        new ButtonTaskBase(46, <ButtonTaskModel>{
            "index": 46,
            "description": new GameText("Save_up_{_Jade_from_the_Ninja_Castle"),
            "scaling": {
                "func": "exponent",
                "x1": 1000000,
                "x2": 2.5
            },
            "filler": 0,
            "cycles": [
                98
            ]
        }),
        new ButtonTaskBase(47, <ButtonTaskModel>{
            "index": 47,
            "description": new GameText("Have_a_total_of_{%_Golden_Food_Bonus,_as_shown_by_The_Beanstalk"),
            "scaling": {
                "func": "linear",
                "x1": 500,
                "x2": 100
            },
            "filler": 1,
            "cycles": [
                24
            ]
        }),
        new ButtonTaskBase(48, <ButtonTaskModel>{
            "index": 48,
            "description": new GameText("Find_a_total_of_{_Crops,_as_shown_by_your_Crop_Scientist"),
            "scaling": {
                "func": "linear",
                "x1": 70,
                "x2": 1
            },
            "filler": 1,
            "cycles": [
                89
            ]
        }),
        new ButtonTaskBase(49, <ButtonTaskModel>{
            "index": 49,
            "description": new GameText("Have_a_max_damage_range_of_{_crystal_damage,_as_shown_in_Player_Info"),
            "scaling": {
                "func": "exponent",
                "x1": 100,
                "x2": 1.09
            },
            "filler": 0,
            "cycles": [
                97
            ]
        }),
        new ButtonTaskBase(50, <ButtonTaskModel>{
            "index": 50,
            "description": new GameText("Have_a_total_Spelunking_POW_of_{_or_more"),
            "scaling": {
                "func": "exponent",
                "x1": 1000000000,
                "x2": 1.22
            },
            "filler": 0,
            "cycles": [
                93
            ]
        }),
        new ButtonTaskBase(51, <ButtonTaskModel>{
            "index": 51,
            "description": new GameText("Have_a_Best_Depth_of_at_least_{_in_Chucklemire"),
            "scaling": {
                "func": "step",
                "x1": 40,
                "x2": 2
            },
            "filler": 1,
            "cycles": [
                99
            ]
        }),
        new ButtonTaskBase(52, <ButtonTaskModel>{
            "index": 52,
            "description": new GameText("Save_up_{_Coins_in_your_inventory..._like,_money,_those_coins"),
            "scaling": {
                "func": "exponent",
                "x1": 1000000000,
                "x2": 1.55
            },
            "filler": 0,
            "cycles": [
                45
            ]
        }),
        new ButtonTaskBase(53, <ButtonTaskModel>{
            "index": 53,
            "description": new GameText("Reach_Showdown_{_or_higher_at_the_Emperor's_Castle_in_World_6"),
            "scaling": {
                "func": "step",
                "x1": 25,
                "x2": 2
            },
            "filler": 0,
            "cycles": [
                63
            ]
        }),
        new ButtonTaskBase(54, <ButtonTaskModel>{
            "index": 54,
            "description": new GameText("Save_up_{_Bucks_at_your_Sushi_Station"),
            "scaling": {
                "func": "exponent",
                "x1": 1000000,
                "x2": 1.34
            },
            "filler": 0,
            "cycles": [
                8
            ]
        }),
        new ButtonTaskBase(55, <ButtonTaskModel>{
            "index": 55,
            "description": new GameText("Save_up_{_Fish_for_your_pal_Poppy"),
            "scaling": {
                "func": "exponent",
                "x1": 1000000000,
                "x2": 1.28
            },
            "filler": 0,
            "cycles": [
                96
            ]
        }),
        new ButtonTaskBase(56, <ButtonTaskModel>{
            "index": 56,
            "description": new GameText("Save_up_{_Meat_Slices_for_best_friend_Bubba"),
            "scaling": {
                "func": "exponent",
                "x1": 1000000,
                "x2": 1.15
            },
            "filler": 0,
            "cycles": [
                35
            ]
        })    
]
}
