import { GambitRowModel } from '../model/gambitRowModel';
import { GameText } from '../model/gameText';
import { RulePriceModel } from '../model/rulePriceModel';

export class GambitRowBase { constructor(public index: number, public data: GambitRowModel) { } }



export const initGambit = () => {
    return [    
        new GambitRowBase(0, <GambitRowModel>{
            "index": 0,
            "value": 1,
            "growsWithPoints": true,
            "note": new GameText("Press_the_star_button_in_a_summoning_upgrade_to_DOUBLE_it!_Get_more_Gambit_Points_to_get_more_doublers!_You_have_$_left,_and_can_reset_them_at_The_Lamp"),
            "description": new GameText("{ Summoning Doublers (TAP ME)"),
            "choosable": true,
            "points": 3000,
            "atPoints": {
                "fact": "gambit_rules",
                "rule": "GambitBonuses",
                "arguments": [
                    0
                ],
                "input": "gambitPoints",
                "named": undefined,
                "page": {}
            }
        }),
        new GambitRowBase(1, <GambitRowModel>{
            "index": 1,
            "value": 1,
            "growsWithPoints": true,
            "note": new GameText("You_know_how_POW_10_works!_You'll_get_an_opal_at_10_total_score,_then_100,_then_1000,_then_10000,_etc..."),
            "description": new GameText("1 Opal per POW 10 Points"),
            "choosable": true,
            "points": 5024,
            "atPoints": {
                "fact": "gambit_rules",
                "rule": "GambitBonuses",
                "arguments": [
                    1
                ],
                "input": "gambitPoints",
                "named": undefined,
                "page": {}
            }
        }),
        new GambitRowBase(2, <GambitRowModel>{
            "index": 2,
            "value": 20,
            "growsWithPoints": false,
            "note": new GameText("For_example,_having_a_party_of_4_people_would_give_1.80x_Flurbo_Gain_bonus"),
            "description": new GameText("+{% Flurbos per party member"),
            "choosable": true,
            "points": 8668,
            "atPoints": {
                "fact": "gambit_rules",
                "rule": "GambitBonuses",
                "arguments": [
                    2
                ],
                "input": "gambitPoints",
                "named": undefined,
                "page": {}
            }
        }),
        new GambitRowBase(3, <GambitRowModel>{
            "index": 3,
            "value": 25,
            "growsWithPoints": true,
            "note": new GameText("This_bonus_INCREASES_the_more_Gambit_Points_you_have!"),
            "description": new GameText("+{% Resources from Caverns"),
            "choosable": true,
            "points": 14803,
            "atPoints": {
                "fact": "gambit_rules",
                "rule": "GambitBonuses",
                "arguments": [
                    3
                ],
                "input": "gambitPoints",
                "named": undefined,
                "page": {}
            }
        }),
        new GambitRowBase(4, <GambitRowModel>{
            "index": 4,
            "value": 20,
            "growsWithPoints": false,
            "note": undefined,
            "description": new GameText("+{% Upgrade Stone Success"),
            "choosable": false,
            "points": 24685,
            "atPoints": {
                "fact": "gambit_rules",
                "rule": "GambitBonuses",
                "arguments": [
                    4
                ],
                "input": "gambitPoints",
                "named": undefined,
                "page": {}
            }
        }),
        new GambitRowBase(5, <GambitRowModel>{
            "index": 5,
            "value": 25,
            "growsWithPoints": true,
            "note": new GameText("This_bonus_INCREASES_the_more_Gambit_Points_you_have!"),
            "description": new GameText("} Essence Gain"),
            "choosable": true,
            "points": 40110,
            "atPoints": {
                "fact": "gambit_rules",
                "rule": "GambitBonuses",
                "arguments": [
                    5
                ],
                "input": "gambitPoints",
                "named": undefined,
                "page": {}
            }
        }),
        new GambitRowBase(6, <GambitRowModel>{
            "index": 6,
            "value": 35,
            "growsWithPoints": false,
            "note": new GameText("For_example,_if_you_combined_two_T8_ribbons,_theres_a_35%_chance_for_a_T10_instead_of_T9."),
            "description": new GameText("{% chance for 2而 ribbon combine"),
            "choosable": true,
            "points": 63624,
            "atPoints": {
                "fact": "gambit_rules",
                "rule": "GambitBonuses",
                "arguments": [
                    6
                ],
                "input": "gambitPoints",
                "named": undefined,
                "page": {}
            }
        }),
        new GambitRowBase(7, <GambitRowModel>{
            "index": 7,
            "value": 10,
            "growsWithPoints": true,
            "note": new GameText("This_bonus_INCREASES_the_more_Gambit_Points_you_have!"),
            "description": new GameText("} Coins from monsters"),
            "choosable": true,
            "points": 98805,
            "atPoints": {
                "fact": "gambit_rules",
                "rule": "GambitBonuses",
                "arguments": [
                    7
                ],
                "input": "gambitPoints",
                "named": undefined,
                "page": {}
            }
        }),
        new GambitRowBase(8, <GambitRowModel>{
            "index": 8,
            "value": 100,
            "growsWithPoints": true,
            "note": new GameText("This_includes_Owl_Feathers_and_Roo_Fish._Also,_this_bonus_INCREASES_the_more_Gambit_Points_you_have!"),
            "description": new GameText("} gains from clickers"),
            "choosable": true,
            "points": 150656,
            "atPoints": {
                "fact": "gambit_rules",
                "rule": "GambitBonuses",
                "arguments": [
                    8
                ],
                "input": "gambitPoints",
                "named": undefined,
                "page": {}
            }
        }),
        new GambitRowBase(9, <GambitRowModel>{
            "index": 9,
            "value": 1,
            "growsWithPoints": false,
            "note": new GameText("Trim_Slot_means_the_gold_Trimmed_Construction_slot,_and_Wiz_means_Wizard_Towers_in_Construction."),
            "description": new GameText("+1 Trim Slot and +100 Wiz Max LV"),
            "choosable": true,
            "points": 226127,
            "atPoints": {
                "fact": "gambit_rules",
                "rule": "GambitBonuses",
                "arguments": [
                    9
                ],
                "input": "gambitPoints",
                "named": undefined,
                "page": {}
            }
        }),
        new GambitRowBase(10, <GambitRowModel>{
            "index": 10,
            "value": 1,
            "growsWithPoints": false,
            "note": undefined,
            "description": new GameText("2而 extra Snail Mail every day"),
            "choosable": false,
            "points": 334828,
            "atPoints": {
                "fact": "gambit_rules",
                "rule": "GambitBonuses",
                "arguments": [
                    10
                ],
                "input": "gambitPoints",
                "named": undefined,
                "page": {}
            }
        }),
        new GambitRowBase(11, <GambitRowModel>{
            "index": 11,
            "value": 25,
            "growsWithPoints": true,
            "note": new GameText("This_bonus_INCREASES_the_more_Gambit_Points_you_have!"),
            "description": new GameText("} Ninja Stealth"),
            "choosable": true,
            "points": 489986,
            "atPoints": {
                "fact": "gambit_rules",
                "rule": "GambitBonuses",
                "arguments": [
                    11
                ],
                "input": "gambitPoints",
                "named": undefined,
                "page": {}
            }
        }),
        new GambitRowBase(12, <GambitRowModel>{
            "index": 12,
            "value": 1,
            "growsWithPoints": false,
            "note": undefined,
            "description": new GameText("2而 Extra Bones on Deathbringer"),
            "choosable": false,
            "points": 709732,
            "atPoints": {
                "fact": "gambit_rules",
                "rule": "GambitBonuses",
                "arguments": [
                    12
                ],
                "input": "gambitPoints",
                "named": undefined,
                "page": {}
            }
        }),
        new GambitRowBase(13, <GambitRowModel>{
            "index": 13,
            "value": 1,
            "growsWithPoints": false,
            "note": undefined,
            "description": new GameText("2而 daily particle bubble upg"),
            "choosable": false,
            "points": 1018829,
            "atPoints": {
                "fact": "gambit_rules",
                "rule": "GambitBonuses",
                "arguments": [
                    13
                ],
                "input": "gambitPoints",
                "named": undefined,
                "page": {}
            }
        }),
        new GambitRowBase(14, <GambitRowModel>{
            "index": 14,
            "value": 250,
            "growsWithPoints": false,
            "note": new GameText("Spelunking_is_a_World_7_skill"),
            "description": new GameText("+{% Spelunking EXP Gain"),
            "choosable": false,
            "points": 1450981,
            "atPoints": {
                "fact": "gambit_rules",
                "rule": "GambitBonuses",
                "arguments": [
                    14
                ],
                "input": "gambitPoints",
                "named": undefined,
                "page": {}
            }
        }),
        new GambitRowBase(15, <GambitRowModel>{
            "index": 15,
            "value": 3,
            "growsWithPoints": false,
            "note": new GameText("Research_is_a_World_7_skill"),
            "description": new GameText("+{% Research AFK Gains rate"),
            "choosable": false,
            "points": 2051926,
            "atPoints": {
                "fact": "gambit_rules",
                "rule": "GambitBonuses",
                "arguments": [
                    15
                ],
                "input": "gambitPoints",
                "named": undefined,
                "page": {}
            }
        }),
        new GambitRowBase(16, <GambitRowModel>{
            "index": 16,
            "value": 1,
            "growsWithPoints": false,
            "note": undefined,
            "description": new GameText("World 7 bonus... what will it be...?"),
            "choosable": false,
            "points": 2883556,
            "atPoints": {
                "fact": "gambit_rules",
                "rule": "GambitBonuses",
                "arguments": [
                    16
                ],
                "input": "gambitPoints",
                "named": undefined,
                "page": {}
            }
        }),
        new GambitRowBase(17, <GambitRowModel>{
            "index": 17,
            "value": 1,
            "growsWithPoints": false,
            "note": undefined,
            "description": new GameText("World 8 bonus... what will it be...?"),
            "choosable": false,
            "points": 4029398,
            "atPoints": {
                "fact": "gambit_rules",
                "rule": "GambitBonuses",
                "arguments": [
                    17
                ],
                "input": "gambitPoints",
                "named": undefined,
                "page": {}
            }
        }),
        new GambitRowBase(18, <GambitRowModel>{
            "index": 18,
            "value": 1,
            "growsWithPoints": false,
            "note": undefined,
            "description": new GameText("World 8 bonus... what will it be...?"),
            "choosable": false,
            "points": 5601913,
            "atPoints": {
                "fact": "gambit_rules",
                "rule": "GambitBonuses",
                "arguments": [
                    18
                ],
                "input": "gambitPoints",
                "named": undefined,
                "page": {}
            }
        })    
]
}
