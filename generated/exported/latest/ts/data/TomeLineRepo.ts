import { GameText } from '../model/gameText';
import { TomeLineModel } from '../model/tomeLineModel';

export class TomeLineBase { constructor(public index: number, public data: TomeLineModel) { } }



export const initTomeLineRepo = () => {
    return [    
        new TomeLineBase(0, <TomeLineModel>{
            "name": new GameText("Stamp Total LV"),
            "keyQuantity": 10000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 1000,
            "decimalDisplay": undefined,
            "description": new GameText("Your_Tome_Score_of_#_PTS_is_in_the_Top_$_of_all_players_in_IdleOn!_@___@_If_you_can_reach_~_PTS,_you'll_be_in_the_Top_`_of_all_players!"),
            "uiPosition": 5
        }),
        new TomeLineBase(1, <TomeLineModel>{
            "name": new GameText("Statue Total LV"),
            "keyQuantity": 2300,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 600,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 7
        }),
        new TomeLineBase(2, <TomeLineModel>{
            "name": new GameText("Cards Total LV"),
            "keyQuantity": 1344,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 1000,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 6
        }),
        new TomeLineBase(3, <TomeLineModel>{
            "name": new GameText("Total Talent Max LV (Tap for more info)"),
            "keyQuantity": 12000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 600,
            "decimalDisplay": undefined,
            "description": new GameText("For_each_talent,_the_tome_counts_the_highest_Max_LV_out_of_all_your_players."),
            "uiPosition": 2
        }),
        new TomeLineBase(4, <TomeLineModel>{
            "name": new GameText("Unique Quests Completed"),
            "keyQuantity": 323,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 500,
            "decimalDisplay": undefined,
            "description": new GameText("Doing_the_same_quest_on_multiple_players_doesn't_count_for_this."),
            "uiPosition": 9
        }),
        new TomeLineBase(5, <TomeLineModel>{
            "name": new GameText("Account LV"),
            "keyQuantity": 7000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 1500,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 0
        }),
        new TomeLineBase(6, <TomeLineModel>{
            "name": new GameText("Total Tasks Completed"),
            "keyQuantity": 470,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 470,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 10
        }),
        new TomeLineBase(7, <TomeLineModel>{
            "name": new GameText("Total Achievements Completed"),
            "keyQuantity": 266,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 850,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 8
        }),
        new TomeLineBase(8, <TomeLineModel>{
            "name": new GameText("Most Money held in Storage"),
            "keyQuantity": 25,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 500,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 12
        }),
        new TomeLineBase(9, <TomeLineModel>{
            "name": new GameText("Most Spore Caps held in Inventory at once"),
            "keyQuantity": 9,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 13
        }),
        new TomeLineBase(10, <TomeLineModel>{
            "name": new GameText("Trophies Found"),
            "keyQuantity": 22,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 700,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 15
        }),
        new TomeLineBase(11, <TomeLineModel>{
            "name": new GameText("Account Skills LV"),
            "keyQuantity": 18000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 1200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 1
        }),
        new TomeLineBase(12, <TomeLineModel>{
            "name": new GameText("Best Spiketrap Surprise round"),
            "keyQuantity": 13,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 100,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 18
        }),
        new TomeLineBase(13, <TomeLineModel>{
            "name": new GameText("Total AFK Hours claimed"),
            "keyQuantity": 2000000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 350,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 22
        }),
        new TomeLineBase(14, <TomeLineModel>{
            "name": new GameText("DPS Record on Shimmer Island"),
            "keyQuantity": 20,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 350,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 23
        }),
        new TomeLineBase(15, <TomeLineModel>{
            "name": new GameText("Star Talent Points Owned"),
            "keyQuantity": 2500,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 27
        }),
        new TomeLineBase(16, <TomeLineModel>{
            "name": new GameText("Average kills for a Crystal Spawn"),
            "keyQuantity": 30,
            "scaling": new GameText("inverseDecay"),
            "scalingId": 3,
            "totalValue": 350,
            "decimalDisplay": undefined,
            "description": new GameText("This_tracks_your_Crystal_Mob_spawn_chance!_While_this_is_capped_at_1_in_10,_you_get_BONUS_Exp_and_Drops_if_your_Crystal_Spawn_is_better!_For_example,_if_your_average_kills_is_1_in_5,_you're_getting_2x_Exp_and_Drops_from_Crystals!"),
            "uiPosition": 28
        }),
        new TomeLineBase(17, <TomeLineModel>{
            "name": new GameText("Dungeon Rank"),
            "keyQuantity": 30,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 29
        }),
        new TomeLineBase(18, <TomeLineModel>{
            "name": new GameText("Highest Drop Rate Multi"),
            "keyQuantity": 40,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 350,
            "decimalDisplay": 1,
            "description": new GameText("filler"),
            "uiPosition": 30
        }),
        new TomeLineBase(19, <TomeLineModel>{
            "name": new GameText("Constellations Completed"),
            "keyQuantity": 49,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 31
        }),
        new TomeLineBase(20, <TomeLineModel>{
            "name": new GameText("Most DMG Dealt to Gravestone in a Weekly Battle"),
            "keyQuantity": 300000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("Gravestone_appears_when_you_defeat_all_weekly_bosses._This_is_the_negative_number_shown_after."),
            "uiPosition": 101
        }),
        new TomeLineBase(21, <TomeLineModel>{
            "name": new GameText("Unique Obols Found"),
            "keyQuantity": 107,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 32
        }),
        new TomeLineBase(22, <TomeLineModel>{
            "name": new GameText("Total Bubble LV"),
            "keyQuantity": 1000000,
            "scaling": new GameText("boundedDecay"),
            "scalingId": 4,
            "totalValue": 1750,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 4
        }),
        new TomeLineBase(23, <TomeLineModel>{
            "name": new GameText("Total Vial LV"),
            "keyQuantity": 962,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 600,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 33
        }),
        new TomeLineBase(24, <TomeLineModel>{
            "name": new GameText("Total Sigil LV"),
            "keyQuantity": 120,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 500,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 34
        }),
        new TomeLineBase(25, <TomeLineModel>{
            "name": new GameText("Jackpots Hit in Arcade"),
            "keyQuantity": 4,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 80,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 26
        }),
        new TomeLineBase(26, <TomeLineModel>{
            "name": new GameText("Post Office PO Boxes Earned"),
            "keyQuantity": 20000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 35
        }),
        new TomeLineBase(27, <TomeLineModel>{
            "name": new GameText("Highest Killroy Score on a Warrior"),
            "keyQuantity": 3000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 36
        }),
        new TomeLineBase(28, <TomeLineModel>{
            "name": new GameText("Highest Killroy Score on an Archer"),
            "keyQuantity": 3000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 37
        }),
        new TomeLineBase(29, <TomeLineModel>{
            "name": new GameText("Highest Killroy Score on a Mage"),
            "keyQuantity": 3000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 38
        }),
        new TomeLineBase(30, <TomeLineModel>{
            "name": new GameText("Fastest Time to kill Chaotic Efaunt (in Seconds)"),
            "keyQuantity": 10,
            "scaling": new GameText("inverseDecay"),
            "scalingId": 3,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 42
        }),
        new TomeLineBase(31, <TomeLineModel>{
            "name": new GameText("Largest Oak Log Printer Sample"),
            "keyQuantity": 9,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 43
        }),
        new TomeLineBase(32, <TomeLineModel>{
            "name": new GameText("Largest Copper Ore Printer Sample"),
            "keyQuantity": 9,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 44
        }),
        new TomeLineBase(33, <TomeLineModel>{
            "name": new GameText("Largest Spore Cap Printer Sample"),
            "keyQuantity": 9,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 45
        }),
        new TomeLineBase(34, <TomeLineModel>{
            "name": new GameText("Largest Goldfish Printer Sample"),
            "keyQuantity": 9,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 46
        }),
        new TomeLineBase(35, <TomeLineModel>{
            "name": new GameText("Largest Fly Printer Sample"),
            "keyQuantity": 9,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 47
        }),
        new TomeLineBase(36, <TomeLineModel>{
            "name": new GameText("Best Non Duplicate Goblin Gorefest Wave"),
            "keyQuantity": 120,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("Non_Duplicate_means_you_can_only_place_1_of_each_Wizard_Type,_2_or_more_invalidates_the_attempt."),
            "uiPosition": 49
        }),
        new TomeLineBase(37, <TomeLineModel>{
            "name": new GameText("Total Best Wave in Worship"),
            "keyQuantity": 1000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 48
        }),
        new TomeLineBase(38, <TomeLineModel>{
            "name": new GameText("Total Digits of all Deathnote Kills"),
            "keyQuantity": 700,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 600,
            "decimalDisplay": undefined,
            "description": new GameText("For_example,_1,520_kills_would_be_4_digits,_and_this_is_for_all_monster_types."),
            "uiPosition": 51
        }),
        new TomeLineBase(39, <TomeLineModel>{
            "name": new GameText("Equinox Clouds Completed"),
            "keyQuantity": 31,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 750,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 56
        }),
        new TomeLineBase(40, <TomeLineModel>{
            "name": new GameText("Total Refinery Rank"),
            "keyQuantity": 120,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 450,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 53
        }),
        new TomeLineBase(41, <TomeLineModel>{
            "name": new GameText("Total Atom Upgrade LV"),
            "keyQuantity": 150,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 54
        }),
        new TomeLineBase(42, <TomeLineModel>{
            "name": new GameText("Total Construct Buildings LV"),
            "keyQuantity": 4000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 900,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 55
        }),
        new TomeLineBase(43, <TomeLineModel>{
            "name": new GameText("Most Tottoise in Storage"),
            "keyQuantity": 5,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 150,
            "decimalDisplay": undefined,
            "description": new GameText("Tottoise_is_the_11th_Shiny_Critter_unlocked_from_the_Jade_Emporium_in_World_6"),
            "uiPosition": 102
        }),
        new TomeLineBase(44, <TomeLineModel>{
            "name": new GameText("Most Greenstacks in Storage"),
            "keyQuantity": 150,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 600,
            "decimalDisplay": undefined,
            "description": new GameText("Greenstack_is_when_you_have_10,000,000_or_more_of_a_single_item_in_your_Storage_Chest."),
            "uiPosition": 57
        }),
        new TomeLineBase(45, <TomeLineModel>{
            "name": new GameText("Rift Levels Completed"),
            "keyQuantity": 49,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 500,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 65
        }),
        new TomeLineBase(46, <TomeLineModel>{
            "name": new GameText("Highest Power Mob"),
            "keyQuantity": 5,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 150,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 60
        }),
        new TomeLineBase(47, <TomeLineModel>{
            "name": new GameText("Fastest Time reaching Round 100 Arena (in Seconds)"),
            "keyQuantity": 50,
            "scaling": new GameText("inverseDecay"),
            "scalingId": 3,
            "totalValue": 180,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 61
        }),
        new TomeLineBase(48, <TomeLineModel>{
            "name": new GameText("Total Kitchen Upgrade LV"),
            "keyQuantity": 8000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 59
        }),
        new TomeLineBase(49, <TomeLineModel>{
            "name": new GameText("Total Shiny Mob LV"),
            "keyQuantity": 750,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 62
        }),
        new TomeLineBase(50, <TomeLineModel>{
            "name": new GameText("Total Cooking Meals LV"),
            "keyQuantity": 5400,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 750,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 58
        }),
        new TomeLineBase(51, <TomeLineModel>{
            "name": new GameText("Total Mob Breedability LV"),
            "keyQuantity": 500,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 63
        }),
        new TomeLineBase(52, <TomeLineModel>{
            "name": new GameText("Total Lab Chips Owned"),
            "keyQuantity": 100,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 150,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 64
        }),
        new TomeLineBase(53, <TomeLineModel>{
            "name": new GameText("Total Colosseum Score"),
            "keyQuantity": 10,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 14
        }),
        new TomeLineBase(54, <TomeLineModel>{
            "name": new GameText("Most Giants Killed in a Single Week"),
            "keyQuantity": 25,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 52
        }),
        new TomeLineBase(55, <TomeLineModel>{
            "name": new GameText("Total Onyx Statues"),
            "keyQuantity": 28,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 450,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 66
        }),
        new TomeLineBase(56, <TomeLineModel>{
            "name": new GameText("Fastest Time to Kill 200 Tremor Wurms (in Seconds)"),
            "keyQuantity": 30,
            "scaling": new GameText("inverseDecay"),
            "scalingId": 3,
            "totalValue": 150,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 77
        }),
        new TomeLineBase(57, <TomeLineModel>{
            "name": new GameText("Total Boat Upgrade LV"),
            "keyQuantity": 10000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 68
        }),
        new TomeLineBase(58, <TomeLineModel>{
            "name": new GameText("God Rank in Divinity"),
            "keyQuantity": 10,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 76
        }),
        new TomeLineBase(59, <TomeLineModel>{
            "name": new GameText("Total Gaming Plants Evolved"),
            "keyQuantity": 100000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 72
        }),
        new TomeLineBase(60, <TomeLineModel>{
            "name": new GameText("Total Artifacts Found"),
            "keyQuantity": 185,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 1000,
            "decimalDisplay": undefined,
            "description": new GameText("Rarer_versions_of_an_artifact_count_for_more,_so_an_Ancient_Form_Artifact_counts_as_+2,_Eldritch_Form_counts_as_+3,_and_so_on..."),
            "uiPosition": 67
        }),
        new TomeLineBase(61, <TomeLineModel>{
            "name": new GameText("Gold Bar Sailing Treasure Owned"),
            "keyQuantity": 14,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 69
        }),
        new TomeLineBase(62, <TomeLineModel>{
            "name": new GameText("Highest Captain LV"),
            "keyQuantity": 25,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 150,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 70
        }),
        new TomeLineBase(63, <TomeLineModel>{
            "name": new GameText("Highest Immortal Snail LV"),
            "keyQuantity": 50,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 74
        }),
        new TomeLineBase(64, <TomeLineModel>{
            "name": new GameText("Best Gold Nugget"),
            "keyQuantity": 9,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 73
        }),
        new TomeLineBase(65, <TomeLineModel>{
            "name": new GameText("Items Found"),
            "keyQuantity": 1800,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 1300,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 3
        }),
        new TomeLineBase(66, <TomeLineModel>{
            "name": new GameText("Most Gaming Bits Owned"),
            "keyQuantity": 80,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 71
        }),
        new TomeLineBase(67, <TomeLineModel>{
            "name": new GameText("Highest Crop OG"),
            "keyQuantity": 6,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 90
        }),
        new TomeLineBase(68, <TomeLineModel>{
            "name": new GameText("Total Crops Discovered"),
            "keyQuantity": 120,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 350,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 88
        }),
        new TomeLineBase(69, <TomeLineModel>{
            "name": new GameText("Total Golden Food Beanstacks"),
            "keyQuantity": 30,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("Supersized_Gold_Food_Beanstacks_count_as_2_Beanstacks!"),
            "uiPosition": 89
        }),
        new TomeLineBase(70, <TomeLineModel>{
            "name": new GameText("Total Summoning Upgrades LV"),
            "keyQuantity": 10000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 98
        }),
        new TomeLineBase(71, <TomeLineModel>{
            "name": new GameText("Total Career Summoning Wins"),
            "keyQuantity": 160,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 500,
            "decimalDisplay": undefined,
            "description": new GameText("Rack_up_those_wins!_Endless_Summoning_wins_count_for_this_too,_of_course!"),
            "uiPosition": 97
        }),
        new TomeLineBase(72, <TomeLineModel>{
            "name": new GameText("Ninja Floors Unlocked"),
            "keyQuantity": 12,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 94
        }),
        new TomeLineBase(73, <TomeLineModel>{
            "name": new GameText("Familiars Owned in Summoning"),
            "keyQuantity": 600,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 150,
            "decimalDisplay": undefined,
            "description": new GameText("Measured_in_terms_of_Grey_Slime,_so_a_Vrumbi_would_count_as_3,_Bloomy_as_12,_and_so_on."),
            "uiPosition": 99
        }),
        new TomeLineBase(74, <TomeLineModel>{
            "name": new GameText("Jade Emporium Upgrades Purchased"),
            "keyQuantity": 50,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 700,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 95
        }),
        new TomeLineBase(75, <TomeLineModel>{
            "name": new GameText("Total Minigame Highscore"),
            "keyQuantity": 450,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 100,
            "decimalDisplay": undefined,
            "description": new GameText("This_is_Choppin_game,_Mining_Cart_game,_Fishing_game,_Catching_Hoops_game,_and_Trapping_game"),
            "uiPosition": 21
        }),
        new TomeLineBase(76, <TomeLineModel>{
            "name": new GameText("Total Prayer Upgrade LV"),
            "keyQuantity": 673,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 50
        }),
        new TomeLineBase(77, <TomeLineModel>{
            "name": new GameText("Total Land Rank"),
            "keyQuantity": 5000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("Land_Ranks_are_from_the_Farming_skill,_in_World_6._Unlocked_from_the_Night_Market!"),
            "uiPosition": 91
        }),
        new TomeLineBase(78, <TomeLineModel>{
            "name": new GameText("Largest Magic Bean Trade"),
            "keyQuantity": 1000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 92
        }),
        new TomeLineBase(79, <TomeLineModel>{
            "name": new GameText("Most Balls earned from LBoFaF"),
            "keyQuantity": 1000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 150,
            "decimalDisplay": undefined,
            "description": new GameText("LBoFaF_means_Lava's_Ballpit_of_Fire_and_Fury,_the_bonus_round_in_Arcade"),
            "uiPosition": 25
        }),
        new TomeLineBase(80, <TomeLineModel>{
            "name": new GameText("Total Arcade Gold Ball Shop Upgrade LV"),
            "keyQuantity": 6800,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 1200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 24
        }),
        new TomeLineBase(81, <TomeLineModel>{
            "name": new GameText("Vault Upgrade bonus LV"),
            "keyQuantity": 1200,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 1200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 11
        }),
        new TomeLineBase(82, <TomeLineModel>{
            "name": new GameText("Total Gambit Time (in Seconds)"),
            "keyQuantity": 3600,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("Gambit_is_the_14th_Cavern_in_The_Hole."),
            "uiPosition": 86
        }),
        new TomeLineBase(83, <TomeLineModel>{
            "name": new GameText("Total Digits of all Cavern Resources"),
            "keyQuantity": 500,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 750,
            "decimalDisplay": undefined,
            "description": new GameText("For_example,_if_you_had_1273_gravel_and_422_gold_dust,_thats_7_Digits._If_you_then_got_23_quaver_notes_from_harp,_thats_another_2_digits,_making_your_total_9_Digits."),
            "uiPosition": 80
        }),
        new TomeLineBase(84, <TomeLineModel>{
            "name": new GameText("Total LV of Cavern Villagers"),
            "keyQuantity": 200,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 350,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 79
        }),
        new TomeLineBase(85, <TomeLineModel>{
            "name": new GameText("Megafeathers Earned from Orion"),
            "keyQuantity": 12,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 39
        }),
        new TomeLineBase(86, <TomeLineModel>{
            "name": new GameText("Megafish Earned from Poppy"),
            "keyQuantity": 12,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 40
        }),
        new TomeLineBase(87, <TomeLineModel>{
            "name": new GameText("Best Bravery Monument Round"),
            "keyQuantity": 50,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("Bravery_Monument_is_the_4th_Cavern_in_The_Hole._The_Hole_is_found_in_World_5."),
            "uiPosition": 83
        }),
        new TomeLineBase(88, <TomeLineModel>{
            "name": new GameText("Best Justice Monument Round"),
            "keyQuantity": 200,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("Justice_Monument_is_the_10th_Cavern_in_The_Hole._'Best_Round'_here_means_your_highest_Court_Case_reached_in_a_run."),
            "uiPosition": 84
        }),
        new TomeLineBase(89, <TomeLineModel>{
            "name": new GameText("Best Wisdom Monument Round"),
            "keyQuantity": 18,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("Wisdom_Monument_is_the_13th_Cavern_in_The_Hole."),
            "uiPosition": 85
        }),
        new TomeLineBase(90, <TomeLineModel>{
            "name": new GameText("Best Deathbringer Max Damage in Wraith Mode"),
            "keyQuantity": 10,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("Deathbringer_is_the_Blood_Berserker's_Master_Class,_given_by_Masterius_NPC_in_World_6._You_need_to_open_your_grimoire_to_register_damage."),
            "uiPosition": 103
        }),
        new TomeLineBase(91, <TomeLineModel>{
            "name": new GameText("Best Dawg Den score"),
            "keyQuantity": 7,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("The_Dawg_Den_is_the_3rd_Cavern_in_The_Hole._The_Hole_is_found_in_World_5."),
            "uiPosition": 82
        }),
        new TomeLineBase(92, <TomeLineModel>{
            "name": new GameText("Total Resource Layers Destroyed"),
            "keyQuantity": 150,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 350,
            "decimalDisplay": undefined,
            "description": new GameText("Destroying_Layers_includes_the_following_caverns..._Motherlode,_Eternal_Hive,_and_Evertree_Cavern,_with_more_added_later!"),
            "uiPosition": 81
        }),
        new TomeLineBase(93, <TomeLineModel>{
            "name": new GameText("Total Opals Found"),
            "keyQuantity": 500,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 78
        }),
        new TomeLineBase(94, <TomeLineModel>{
            "name": new GameText("Best Pure Memory Round Reached"),
            "keyQuantity": 13,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 50,
            "decimalDisplay": undefined,
            "description": new GameText("Yea_nah,_I_aint_snitchin'._This_is_a_SECRET_mode."),
            "uiPosition": 87
        }),
        new TomeLineBase(95, <TomeLineModel>{
            "name": new GameText("Spirited Valley Emperor Boss Kills"),
            "keyQuantity": 100,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("This_counts_your_current_Showdown_for_the_Emperor_boss_in_World_6,_not_the_total_amount_of_kills."),
            "uiPosition": 109
        }),
        new TomeLineBase(96, <TomeLineModel>{
            "name": new GameText("Total Summoning Boss Stone victories"),
            "keyQuantity": 28,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("This_is_the_TOTAL_wins_you_have_against_all_Summoning_Bosses_combined._These_are_the_bossfights_from_the_stones,_like_the_one_next_to_Tribal_Shaman_NPC!"),
            "uiPosition": 100
        }),
        new TomeLineBase(97, <TomeLineModel>{
            "name": new GameText("Total Coral Reef upgrades"),
            "keyQuantity": 37,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("The_Coral_Reef_is_a_feature_in_World_7_town,_unlocked_by_rescuing_Humble_Hugh's_missing_Fishies!"),
            "uiPosition": 110
        }),
        new TomeLineBase(98, <TomeLineModel>{
            "name": new GameText("Deepest Depth reached in a single Delve"),
            "keyQuantity": 100,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("This_is_for_the_Spelunking_skill,_it's_just_the_deepest_you've_gone_in_a_single_attempt."),
            "uiPosition": 113
        }),
        new TomeLineBase(99, <TomeLineModel>{
            "name": new GameText("Total Ninja Knowledge Upgrades LV"),
            "keyQuantity": 5000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 500,
            "decimalDisplay": undefined,
            "description": new GameText("Ninja_Knowledge_is_the_upgrade_tree_accessed_within_Sneaking._This_includes_mini_knowledge_upgrades,_but_you'll_unlock_those_later..."),
            "uiPosition": 96
        }),
        new TomeLineBase(100, <TomeLineModel>{
            "name": new GameText("Best Windwalker Max Damage in Tempest Mode"),
            "keyQuantity": 10,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("Windwalker_is_the_Beast_Masters's_Master_Class,_given_by_Masterius_NPC_in_World_6._You_need_to_open_your_Compass_to_register_damage."),
            "uiPosition": 104
        }),
        new TomeLineBase(101, <TomeLineModel>{
            "name": new GameText("Best Arcane Cultist Max Damage in Arcanist Mode"),
            "keyQuantity": 10,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("Arcane_Cultist_is_the_Bubonic_Conjuror's_Master_Class,_given_by_Masterius_NPC_in_World_6._You_need_to_open_your_Tesseract_to_register_damage."),
            "uiPosition": 105
        }),
        new TomeLineBase(102, <TomeLineModel>{
            "name": new GameText("Biggest Haul in a single Delve"),
            "keyQuantity": 25,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("This_is_for_the_Spelunking_skill,_it's_just_the_most_amount_of_Amber_you've_gotten_in_a_single_attempt."),
            "uiPosition": 114
        }),
        new TomeLineBase(103, <TomeLineModel>{
            "name": new GameText("Total Spelunk Shop Upgrades LV"),
            "keyQuantity": 2000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 500,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 111
        }),
        new TomeLineBase(104, <TomeLineModel>{
            "name": new GameText("Total Spelunk Discoveries made"),
            "keyQuantity": 90,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("A_Discovery_is_when_you_destroy_a_rock_for_the_first_time_in_a_cave._It's_basically_how_many_unique_'things'_you've_encountered_while_spelunking!"),
            "uiPosition": 112
        }),
        new TomeLineBase(105, <TomeLineModel>{
            "name": new GameText("Highest leveled Spelunker"),
            "keyQuantity": 200,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("In_other_words,_this_is_the_Spelunking_LV_of_the_highest_leveled_spelunker_in_your_account."),
            "uiPosition": 115
        }),
        new TomeLineBase(106, <TomeLineModel>{
            "name": new GameText("Lava Dev Streams watched"),
            "keyQuantity": 20,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("To_get_+1_Stream_Watched,_you_need_to_tune_in_at_Twitch.tv/_Lava贫Flame2_and_keep_an_eye_out_for_when_I_enable_+1_TOME_mode!_It'll_happen_multiple_times_per_stream."),
            "uiPosition": 20
        }),
        new TomeLineBase(107, <TomeLineModel>{
            "name": new GameText("Nametags Found"),
            "keyQuantity": 20,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 700,
            "decimalDisplay": undefined,
            "description": new GameText("This_only_counts_the_amount_of_unique_nametags_you_found..._but_don't_throw_away_your_duplicate_nametags!_You'll_need_them_for_The_Gallery_in_World_7!"),
            "uiPosition": 16
        }),
        new TomeLineBase(108, <TomeLineModel>{
            "name": new GameText("Megaflesh Earned from Bubba"),
            "keyQuantity": 12,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 41
        }),
        new TomeLineBase(109, <TomeLineModel>{
            "name": new GameText("Premium Hats Found"),
            "keyQuantity": 75,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 700,
            "decimalDisplay": undefined,
            "description": new GameText("This_metric_is_based_on_the_total_hats_you've_deposited_to_the_Hat_Rack_in_World_3!"),
            "uiPosition": 17
        }),
        new TomeLineBase(110, <TomeLineModel>{
            "name": new GameText("Minehead Opponents Defeated"),
            "keyQuantity": 40,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 600,
            "decimalDisplay": undefined,
            "description": new GameText("Haven't_heard_of_Mr_Minehead's_Depth_Charge_game_yet?_It's_great,_you'll_find_it_deep_in_World_7!"),
            "uiPosition": 116
        }),
        new TomeLineBase(111, <TomeLineModel>{
            "name": new GameText("Rat King Crowns Reclaimed"),
            "keyQuantity": 100,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("The_Rat_King_is_one_of_the_last_Import_Items_you_buy_in_Gaming,_and_he_unlocks_the_ROYALE_sprout_mutation,_which,_when_harvested,_has_a_chance_to_reclaim_Crowns!"),
            "uiPosition": 75
        }),
        new TomeLineBase(112, <TomeLineModel>{
            "name": new GameText("Farming Stickers Found"),
            "keyQuantity": 150,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("You_need_to_unlock_the_Sticker_Depot_from_Research_in_World_7,_and_grow_some_Megacrops_to_find_Stickers!"),
            "uiPosition": 93
        }),
        new TomeLineBase(113, <TomeLineModel>{
            "name": new GameText("Tournaments Registrations"),
            "keyQuantity": 365,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 365,
            "decimalDisplay": undefined,
            "description": new GameText("This_metric_tracks_how_many_days_you've_registered_for_a_Tournament!_It_currently_caps_at_365,_so_you_aren't_permanently_behind_if_you_miss_a_day!"),
            "uiPosition": 19
        }),
        new TomeLineBase(114, <TomeLineModel>{
            "name": new GameText("Total Research Grid Upgrades"),
            "keyQuantity": 109,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 750,
            "decimalDisplay": undefined,
            "description": new GameText("Research_is_a_World_7_skill,_you_need_to_progress_past_the_Ballonfish_Map_to_unlock_it!"),
            "uiPosition": 117
        }),
        new TomeLineBase(115, <TomeLineModel>{
            "name": new GameText("Total Glimbo Trades"),
            "keyQuantity": 1500,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("Glimbo_can_be_found_deep_in_World_7,_he_increases_your_Upgrade_Vault_max_LV's_in_exchange_for_valuable_items!"),
            "uiPosition": 118
        }),
        new TomeLineBase(116, <TomeLineModel>{
            "name": new GameText("Unique Sushi Created"),
            "keyQuantity": 64,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 800,
            "decimalDisplay": undefined,
            "description": new GameText("Basically,_the_highest_Tier_of_Sushi_you've_created_over_at_the_Sushi_Station_in_World_7!"),
            "uiPosition": 119
        }),
        new TomeLineBase(117, <TomeLineModel>{
            "name": new GameText("Button Presses"),
            "keyQuantity": 300,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 500,
            "decimalDisplay": undefined,
            "description": new GameText("This_is_referring_to_THE_BUTTON,_found_in_the_Mantaray_map_in_World_7!_This_map_is_the_12th_map_away_from_town,_to_give_you_an_idea_of_where_this_map_is."),
            "uiPosition": 120
        }),
        new TomeLineBase(118, <TomeLineModel>{
            "name": new GameText("Total Royal Statue LV"),
            "keyQuantity": 100,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 600,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 106
        }),
        new TomeLineBase(119, <TomeLineModel>{
            "name": new GameText("Royal Guardian Outposts Built"),
            "keyQuantity": 65,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 650,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 107
        }),
        new TomeLineBase(120, <TomeLineModel>{
            "name": new GameText("Total Resource Grade"),
            "keyQuantity": 1000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 600,
            "decimalDisplay": undefined,
            "description": new GameText("Resource_Grade_refers_to_the_Royal_Guardian_resource_system,_where_you_increase_each_resource_node's_Grade_by_collecting_all_its_resources."),
            "uiPosition": 108
        }),
        new TomeLineBase(121, <TomeLineModel>{
            "name": new GameText("Successful Jelly Operations"),
            "keyQuantity": 72,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 800,
            "decimalDisplay": undefined,
            "description": new GameText("This_is_the_number_of_obstructions_you've_defeated_at_the_Jelly_Operator_research_game_in_World_7!"),
            "uiPosition": 121
        })    
]
}
