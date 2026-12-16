import { GameText } from '../model/gameText';
import { RulePriceModel } from '../model/rulePriceModel';
import { StudyRowModel } from '../model/studyRowModel';

export class StudyRowBase { constructor(public index: number, public data: StudyRowModel) { } }



export const initStudy = () => {
    return [    
        new StudyRowBase(0, <StudyRowModel>{
            "index": 0,
            "cavern": new GameText("THE_WELL"),
            "description": new GameText("You_only_lose_25%_sediment_when_bar_expanding_instead_of_50%_Also,_+{%_Bucket_Fill_Rate_per_Bar_Expansion"),
            "bonusPerLevel": 10,
            "bonus": {
                "fact": "study_rules",
                "rule": "StudyBolaiaBonuses",
                "arguments": [
                    0,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new StudyRowBase(1, <StudyRowModel>{
            "index": 1,
            "cavern": new GameText("MOTHERLODE"),
            "description": new GameText("Every_layer_destroyed_lowers_the_resources_needed_to_destroy_other_skilling_caverns_by_{%"),
            "bonusPerLevel": 2,
            "bonus": {
                "fact": "study_rules",
                "rule": "StudyBolaiaBonuses",
                "arguments": [
                    1,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new StudyRowBase(2, <StudyRowModel>{
            "index": 2,
            "cavern": new GameText("THE_DEN"),
            "description": new GameText("Defeating_the_Golden_Hound_gives_a_}x_score_multi_and_spawns_another_Golden_Hound!"),
            "bonusPerLevel": 5,
            "bonus": {
                "fact": "study_rules",
                "rule": "StudyBolaiaBonuses",
                "arguments": [
                    2,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new StudyRowBase(3, <StudyRowModel>{
            "index": 3,
            "cavern": new GameText("BRAVERY"),
            "description": new GameText("Minimum_DMG_is_at_least_{%_of_Max,_and_you_now_skip_trivial_fights!"),
            "bonusPerLevel": 3,
            "bonus": {
                "fact": "study_rules",
                "rule": "StudyBolaiaBonuses",
                "arguments": [
                    3,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new StudyRowBase(4, <StudyRowModel>{
            "index": 4,
            "cavern": new GameText("THE_BELL"),
            "description": new GameText("Every_20th_Bell_Ring_gives_a_random_bonus_+{_LVs._Biiig_Ring_baby!"),
            "bonusPerLevel": 20,
            "bonus": {
                "fact": "study_rules",
                "rule": "StudyBolaiaBonuses",
                "arguments": [
                    4,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new StudyRowBase(5, <StudyRowModel>{
            "index": 5,
            "cavern": new GameText("THE_HARP"),
            "description": new GameText("All_strings_give_2x_EXP,_and_have_a_1%_chance_of_getting_a_massive_{x_EXP_multi"),
            "bonusPerLevel": 100,
            "bonus": {
                "fact": "study_rules",
                "rule": "StudyBolaiaBonuses",
                "arguments": [
                    5,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new StudyRowBase(6, <StudyRowModel>{
            "index": 6,
            "cavern": new GameText("THE_LAMP"),
            "description": new GameText("Get_{_more_lamp_wishes_every_day._No,_you_can't_wish_to_change_this!"),
            "bonusPerLevel": 1,
            "bonus": {
                "fact": "study_rules",
                "rule": "StudyBolaiaBonuses",
                "arguments": [
                    6,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new StudyRowBase(7, <StudyRowModel>{
            "index": 7,
            "cavern": new GameText("THE_HIVE"),
            "description": new GameText("Every_hive_harvested_lowers_the_resources_needed_to_destroy_other_skilling_caverns_by_{%"),
            "bonusPerLevel": 5,
            "bonus": {
                "fact": "study_rules",
                "rule": "StudyBolaiaBonuses",
                "arguments": [
                    7,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new StudyRowBase(8, <StudyRowModel>{
            "index": 8,
            "cavern": new GameText("GROTTO"),
            "description": new GameText("Each_Gloomie_kill_counts_for_}x_more_toward_challenging_the_Monarch"),
            "bonusPerLevel": 1,
            "bonus": {
                "fact": "study_rules",
                "rule": "StudyBolaiaBonuses",
                "arguments": [
                    8,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new StudyRowBase(9, <StudyRowModel>{
            "index": 9,
            "cavern": new GameText("JUSTICE"),
            "description": new GameText("Justice_Reward_Multi_goes_up_100%_every_day_for_+14_more_days!_Also,_}x_chance_for_opal_reward!"),
            "bonusPerLevel": 50,
            "bonus": {
                "fact": "study_rules",
                "rule": "StudyBolaiaBonuses",
                "arguments": [
                    9,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new StudyRowBase(10, <StudyRowModel>{
            "index": 10,
            "cavern": new GameText("THE_JARS"),
            "description": new GameText("Double_click_to_choose_a_collectible_to_be_most_likely_enchanted!_Also,_}x_Enchantment_Chance!"),
            "bonusPerLevel": 25,
            "bonus": {
                "fact": "study_rules",
                "rule": "StudyBolaiaBonuses",
                "arguments": [
                    10,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new StudyRowBase(11, <StudyRowModel>{
            "index": 11,
            "cavern": new GameText("EVERTREE"),
            "description": new GameText("Every_trunk_whittled_lowers_the_resources_needed_to_destroy_other_skilling_caverns_by_{%"),
            "bonusPerLevel": 5,
            "bonus": {
                "fact": "study_rules",
                "rule": "StudyBolaiaBonuses",
                "arguments": [
                    11,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new StudyRowBase(12, <StudyRowModel>{
            "index": 12,
            "cavern": new GameText("WISDOM"),
            "description": new GameText("If_you_end_a_round_with_no_instamatches,_you_get_one!_Also,_start_with_{_more_attempts!"),
            "bonusPerLevel": 1,
            "bonus": {
                "fact": "study_rules",
                "rule": "StudyBolaiaBonuses",
                "arguments": [
                    12,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new StudyRowBase(13, <StudyRowModel>{
            "index": 13,
            "cavern": new GameText("GAMBIT"),
            "description": new GameText("+{%_Total_Gambit_Points._Also,_50%_chance_to_not_use_up_your_daily_Gambit_attempt_when_starting_a_Gambit!"),
            "bonusPerLevel": 5,
            "bonus": {
                "fact": "study_rules",
                "rule": "StudyBolaiaBonuses",
                "arguments": [
                    13,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new StudyRowBase(14, <StudyRowModel>{
            "index": 14,
            "cavern": new GameText("TEMPLE"),
            "description": new GameText("There_is_an_extra_+{%_chance_to_get_double_torches_when_picking_them_up!"),
            "bonusPerLevel": 30,
            "bonus": {
                "fact": "study_rules",
                "rule": "StudyBolaiaBonuses",
                "arguments": [
                    14,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new StudyRowBase(15, <StudyRowModel>{
            "index": 15,
            "cavern": new GameText("FOUNTAIN"),
            "description": new GameText("You_can_Marbleize_upgrades_more_than_once!_Also,_}x_higher_Marble_production!"),
            "bonusPerLevel": 5,
            "bonus": {
                "fact": "study_rules",
                "rule": "StudyBolaiaBonuses",
                "arguments": [
                    15,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new StudyRowBase(16, <StudyRowModel>{
            "index": 16,
            "cavern": new GameText("TRENCH"),
            "description": new GameText("Every_depth_cast_lowers_the_resources_needed_to_destroy_other_skilling_caverns_by_{%"),
            "bonusPerLevel": 3,
            "bonus": {
                "fact": "study_rules",
                "rule": "StudyBolaiaBonuses",
                "arguments": [
                    16,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        }),
        new StudyRowBase(17, <StudyRowModel>{
            "index": 17,
            "cavern": new GameText("THE_COVE"),
            "description": new GameText("The_first_{_upgrades_each_day_in_The_Cove_are_15%_cheaper"),
            "bonusPerLevel": 1,
            "bonus": {
                "fact": "study_rules",
                "rule": "StudyBolaiaBonuses",
                "arguments": [
                    17,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            }
        })    
]
}
