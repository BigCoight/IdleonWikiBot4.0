import { GameText } from '../model/gameText';
import { RulePriceModel } from '../model/rulePriceModel';
import { TomeListingRepoRowModel } from '../model/tomeListingRepoRowModel';

export class TomeListingRepoRowBase { constructor(public index: number, public data: TomeListingRepoRowModel) { } }



export const initTomeListingRepo = () => {
    return [    
        new TomeListingRepoRowBase(0, <TomeListingRepoRowModel>{
            "name": new GameText("Stamp Total LV"),
            "index": 0,
            "keyQuantity": 10000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 1000,
            "decimalDisplay": undefined,
            "description": new GameText("Your_Tome_Score_of_#_PTS_is_in_the_Top_$_of_all_players_in_IdleOn!_@___@_If_you_can_reach_~_PTS,_you'll_be_in_the_Top_`_of_all_players!"),
            "explanation": new GameText(""),
            "uiPosition": 5,
            "unlockLevel": 550,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 550
                }
            }
        }),
        new TomeListingRepoRowBase(1, <TomeListingRepoRowModel>{
            "name": new GameText("Statue Total LV"),
            "index": 1,
            "keyQuantity": 2300,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 600,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 7,
            "unlockLevel": 630,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    1
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 630
                }
            }
        }),
        new TomeListingRepoRowBase(2, <TomeListingRepoRowModel>{
            "name": new GameText("Cards Total LV"),
            "index": 2,
            "keyQuantity": 1344,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 1000,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 6,
            "unlockLevel": 590,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    2
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 590
                }
            }
        }),
        new TomeListingRepoRowBase(3, <TomeListingRepoRowModel>{
            "name": new GameText("Total Talent Max LV (Tap for more info)"),
            "index": 3,
            "keyQuantity": 12000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 600,
            "decimalDisplay": undefined,
            "description": new GameText("For_each_talent,_the_tome_counts_the_highest_Max_LV_out_of_all_your_players."),
            "explanation": new GameText("For_each_talent,_the_tome_counts_the_highest_Max_LV_out_of_all_your_players."),
            "uiPosition": 2,
            "unlockLevel": 430,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    3
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 430
                }
            }
        }),
        new TomeListingRepoRowBase(4, <TomeListingRepoRowModel>{
            "name": new GameText("Unique Quests Completed"),
            "index": 4,
            "keyQuantity": 323,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 500,
            "decimalDisplay": undefined,
            "description": new GameText("Doing_the_same_quest_on_multiple_players_doesn't_count_for_this."),
            "explanation": new GameText("Doing_the_same_quest_on_multiple_players_doesn't_count_for_this."),
            "uiPosition": 9,
            "unlockLevel": 710,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    4
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 710
                }
            }
        }),
        new TomeListingRepoRowBase(5, <TomeListingRepoRowModel>{
            "name": new GameText("Account LV"),
            "index": 5,
            "keyQuantity": 7000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 1500,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 0,
            "unlockLevel": 350,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    5
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 350
                }
            }
        }),
        new TomeListingRepoRowBase(6, <TomeListingRepoRowModel>{
            "name": new GameText("Total Tasks Completed"),
            "index": 6,
            "keyQuantity": 470,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 470,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 10,
            "unlockLevel": 750,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    6
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 750
                }
            }
        }),
        new TomeListingRepoRowBase(7, <TomeListingRepoRowModel>{
            "name": new GameText("Total Achievements Completed"),
            "index": 7,
            "keyQuantity": 266,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 850,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 8,
            "unlockLevel": 670,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    7
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 670
                }
            }
        }),
        new TomeListingRepoRowBase(8, <TomeListingRepoRowModel>{
            "name": new GameText("Most Money held in Storage"),
            "index": 8,
            "keyQuantity": 25,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 500,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 12,
            "unlockLevel": 830,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    8
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 830
                }
            }
        }),
        new TomeListingRepoRowBase(9, <TomeListingRepoRowModel>{
            "name": new GameText("Most Spore Caps held in Inventory at once"),
            "index": 9,
            "keyQuantity": 9,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 13,
            "unlockLevel": 870,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    9
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 870
                }
            }
        }),
        new TomeListingRepoRowBase(10, <TomeListingRepoRowModel>{
            "name": new GameText("Trophies Found"),
            "index": 10,
            "keyQuantity": 22,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 700,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 15,
            "unlockLevel": 950,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    10
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 950
                }
            }
        }),
        new TomeListingRepoRowBase(11, <TomeListingRepoRowModel>{
            "name": new GameText("Account Skills LV"),
            "index": 11,
            "keyQuantity": 18000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 1200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 1,
            "unlockLevel": 390,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    11
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 390
                }
            }
        }),
        new TomeListingRepoRowBase(12, <TomeListingRepoRowModel>{
            "name": new GameText("Best Spiketrap Surprise round"),
            "index": 12,
            "keyQuantity": 13,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 100,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 18,
            "unlockLevel": 1070,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    12
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 1070
                }
            }
        }),
        new TomeListingRepoRowBase(13, <TomeListingRepoRowModel>{
            "name": new GameText("Total AFK Hours claimed"),
            "index": 13,
            "keyQuantity": 2000000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 350,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 22,
            "unlockLevel": 1230,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    13
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 1230
                }
            }
        }),
        new TomeListingRepoRowBase(14, <TomeListingRepoRowModel>{
            "name": new GameText("DPS Record on Shimmer Island"),
            "index": 14,
            "keyQuantity": 20,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 350,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 23,
            "unlockLevel": 1270,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    14
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 1270
                }
            }
        }),
        new TomeListingRepoRowBase(15, <TomeListingRepoRowModel>{
            "name": new GameText("Star Talent Points Owned"),
            "index": 15,
            "keyQuantity": 2500,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 27,
            "unlockLevel": 1430,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    15
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 1430
                }
            }
        }),
        new TomeListingRepoRowBase(16, <TomeListingRepoRowModel>{
            "name": new GameText("Average kills for a Crystal Spawn"),
            "index": 16,
            "keyQuantity": 30,
            "scaling": new GameText("inverseDecay"),
            "scalingId": 3,
            "totalValue": 350,
            "decimalDisplay": undefined,
            "description": new GameText("This_tracks_your_Crystal_Mob_spawn_chance!_While_this_is_capped_at_1_in_10,_you_get_BONUS_Exp_and_Drops_if_your_Crystal_Spawn_is_better!_For_example,_if_your_average_kills_is_1_in_5,_you're_getting_2x_Exp_and_Drops_from_Crystals!"),
            "explanation": new GameText("This_tracks_your_Crystal_Mob_spawn_chance!_While_this_is_capped_at_1_in_10,_you_get_BONUS_Exp_and_Drops_if_your_Crystal_Spawn_is_better!_For_example,_if_your_average_kills_is_1_in_5,_you're_getting_2x_Exp_and_Drops_from_Crystals!"),
            "uiPosition": 28,
            "unlockLevel": 1470,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    16
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 1470
                }
            }
        }),
        new TomeListingRepoRowBase(17, <TomeListingRepoRowModel>{
            "name": new GameText("Dungeon Rank"),
            "index": 17,
            "keyQuantity": 30,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 29,
            "unlockLevel": 1510,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    17
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 1510
                }
            }
        }),
        new TomeListingRepoRowBase(18, <TomeListingRepoRowModel>{
            "name": new GameText("Highest Drop Rate Multi"),
            "index": 18,
            "keyQuantity": 40,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 350,
            "decimalDisplay": 1,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 30,
            "unlockLevel": 1550,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    18
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 1550
                }
            }
        }),
        new TomeListingRepoRowBase(19, <TomeListingRepoRowModel>{
            "name": new GameText("Constellations Completed"),
            "index": 19,
            "keyQuantity": 49,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 31,
            "unlockLevel": 1590,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    19
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 1590
                }
            }
        }),
        new TomeListingRepoRowBase(20, <TomeListingRepoRowModel>{
            "name": new GameText("Most DMG Dealt to Gravestone in a Weekly Battle"),
            "index": 20,
            "keyQuantity": 300000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("Gravestone_appears_when_you_defeat_all_weekly_bosses._This_is_the_negative_number_shown_after."),
            "explanation": new GameText("Gravestone_appears_when_you_defeat_all_weekly_bosses._This_is_the_negative_number_shown_after."),
            "uiPosition": 101,
            "unlockLevel": 5355,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    20
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 5355
                }
            }
        }),
        new TomeListingRepoRowBase(21, <TomeListingRepoRowModel>{
            "name": new GameText("Unique Obols Found"),
            "index": 21,
            "keyQuantity": 107,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 32,
            "unlockLevel": 1630,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    21
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 1630
                }
            }
        }),
        new TomeListingRepoRowBase(22, <TomeListingRepoRowModel>{
            "name": new GameText("Total Bubble LV"),
            "index": 22,
            "keyQuantity": 1000000,
            "scaling": new GameText("boundedDecay"),
            "scalingId": 4,
            "totalValue": 1750,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 4,
            "unlockLevel": 510,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    22
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 510
                }
            }
        }),
        new TomeListingRepoRowBase(23, <TomeListingRepoRowModel>{
            "name": new GameText("Total Vial LV"),
            "index": 23,
            "keyQuantity": 962,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 600,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 33,
            "unlockLevel": 1670,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    23
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 1670
                }
            }
        }),
        new TomeListingRepoRowBase(24, <TomeListingRepoRowModel>{
            "name": new GameText("Total Sigil LV"),
            "index": 24,
            "keyQuantity": 120,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 500,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 34,
            "unlockLevel": 1710,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    24
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 1710
                }
            }
        }),
        new TomeListingRepoRowBase(25, <TomeListingRepoRowModel>{
            "name": new GameText("Jackpots Hit in Arcade"),
            "index": 25,
            "keyQuantity": 4,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 80,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 26,
            "unlockLevel": 1390,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    25
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 1390
                }
            }
        }),
        new TomeListingRepoRowBase(26, <TomeListingRepoRowModel>{
            "name": new GameText("Post Office PO Boxes Earned"),
            "index": 26,
            "keyQuantity": 20000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 35,
            "unlockLevel": 1750,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    26
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 1750
                }
            }
        }),
        new TomeListingRepoRowBase(27, <TomeListingRepoRowModel>{
            "name": new GameText("Highest Killroy Score on a Warrior"),
            "index": 27,
            "keyQuantity": 3000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 36,
            "unlockLevel": 1795,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    27
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 1795
                }
            }
        }),
        new TomeListingRepoRowBase(28, <TomeListingRepoRowModel>{
            "name": new GameText("Highest Killroy Score on an Archer"),
            "index": 28,
            "keyQuantity": 3000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 37,
            "unlockLevel": 1840,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    28
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 1840
                }
            }
        }),
        new TomeListingRepoRowBase(29, <TomeListingRepoRowModel>{
            "name": new GameText("Highest Killroy Score on a Mage"),
            "index": 29,
            "keyQuantity": 3000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 38,
            "unlockLevel": 1885,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    29
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 1885
                }
            }
        }),
        new TomeListingRepoRowBase(30, <TomeListingRepoRowModel>{
            "name": new GameText("Fastest Time to kill Chaotic Efaunt (in Seconds)"),
            "index": 30,
            "keyQuantity": 10,
            "scaling": new GameText("inverseDecay"),
            "scalingId": 3,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 42,
            "unlockLevel": 2065,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    30
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 2065
                }
            }
        }),
        new TomeListingRepoRowBase(31, <TomeListingRepoRowModel>{
            "name": new GameText("Largest Oak Log Printer Sample"),
            "index": 31,
            "keyQuantity": 9,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 43,
            "unlockLevel": 2110,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    31
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 2110
                }
            }
        }),
        new TomeListingRepoRowBase(32, <TomeListingRepoRowModel>{
            "name": new GameText("Largest Copper Ore Printer Sample"),
            "index": 32,
            "keyQuantity": 9,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 44,
            "unlockLevel": 2155,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    32
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 2155
                }
            }
        }),
        new TomeListingRepoRowBase(33, <TomeListingRepoRowModel>{
            "name": new GameText("Largest Spore Cap Printer Sample"),
            "index": 33,
            "keyQuantity": 9,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 45,
            "unlockLevel": 2200,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    33
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 2200
                }
            }
        }),
        new TomeListingRepoRowBase(34, <TomeListingRepoRowModel>{
            "name": new GameText("Largest Goldfish Printer Sample"),
            "index": 34,
            "keyQuantity": 9,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 46,
            "unlockLevel": 2245,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    34
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 2245
                }
            }
        }),
        new TomeListingRepoRowBase(35, <TomeListingRepoRowModel>{
            "name": new GameText("Largest Fly Printer Sample"),
            "index": 35,
            "keyQuantity": 9,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 47,
            "unlockLevel": 2290,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    35
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 2290
                }
            }
        }),
        new TomeListingRepoRowBase(36, <TomeListingRepoRowModel>{
            "name": new GameText("Best Non Duplicate Goblin Gorefest Wave"),
            "index": 36,
            "keyQuantity": 120,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("Non_Duplicate_means_you_can_only_place_1_of_each_Wizard_Type,_2_or_more_invalidates_the_attempt."),
            "explanation": new GameText("Non_Duplicate_means_you_can_only_place_1_of_each_Wizard_Type,_2_or_more_invalidates_the_attempt."),
            "uiPosition": 49,
            "unlockLevel": 2380,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    36
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 2380
                }
            }
        }),
        new TomeListingRepoRowBase(37, <TomeListingRepoRowModel>{
            "name": new GameText("Total Best Wave in Worship"),
            "index": 37,
            "keyQuantity": 1000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 48,
            "unlockLevel": 2335,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    37
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 2335
                }
            }
        }),
        new TomeListingRepoRowBase(38, <TomeListingRepoRowModel>{
            "name": new GameText("Total Digits of all Deathnote Kills"),
            "index": 38,
            "keyQuantity": 700,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 600,
            "decimalDisplay": undefined,
            "description": new GameText("For_example,_1,520_kills_would_be_4_digits,_and_this_is_for_all_monster_types."),
            "explanation": new GameText("For_example,_1,520_kills_would_be_4_digits,_and_this_is_for_all_monster_types."),
            "uiPosition": 51,
            "unlockLevel": 2470,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    38
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 2470
                }
            }
        }),
        new TomeListingRepoRowBase(39, <TomeListingRepoRowModel>{
            "name": new GameText("Equinox Clouds Completed"),
            "index": 39,
            "keyQuantity": 31,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 750,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 56,
            "unlockLevel": 2695,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    39
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 2695
                }
            }
        }),
        new TomeListingRepoRowBase(40, <TomeListingRepoRowModel>{
            "name": new GameText("Total Refinery Rank"),
            "index": 40,
            "keyQuantity": 120,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 450,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 53,
            "unlockLevel": 2560,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    40
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 2560
                }
            }
        }),
        new TomeListingRepoRowBase(41, <TomeListingRepoRowModel>{
            "name": new GameText("Total Atom Upgrade LV"),
            "index": 41,
            "keyQuantity": 150,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 54,
            "unlockLevel": 2605,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    41
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 2605
                }
            }
        }),
        new TomeListingRepoRowBase(42, <TomeListingRepoRowModel>{
            "name": new GameText("Total Construct Buildings LV"),
            "index": 42,
            "keyQuantity": 4000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 900,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 55,
            "unlockLevel": 2650,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    42
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 2650
                }
            }
        }),
        new TomeListingRepoRowBase(43, <TomeListingRepoRowModel>{
            "name": new GameText("Most Tottoise in Storage"),
            "index": 43,
            "keyQuantity": 5,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 150,
            "decimalDisplay": undefined,
            "description": new GameText("Tottoise_is_the_11th_Shiny_Critter_unlocked_from_the_Jade_Emporium_in_World_6"),
            "explanation": new GameText("Tottoise_is_the_11th_Shiny_Critter_unlocked_from_the_Jade_Emporium_in_World_6"),
            "uiPosition": 102,
            "unlockLevel": 5435,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    43
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 5435
                }
            }
        }),
        new TomeListingRepoRowBase(44, <TomeListingRepoRowModel>{
            "name": new GameText("Most Greenstacks in Storage"),
            "index": 44,
            "keyQuantity": 150,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 600,
            "decimalDisplay": undefined,
            "description": new GameText("Greenstack_is_when_you_have_10,000,000_or_more_of_a_single_item_in_your_Storage_Chest."),
            "explanation": new GameText("Greenstack_is_when_you_have_10,000,000_or_more_of_a_single_item_in_your_Storage_Chest."),
            "uiPosition": 57,
            "unlockLevel": 2740,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    44
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 2740
                }
            }
        }),
        new TomeListingRepoRowBase(45, <TomeListingRepoRowModel>{
            "name": new GameText("Rift Levels Completed"),
            "index": 45,
            "keyQuantity": 49,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 500,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 65,
            "unlockLevel": 3150,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    45
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 3150
                }
            }
        }),
        new TomeListingRepoRowBase(46, <TomeListingRepoRowModel>{
            "name": new GameText("Highest Power Mob"),
            "index": 46,
            "keyQuantity": 5,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 150,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 60,
            "unlockLevel": 2875,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    46
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 2875
                }
            }
        }),
        new TomeListingRepoRowBase(47, <TomeListingRepoRowModel>{
            "name": new GameText("Fastest Time reaching Round 100 Arena (in Seconds)"),
            "index": 47,
            "keyQuantity": 50,
            "scaling": new GameText("inverseDecay"),
            "scalingId": 3,
            "totalValue": 180,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 61,
            "unlockLevel": 2930,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    47
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 2930
                }
            }
        }),
        new TomeListingRepoRowBase(48, <TomeListingRepoRowModel>{
            "name": new GameText("Total Kitchen Upgrade LV"),
            "index": 48,
            "keyQuantity": 8000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 59,
            "unlockLevel": 2830,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    48
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 2830
                }
            }
        }),
        new TomeListingRepoRowBase(49, <TomeListingRepoRowModel>{
            "name": new GameText("Total Shiny Mob LV"),
            "index": 49,
            "keyQuantity": 750,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 62,
            "unlockLevel": 2985,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    49
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 2985
                }
            }
        }),
        new TomeListingRepoRowBase(50, <TomeListingRepoRowModel>{
            "name": new GameText("Total Cooking Meals LV"),
            "index": 50,
            "keyQuantity": 5400,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 750,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 58,
            "unlockLevel": 2785,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    50
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 2785
                }
            }
        }),
        new TomeListingRepoRowBase(51, <TomeListingRepoRowModel>{
            "name": new GameText("Total Mob Breedability LV"),
            "index": 51,
            "keyQuantity": 500,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 63,
            "unlockLevel": 3040,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    51
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 3040
                }
            }
        }),
        new TomeListingRepoRowBase(52, <TomeListingRepoRowModel>{
            "name": new GameText("Total Lab Chips Owned"),
            "index": 52,
            "keyQuantity": 100,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 150,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 64,
            "unlockLevel": 3095,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    52
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 3095
                }
            }
        }),
        new TomeListingRepoRowBase(53, <TomeListingRepoRowModel>{
            "name": new GameText("Total Colosseum Score"),
            "index": 53,
            "keyQuantity": 10,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 14,
            "unlockLevel": 910,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    53
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 910
                }
            }
        }),
        new TomeListingRepoRowBase(54, <TomeListingRepoRowModel>{
            "name": new GameText("Most Giants Killed in a Single Week"),
            "index": 54,
            "keyQuantity": 25,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 52,
            "unlockLevel": 2515,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    54
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 2515
                }
            }
        }),
        new TomeListingRepoRowBase(55, <TomeListingRepoRowModel>{
            "name": new GameText("Total Onyx Statues"),
            "index": 55,
            "keyQuantity": 28,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 450,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 66,
            "unlockLevel": 3205,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    55
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 3205
                }
            }
        }),
        new TomeListingRepoRowBase(56, <TomeListingRepoRowModel>{
            "name": new GameText("Fastest Time to Kill 200 Tremor Wurms (in Seconds)"),
            "index": 56,
            "keyQuantity": 30,
            "scaling": new GameText("inverseDecay"),
            "scalingId": 3,
            "totalValue": 150,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 77,
            "unlockLevel": 3810,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    56
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 3810
                }
            }
        }),
        new TomeListingRepoRowBase(57, <TomeListingRepoRowModel>{
            "name": new GameText("Total Boat Upgrade LV"),
            "index": 57,
            "keyQuantity": 10000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 68,
            "unlockLevel": 3315,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    57
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 3315
                }
            }
        }),
        new TomeListingRepoRowBase(58, <TomeListingRepoRowModel>{
            "name": new GameText("God Rank in Divinity"),
            "index": 58,
            "keyQuantity": 10,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 76,
            "unlockLevel": 3755,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    58
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 3755
                }
            }
        }),
        new TomeListingRepoRowBase(59, <TomeListingRepoRowModel>{
            "name": new GameText("Total Gaming Plants Evolved"),
            "index": 59,
            "keyQuantity": 100000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 72,
            "unlockLevel": 3535,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    59
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 3535
                }
            }
        }),
        new TomeListingRepoRowBase(60, <TomeListingRepoRowModel>{
            "name": new GameText("Total Artifacts Found"),
            "index": 60,
            "keyQuantity": 185,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 1000,
            "decimalDisplay": undefined,
            "description": new GameText("Rarer_versions_of_an_artifact_count_for_more,_so_an_Ancient_Form_Artifact_counts_as_+2,_Eldritch_Form_counts_as_+3,_and_so_on..."),
            "explanation": new GameText("Rarer_versions_of_an_artifact_count_for_more,_so_an_Ancient_Form_Artifact_counts_as_+2,_Eldritch_Form_counts_as_+3,_and_so_on..."),
            "uiPosition": 67,
            "unlockLevel": 3260,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    60
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 3260
                }
            }
        }),
        new TomeListingRepoRowBase(61, <TomeListingRepoRowModel>{
            "name": new GameText("Gold Bar Sailing Treasure Owned"),
            "index": 61,
            "keyQuantity": 14,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 69,
            "unlockLevel": 3370,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    61
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 3370
                }
            }
        }),
        new TomeListingRepoRowBase(62, <TomeListingRepoRowModel>{
            "name": new GameText("Highest Captain LV"),
            "index": 62,
            "keyQuantity": 25,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 150,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 70,
            "unlockLevel": 3425,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    62
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 3425
                }
            }
        }),
        new TomeListingRepoRowBase(63, <TomeListingRepoRowModel>{
            "name": new GameText("Highest Immortal Snail LV"),
            "index": 63,
            "keyQuantity": 50,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 74,
            "unlockLevel": 3645,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    63
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 3645
                }
            }
        }),
        new TomeListingRepoRowBase(64, <TomeListingRepoRowModel>{
            "name": new GameText("Best Gold Nugget"),
            "index": 64,
            "keyQuantity": 9,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 73,
            "unlockLevel": 3590,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    64
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 3590
                }
            }
        }),
        new TomeListingRepoRowBase(65, <TomeListingRepoRowModel>{
            "name": new GameText("Items Found"),
            "index": 65,
            "keyQuantity": 1800,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 1300,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 3,
            "unlockLevel": 470,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    65
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 470
                }
            }
        }),
        new TomeListingRepoRowBase(66, <TomeListingRepoRowModel>{
            "name": new GameText("Most Gaming Bits Owned"),
            "index": 66,
            "keyQuantity": 80,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 71,
            "unlockLevel": 3480,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    66
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 3480
                }
            }
        }),
        new TomeListingRepoRowBase(67, <TomeListingRepoRowModel>{
            "name": new GameText("Highest Crop OG"),
            "index": 67,
            "keyQuantity": 6,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 90,
            "unlockLevel": 4625,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    67
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 4625
                }
            }
        }),
        new TomeListingRepoRowBase(68, <TomeListingRepoRowModel>{
            "name": new GameText("Total Crops Discovered"),
            "index": 68,
            "keyQuantity": 120,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 350,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 88,
            "unlockLevel": 4495,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    68
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 4495
                }
            }
        }),
        new TomeListingRepoRowBase(69, <TomeListingRepoRowModel>{
            "name": new GameText("Total Golden Food Beanstacks"),
            "index": 69,
            "keyQuantity": 30,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("Supersized_Gold_Food_Beanstacks_count_as_2_Beanstacks!"),
            "explanation": new GameText("Supersized_Gold_Food_Beanstacks_count_as_2_Beanstacks!"),
            "uiPosition": 89,
            "unlockLevel": 4560,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    69
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 4560
                }
            }
        }),
        new TomeListingRepoRowBase(70, <TomeListingRepoRowModel>{
            "name": new GameText("Total Summoning Upgrades LV"),
            "index": 70,
            "keyQuantity": 10000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 98,
            "unlockLevel": 5145,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    70
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 5145
                }
            }
        }),
        new TomeListingRepoRowBase(71, <TomeListingRepoRowModel>{
            "name": new GameText("Total Career Summoning Wins"),
            "index": 71,
            "keyQuantity": 160,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 500,
            "decimalDisplay": undefined,
            "description": new GameText("Rack_up_those_wins!_Endless_Summoning_wins_count_for_this_too,_of_course!"),
            "explanation": new GameText("Rack_up_those_wins!_Endless_Summoning_wins_count_for_this_too,_of_course!"),
            "uiPosition": 97,
            "unlockLevel": 5080,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    71
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 5080
                }
            }
        }),
        new TomeListingRepoRowBase(72, <TomeListingRepoRowModel>{
            "name": new GameText("Ninja Floors Unlocked"),
            "index": 72,
            "keyQuantity": 12,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 94,
            "unlockLevel": 4885,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    72
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 4885
                }
            }
        }),
        new TomeListingRepoRowBase(73, <TomeListingRepoRowModel>{
            "name": new GameText("Familiars Owned in Summoning"),
            "index": 73,
            "keyQuantity": 600,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 150,
            "decimalDisplay": undefined,
            "description": new GameText("Measured_in_terms_of_Grey_Slime,_so_a_Vrumbi_would_count_as_3,_Bloomy_as_12,_and_so_on."),
            "explanation": new GameText("Measured_in_terms_of_Grey_Slime,_so_a_Vrumbi_would_count_as_3,_Bloomy_as_12,_and_so_on."),
            "uiPosition": 99,
            "unlockLevel": 5210,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    73
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 5210
                }
            }
        }),
        new TomeListingRepoRowBase(74, <TomeListingRepoRowModel>{
            "name": new GameText("Jade Emporium Upgrades Purchased"),
            "index": 74,
            "keyQuantity": 50,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 700,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 95,
            "unlockLevel": 4950,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    74
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 4950
                }
            }
        }),
        new TomeListingRepoRowBase(75, <TomeListingRepoRowModel>{
            "name": new GameText("Total Minigame Highscore"),
            "index": 75,
            "keyQuantity": 450,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 100,
            "decimalDisplay": undefined,
            "description": new GameText("This_is_Choppin_game,_Mining_Cart_game,_Fishing_game,_Catching_Hoops_game,_and_Trapping_game"),
            "explanation": new GameText("This_is_Choppin_game,_Mining_Cart_game,_Fishing_game,_Catching_Hoops_game,_and_Trapping_game"),
            "uiPosition": 21,
            "unlockLevel": 1190,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    75
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 1190
                }
            }
        }),
        new TomeListingRepoRowBase(76, <TomeListingRepoRowModel>{
            "name": new GameText("Total Prayer Upgrade LV"),
            "index": 76,
            "keyQuantity": 673,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 50,
            "unlockLevel": 2425,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    76
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 2425
                }
            }
        }),
        new TomeListingRepoRowBase(77, <TomeListingRepoRowModel>{
            "name": new GameText("Total Land Rank"),
            "index": 77,
            "keyQuantity": 5000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("Land_Ranks_are_from_the_Farming_skill,_in_World_6._Unlocked_from_the_Night_Market!"),
            "explanation": new GameText("Land_Ranks_are_from_the_Farming_skill,_in_World_6._Unlocked_from_the_Night_Market!"),
            "uiPosition": 91,
            "unlockLevel": 4690,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    77
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 4690
                }
            }
        }),
        new TomeListingRepoRowBase(78, <TomeListingRepoRowModel>{
            "name": new GameText("Largest Magic Bean Trade"),
            "index": 78,
            "keyQuantity": 1000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 92,
            "unlockLevel": 4755,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    78
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 4755
                }
            }
        }),
        new TomeListingRepoRowBase(79, <TomeListingRepoRowModel>{
            "name": new GameText("Most Balls earned from LBoFaF"),
            "index": 79,
            "keyQuantity": 1000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 150,
            "decimalDisplay": undefined,
            "description": new GameText("LBoFaF_means_Lava's_Ballpit_of_Fire_and_Fury,_the_bonus_round_in_Arcade"),
            "explanation": new GameText("LBoFaF_means_Lava's_Ballpit_of_Fire_and_Fury,_the_bonus_round_in_Arcade"),
            "uiPosition": 25,
            "unlockLevel": 1350,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    79
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 1350
                }
            }
        }),
        new TomeListingRepoRowBase(80, <TomeListingRepoRowModel>{
            "name": new GameText("Total Arcade Gold Ball Shop Upgrade LV"),
            "index": 80,
            "keyQuantity": 6800,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 1200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 24,
            "unlockLevel": 1310,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    80
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 1310
                }
            }
        }),
        new TomeListingRepoRowBase(81, <TomeListingRepoRowModel>{
            "name": new GameText("Vault Upgrade bonus LV"),
            "index": 81,
            "keyQuantity": 1200,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 1200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 11,
            "unlockLevel": 790,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    81
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 790
                }
            }
        }),
        new TomeListingRepoRowBase(82, <TomeListingRepoRowModel>{
            "name": new GameText("Total Gambit Time (in Seconds)"),
            "index": 82,
            "keyQuantity": 3600,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("Gambit_is_the_14th_Cavern_in_The_Hole."),
            "explanation": new GameText("Gambit_is_the_14th_Cavern_in_The_Hole."),
            "uiPosition": 86,
            "unlockLevel": 4365,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    82
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 4365
                }
            }
        }),
        new TomeListingRepoRowBase(83, <TomeListingRepoRowModel>{
            "name": new GameText("Total Digits of all Cavern Resources"),
            "index": 83,
            "keyQuantity": 500,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 750,
            "decimalDisplay": undefined,
            "description": new GameText("For_example,_if_you_had_1273_gravel_and_422_gold_dust,_thats_7_Digits._If_you_then_got_23_quaver_notes_from_harp,_thats_another_2_digits,_making_your_total_9_Digits."),
            "explanation": new GameText("For_example,_if_you_had_1273_gravel_and_422_gold_dust,_thats_7_Digits._If_you_then_got_23_quaver_notes_from_harp,_thats_another_2_digits,_making_your_total_9_Digits."),
            "uiPosition": 80,
            "unlockLevel": 3975,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    83
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 3975
                }
            }
        }),
        new TomeListingRepoRowBase(84, <TomeListingRepoRowModel>{
            "name": new GameText("Total LV of Cavern Villagers"),
            "index": 84,
            "keyQuantity": 200,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 350,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 79,
            "unlockLevel": 3920,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    84
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 3920
                }
            }
        }),
        new TomeListingRepoRowBase(85, <TomeListingRepoRowModel>{
            "name": new GameText("Megafeathers Earned from Orion"),
            "index": 85,
            "keyQuantity": 12,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 39,
            "unlockLevel": 1930,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    85
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 1930
                }
            }
        }),
        new TomeListingRepoRowBase(86, <TomeListingRepoRowModel>{
            "name": new GameText("Megafish Earned from Poppy"),
            "index": 86,
            "keyQuantity": 12,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 40,
            "unlockLevel": 1975,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    86
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 1975
                }
            }
        }),
        new TomeListingRepoRowBase(87, <TomeListingRepoRowModel>{
            "name": new GameText("Best Bravery Monument Round"),
            "index": 87,
            "keyQuantity": 50,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("Bravery_Monument_is_the_4th_Cavern_in_The_Hole._The_Hole_is_found_in_World_5."),
            "explanation": new GameText("Bravery_Monument_is_the_4th_Cavern_in_The_Hole._The_Hole_is_found_in_World_5."),
            "uiPosition": 83,
            "unlockLevel": 4170,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    87
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 4170
                }
            }
        }),
        new TomeListingRepoRowBase(88, <TomeListingRepoRowModel>{
            "name": new GameText("Best Justice Monument Round"),
            "index": 88,
            "keyQuantity": 200,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("Justice_Monument_is_the_10th_Cavern_in_The_Hole._'Best_Round'_here_means_your_highest_Court_Case_reached_in_a_run."),
            "explanation": new GameText("Justice_Monument_is_the_10th_Cavern_in_The_Hole._'Best_Round'_here_means_your_highest_Court_Case_reached_in_a_run."),
            "uiPosition": 84,
            "unlockLevel": 4235,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    88
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 4235
                }
            }
        }),
        new TomeListingRepoRowBase(89, <TomeListingRepoRowModel>{
            "name": new GameText("Best Wisdom Monument Round"),
            "index": 89,
            "keyQuantity": 18,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("Wisdom_Monument_is_the_13th_Cavern_in_The_Hole."),
            "explanation": new GameText("Wisdom_Monument_is_the_13th_Cavern_in_The_Hole."),
            "uiPosition": 85,
            "unlockLevel": 4300,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    89
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 4300
                }
            }
        }),
        new TomeListingRepoRowBase(90, <TomeListingRepoRowModel>{
            "name": new GameText("Best Deathbringer Max Damage in Wraith Mode"),
            "index": 90,
            "keyQuantity": 10,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("Deathbringer_is_the_Blood_Berserker's_Master_Class,_given_by_Masterius_NPC_in_World_6._You_need_to_open_your_grimoire_to_register_damage."),
            "explanation": new GameText("Deathbringer_is_the_Blood_Berserker's_Master_Class,_given_by_Masterius_NPC_in_World_6._You_need_to_open_your_grimoire_to_register_damage."),
            "uiPosition": 103,
            "unlockLevel": 5515,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    90
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 5515
                }
            }
        }),
        new TomeListingRepoRowBase(91, <TomeListingRepoRowModel>{
            "name": new GameText("Best Dawg Den score"),
            "index": 91,
            "keyQuantity": 7,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("The_Dawg_Den_is_the_3rd_Cavern_in_The_Hole._The_Hole_is_found_in_World_5."),
            "explanation": new GameText("The_Dawg_Den_is_the_3rd_Cavern_in_The_Hole._The_Hole_is_found_in_World_5."),
            "uiPosition": 82,
            "unlockLevel": 4105,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    91
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 4105
                }
            }
        }),
        new TomeListingRepoRowBase(92, <TomeListingRepoRowModel>{
            "name": new GameText("Total Resource Layers Destroyed"),
            "index": 92,
            "keyQuantity": 150,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 350,
            "decimalDisplay": undefined,
            "description": new GameText("Destroying_Layers_includes_the_following_caverns..._Motherlode,_Eternal_Hive,_and_Evertree_Cavern,_with_more_added_later!"),
            "explanation": new GameText("Destroying_Layers_includes_the_following_caverns..._Motherlode,_Eternal_Hive,_and_Evertree_Cavern,_with_more_added_later!"),
            "uiPosition": 81,
            "unlockLevel": 4040,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    92
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 4040
                }
            }
        }),
        new TomeListingRepoRowBase(93, <TomeListingRepoRowModel>{
            "name": new GameText("Total Opals Found"),
            "index": 93,
            "keyQuantity": 500,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 78,
            "unlockLevel": 3865,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    93
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 3865
                }
            }
        }),
        new TomeListingRepoRowBase(94, <TomeListingRepoRowModel>{
            "name": new GameText("Best Pure Memory Round Reached"),
            "index": 94,
            "keyQuantity": 13,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 50,
            "decimalDisplay": undefined,
            "description": new GameText("Yea_nah,_I_aint_snitchin'._This_is_a_SECRET_mode."),
            "explanation": new GameText("Yea_nah,_I_aint_snitchin'._This_is_a_SECRET_mode."),
            "uiPosition": 87,
            "unlockLevel": 4430,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    94
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 4430
                }
            }
        }),
        new TomeListingRepoRowBase(95, <TomeListingRepoRowModel>{
            "name": new GameText("Spirited Valley Emperor Boss Kills"),
            "index": 95,
            "keyQuantity": 100,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("This_counts_your_current_Showdown_for_the_Emperor_boss_in_World_6,_not_the_total_amount_of_kills."),
            "explanation": new GameText("This_counts_your_current_Showdown_for_the_Emperor_boss_in_World_6,_not_the_total_amount_of_kills."),
            "uiPosition": 109,
            "unlockLevel": 5995,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    95
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 5995
                }
            }
        }),
        new TomeListingRepoRowBase(96, <TomeListingRepoRowModel>{
            "name": new GameText("Total Summoning Boss Stone victories"),
            "index": 96,
            "keyQuantity": 28,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("This_is_the_TOTAL_wins_you_have_against_all_Summoning_Bosses_combined._These_are_the_bossfights_from_the_stones,_like_the_one_next_to_Tribal_Shaman_NPC!"),
            "explanation": new GameText("This_is_the_TOTAL_wins_you_have_against_all_Summoning_Bosses_combined._These_are_the_bossfights_from_the_stones,_like_the_one_next_to_Tribal_Shaman_NPC!"),
            "uiPosition": 100,
            "unlockLevel": 5275,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    96
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 5275
                }
            }
        }),
        new TomeListingRepoRowBase(97, <TomeListingRepoRowModel>{
            "name": new GameText("Total Coral Reef upgrades"),
            "index": 97,
            "keyQuantity": 37,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("The_Coral_Reef_is_a_feature_in_World_7_town,_unlocked_by_rescuing_Humble_Hugh's_missing_Fishies!"),
            "explanation": new GameText("The_Coral_Reef_is_a_feature_in_World_7_town,_unlocked_by_rescuing_Humble_Hugh's_missing_Fishies!"),
            "uiPosition": 110,
            "unlockLevel": 6075,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    97
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 6075
                }
            }
        }),
        new TomeListingRepoRowBase(98, <TomeListingRepoRowModel>{
            "name": new GameText("Deepest Depth reached in a single Delve"),
            "index": 98,
            "keyQuantity": 100,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("This_is_for_the_Spelunking_skill,_it's_just_the_deepest_you've_gone_in_a_single_attempt."),
            "explanation": new GameText("This_is_for_the_Spelunking_skill,_it's_just_the_deepest_you've_gone_in_a_single_attempt."),
            "uiPosition": 113,
            "unlockLevel": 6315,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    98
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 6315
                }
            }
        }),
        new TomeListingRepoRowBase(99, <TomeListingRepoRowModel>{
            "name": new GameText("Total Ninja Knowledge Upgrades LV"),
            "index": 99,
            "keyQuantity": 5000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 500,
            "decimalDisplay": undefined,
            "description": new GameText("Ninja_Knowledge_is_the_upgrade_tree_accessed_within_Sneaking._This_includes_mini_knowledge_upgrades,_but_you'll_unlock_those_later..."),
            "explanation": new GameText("Ninja_Knowledge_is_the_upgrade_tree_accessed_within_Sneaking._This_includes_mini_knowledge_upgrades,_but_you'll_unlock_those_later..."),
            "uiPosition": 96,
            "unlockLevel": 5015,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    99
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 5015
                }
            }
        }),
        new TomeListingRepoRowBase(100, <TomeListingRepoRowModel>{
            "name": new GameText("Best Windwalker Max Damage in Tempest Mode"),
            "index": 100,
            "keyQuantity": 10,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("Windwalker_is_the_Beast_Masters's_Master_Class,_given_by_Masterius_NPC_in_World_6._You_need_to_open_your_Compass_to_register_damage."),
            "explanation": new GameText("Windwalker_is_the_Beast_Masters's_Master_Class,_given_by_Masterius_NPC_in_World_6._You_need_to_open_your_Compass_to_register_damage."),
            "uiPosition": 104,
            "unlockLevel": 5595,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    100
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 5595
                }
            }
        }),
        new TomeListingRepoRowBase(101, <TomeListingRepoRowModel>{
            "name": new GameText("Best Arcane Cultist Max Damage in Arcanist Mode"),
            "index": 101,
            "keyQuantity": 10,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("Arcane_Cultist_is_the_Bubonic_Conjuror's_Master_Class,_given_by_Masterius_NPC_in_World_6._You_need_to_open_your_Tesseract_to_register_damage."),
            "explanation": new GameText("Arcane_Cultist_is_the_Bubonic_Conjuror's_Master_Class,_given_by_Masterius_NPC_in_World_6._You_need_to_open_your_Tesseract_to_register_damage."),
            "uiPosition": 105,
            "unlockLevel": 5675,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    101
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 5675
                }
            }
        }),
        new TomeListingRepoRowBase(102, <TomeListingRepoRowModel>{
            "name": new GameText("Biggest Haul in a single Delve"),
            "index": 102,
            "keyQuantity": 25,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("This_is_for_the_Spelunking_skill,_it's_just_the_most_amount_of_Amber_you've_gotten_in_a_single_attempt."),
            "explanation": new GameText("This_is_for_the_Spelunking_skill,_it's_just_the_most_amount_of_Amber_you've_gotten_in_a_single_attempt."),
            "uiPosition": 114,
            "unlockLevel": 6395,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    102
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 6395
                }
            }
        }),
        new TomeListingRepoRowBase(103, <TomeListingRepoRowModel>{
            "name": new GameText("Total Spelunk Shop Upgrades LV"),
            "index": 103,
            "keyQuantity": 2000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 500,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 111,
            "unlockLevel": 6155,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    103
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 6155
                }
            }
        }),
        new TomeListingRepoRowBase(104, <TomeListingRepoRowModel>{
            "name": new GameText("Total Spelunk Discoveries made"),
            "index": 104,
            "keyQuantity": 90,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("A_Discovery_is_when_you_destroy_a_rock_for_the_first_time_in_a_cave._It's_basically_how_many_unique_'things'_you've_encountered_while_spelunking!"),
            "explanation": new GameText("A_Discovery_is_when_you_destroy_a_rock_for_the_first_time_in_a_cave._It's_basically_how_many_unique_'things'_you've_encountered_while_spelunking!"),
            "uiPosition": 112,
            "unlockLevel": 6235,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    104
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 6235
                }
            }
        }),
        new TomeListingRepoRowBase(105, <TomeListingRepoRowModel>{
            "name": new GameText("Highest leveled Spelunker"),
            "index": 105,
            "keyQuantity": 200,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("In_other_words,_this_is_the_Spelunking_LV_of_the_highest_leveled_spelunker_in_your_account."),
            "explanation": new GameText("In_other_words,_this_is_the_Spelunking_LV_of_the_highest_leveled_spelunker_in_your_account."),
            "uiPosition": 115,
            "unlockLevel": 6475,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    105
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 6475
                }
            }
        }),
        new TomeListingRepoRowBase(106, <TomeListingRepoRowModel>{
            "name": new GameText("Lava Dev Streams watched"),
            "index": 106,
            "keyQuantity": 20,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("To_get_+1_Stream_Watched,_you_need_to_tune_in_at_Twitch.tv/_Lava贫Flame2_and_keep_an_eye_out_for_when_I_enable_+1_TOME_mode!_It'll_happen_multiple_times_per_stream."),
            "explanation": new GameText("To_get_+1_Stream_Watched,_you_need_to_tune_in_at_Twitch.tv/_Lava贫Flame2_and_keep_an_eye_out_for_when_I_enable_+1_TOME_mode!_It'll_happen_multiple_times_per_stream."),
            "uiPosition": 20,
            "unlockLevel": 1150,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    106
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 1150
                }
            }
        }),
        new TomeListingRepoRowBase(107, <TomeListingRepoRowModel>{
            "name": new GameText("Nametags Found"),
            "index": 107,
            "keyQuantity": 20,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 700,
            "decimalDisplay": undefined,
            "description": new GameText("This_only_counts_the_amount_of_unique_nametags_you_found..._but_don't_throw_away_your_duplicate_nametags!_You'll_need_them_for_The_Gallery_in_World_7!"),
            "explanation": new GameText("This_only_counts_the_amount_of_unique_nametags_you_found..._but_don't_throw_away_your_duplicate_nametags!_You'll_need_them_for_The_Gallery_in_World_7!"),
            "uiPosition": 16,
            "unlockLevel": 990,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    107
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 990
                }
            }
        }),
        new TomeListingRepoRowBase(108, <TomeListingRepoRowModel>{
            "name": new GameText("Megaflesh Earned from Bubba"),
            "index": 108,
            "keyQuantity": 12,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 41,
            "unlockLevel": 2020,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    108
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 2020
                }
            }
        }),
        new TomeListingRepoRowBase(109, <TomeListingRepoRowModel>{
            "name": new GameText("Premium Hats Found"),
            "index": 109,
            "keyQuantity": 75,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 700,
            "decimalDisplay": undefined,
            "description": new GameText("This_metric_is_based_on_the_total_hats_you've_deposited_to_the_Hat_Rack_in_World_3!"),
            "explanation": new GameText("This_metric_is_based_on_the_total_hats_you've_deposited_to_the_Hat_Rack_in_World_3!"),
            "uiPosition": 17,
            "unlockLevel": 1030,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    109
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 1030
                }
            }
        }),
        new TomeListingRepoRowBase(110, <TomeListingRepoRowModel>{
            "name": new GameText("Minehead Opponents Defeated"),
            "index": 110,
            "keyQuantity": 40,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 600,
            "decimalDisplay": undefined,
            "description": new GameText("Haven't_heard_of_Mr_Minehead's_Depth_Charge_game_yet?_It's_great,_you'll_find_it_deep_in_World_7!"),
            "explanation": new GameText("Haven't_heard_of_Mr_Minehead's_Depth_Charge_game_yet?_It's_great,_you'll_find_it_deep_in_World_7!"),
            "uiPosition": 116,
            "unlockLevel": 6555,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    110
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 6555
                }
            }
        }),
        new TomeListingRepoRowBase(111, <TomeListingRepoRowModel>{
            "name": new GameText("Rat King Crowns Reclaimed"),
            "index": 111,
            "keyQuantity": 100,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("The_Rat_King_is_one_of_the_last_Import_Items_you_buy_in_Gaming,_and_he_unlocks_the_ROYALE_sprout_mutation,_which,_when_harvested,_has_a_chance_to_reclaim_Crowns!"),
            "explanation": new GameText("The_Rat_King_is_one_of_the_last_Import_Items_you_buy_in_Gaming,_and_he_unlocks_the_ROYALE_sprout_mutation,_which,_when_harvested,_has_a_chance_to_reclaim_Crowns!"),
            "uiPosition": 75,
            "unlockLevel": 3700,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    111
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 3700
                }
            }
        }),
        new TomeListingRepoRowBase(112, <TomeListingRepoRowModel>{
            "name": new GameText("Farming Stickers Found"),
            "index": 112,
            "keyQuantity": 150,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("You_need_to_unlock_the_Sticker_Depot_from_Research_in_World_7,_and_grow_some_Megacrops_to_find_Stickers!"),
            "explanation": new GameText("You_need_to_unlock_the_Sticker_Depot_from_Research_in_World_7,_and_grow_some_Megacrops_to_find_Stickers!"),
            "uiPosition": 93,
            "unlockLevel": 4820,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    112
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 4820
                }
            }
        }),
        new TomeListingRepoRowBase(113, <TomeListingRepoRowModel>{
            "name": new GameText("Tournaments Registrations"),
            "index": 113,
            "keyQuantity": 365,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 365,
            "decimalDisplay": undefined,
            "description": new GameText("This_metric_tracks_how_many_days_you've_registered_for_a_Tournament!_It_currently_caps_at_365,_so_you_aren't_permanently_behind_if_you_miss_a_day!"),
            "explanation": new GameText("This_metric_tracks_how_many_days_you've_registered_for_a_Tournament!_It_currently_caps_at_365,_so_you_aren't_permanently_behind_if_you_miss_a_day!"),
            "uiPosition": 19,
            "unlockLevel": 1110,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    113
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 1110
                }
            }
        }),
        new TomeListingRepoRowBase(114, <TomeListingRepoRowModel>{
            "name": new GameText("Total Research Grid Upgrades"),
            "index": 114,
            "keyQuantity": 109,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 750,
            "decimalDisplay": undefined,
            "description": new GameText("Research_is_a_World_7_skill,_you_need_to_progress_past_the_Ballonfish_Map_to_unlock_it!"),
            "explanation": new GameText("Research_is_a_World_7_skill,_you_need_to_progress_past_the_Ballonfish_Map_to_unlock_it!"),
            "uiPosition": 117,
            "unlockLevel": 6635,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    114
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 6635
                }
            }
        }),
        new TomeListingRepoRowBase(115, <TomeListingRepoRowModel>{
            "name": new GameText("Total Glimbo Trades"),
            "index": 115,
            "keyQuantity": 1500,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("Glimbo_can_be_found_deep_in_World_7,_he_increases_your_Upgrade_Vault_max_LV's_in_exchange_for_valuable_items!"),
            "explanation": new GameText("Glimbo_can_be_found_deep_in_World_7,_he_increases_your_Upgrade_Vault_max_LV's_in_exchange_for_valuable_items!"),
            "uiPosition": 118,
            "unlockLevel": 6715,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    115
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 6715
                }
            }
        }),
        new TomeListingRepoRowBase(116, <TomeListingRepoRowModel>{
            "name": new GameText("Unique Sushi Created"),
            "index": 116,
            "keyQuantity": 64,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 800,
            "decimalDisplay": undefined,
            "description": new GameText("Basically,_the_highest_Tier_of_Sushi_you've_created_over_at_the_Sushi_Station_in_World_7!"),
            "explanation": new GameText("Basically,_the_highest_Tier_of_Sushi_you've_created_over_at_the_Sushi_Station_in_World_7!"),
            "uiPosition": 119,
            "unlockLevel": 6795,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    116
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 6795
                }
            }
        }),
        new TomeListingRepoRowBase(117, <TomeListingRepoRowModel>{
            "name": new GameText("Button Presses"),
            "index": 117,
            "keyQuantity": 300,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 500,
            "decimalDisplay": undefined,
            "description": new GameText("This_is_referring_to_THE_BUTTON,_found_in_the_Mantaray_map_in_World_7!_This_map_is_the_12th_map_away_from_town,_to_give_you_an_idea_of_where_this_map_is."),
            "explanation": new GameText("This_is_referring_to_THE_BUTTON,_found_in_the_Mantaray_map_in_World_7!_This_map_is_the_12th_map_away_from_town,_to_give_you_an_idea_of_where_this_map_is."),
            "uiPosition": 120,
            "unlockLevel": 6875,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    117
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 6875
                }
            }
        }),
        new TomeListingRepoRowBase(118, <TomeListingRepoRowModel>{
            "name": new GameText("Total Royal Statue LV"),
            "index": 118,
            "keyQuantity": 100,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 600,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 106,
            "unlockLevel": 5755,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    118
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 5755
                }
            }
        }),
        new TomeListingRepoRowBase(119, <TomeListingRepoRowModel>{
            "name": new GameText("Royal Guardian Outposts Built"),
            "index": 119,
            "keyQuantity": 65,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 650,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "explanation": new GameText(""),
            "uiPosition": 107,
            "unlockLevel": 5835,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    119
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 5835
                }
            }
        }),
        new TomeListingRepoRowBase(120, <TomeListingRepoRowModel>{
            "name": new GameText("Total Resource Grade"),
            "index": 120,
            "keyQuantity": 1000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 600,
            "decimalDisplay": undefined,
            "description": new GameText("Resource_Grade_refers_to_the_Royal_Guardian_resource_system,_where_you_increase_each_resource_node's_Grade_by_collecting_all_its_resources."),
            "explanation": new GameText("Resource_Grade_refers_to_the_Royal_Guardian_resource_system,_where_you_increase_each_resource_node's_Grade_by_collecting_all_its_resources."),
            "uiPosition": 108,
            "unlockLevel": 5915,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    120
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 5915
                }
            }
        }),
        new TomeListingRepoRowBase(121, <TomeListingRepoRowModel>{
            "name": new GameText("Successful Jelly Operations"),
            "index": 121,
            "keyQuantity": 72,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 800,
            "decimalDisplay": undefined,
            "description": new GameText("This_is_the_number_of_obstructions_you've_defeated_at_the_Jelly_Operator_research_game_in_World_7!"),
            "explanation": new GameText("This_is_the_number_of_obstructions_you've_defeated_at_the_Jelly_Operator_research_game_in_World_7!"),
            "uiPosition": 121,
            "unlockLevel": 6955,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    121
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 6955
                }
            }
        }),
        new TomeListingRepoRowBase(122, <TomeListingRepoRowModel>{
            "name": new GameText("Luminous Menagerie Rank"),
            "index": 122,
            "keyQuantity": 50,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 1200,
            "decimalDisplay": undefined,
            "description": new GameText("The_Luminous_Menagerie_is_a_mastery_mechanic_found_in_the_15th_map_away_from_town_in_World_7!"),
            "explanation": new GameText("The_Luminous_Menagerie_is_a_mastery_mechanic_found_in_the_15th_map_away_from_town_in_World_7!"),
            "uiPosition": 122,
            "unlockLevel": 7035,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    122
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 7035
                }
            }
        }),
        new TomeListingRepoRowBase(123, <TomeListingRepoRowModel>{
            "name": new GameText("Total Menagerie Boosts Upg LV"),
            "index": 123,
            "keyQuantity": 700,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 750,
            "decimalDisplay": undefined,
            "description": new GameText("This_is_the_total_number_of_purple_BOOSTS_upgrades_you've_bought!"),
            "explanation": new GameText("This_is_the_total_number_of_purple_BOOSTS_upgrades_you've_bought!"),
            "uiPosition": 123,
            "unlockLevel": 7115,
            "points": {
                "fact": "tome_points_rules",
                "rule": "TomePTS",
                "arguments": [
                    123
                ],
                "input": "L",
                "named": undefined,
                "page": {
                    "accountLevel": 7115
                }
            }
        })    
]
}
