import { GameText } from '../model/gameText';
import { TomeModel } from '../model/tomeModel';

export class TomeBase { constructor(public index: number, public data: TomeModel) { } }



export const initTomeRepo = () => {
    return [    
        new TomeBase(0, <TomeModel>{
            "name": new GameText("Stamp Total LV"),
            "keyQuantity": 10000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 1000,
            "decimalDisplay": undefined,
            "description": new GameText("Your_Tome_Score_of_#_PTS_is_in_the_Top_$_of_all_players_in_IdleOn!_@___@_If_you_can_reach_~_PTS,_you'll_be_in_the_Top_`_of_all_players!"),
            "uiPosition": 5
        }),
        new TomeBase(1, <TomeModel>{
            "name": new GameText("Statue Total LV"),
            "keyQuantity": 2300,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 600,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 7
        }),
        new TomeBase(2, <TomeModel>{
            "name": new GameText("Cards Total LV"),
            "keyQuantity": 1344,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 1000,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 6
        }),
        new TomeBase(3, <TomeModel>{
            "name": new GameText("Total Talent Max LV (Tap for more info)"),
            "keyQuantity": 12000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 600,
            "decimalDisplay": undefined,
            "description": new GameText("For_each_talent,_the_tome_counts_the_highest_Max_LV_out_of_all_your_players."),
            "uiPosition": 2
        }),
        new TomeBase(4, <TomeModel>{
            "name": new GameText("Unique Quests Completed"),
            "keyQuantity": 323,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 500,
            "decimalDisplay": undefined,
            "description": new GameText("Doing_the_same_quest_on_multiple_players_doesn't_count_for_this."),
            "uiPosition": 9
        }),
        new TomeBase(5, <TomeModel>{
            "name": new GameText("Account LV"),
            "keyQuantity": 7000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 1500,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 0
        }),
        new TomeBase(6, <TomeModel>{
            "name": new GameText("Total Tasks Completed"),
            "keyQuantity": 470,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 470,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 10
        }),
        new TomeBase(7, <TomeModel>{
            "name": new GameText("Total Achievements Completed"),
            "keyQuantity": 266,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 850,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 8
        }),
        new TomeBase(8, <TomeModel>{
            "name": new GameText("Most Money held in Storage"),
            "keyQuantity": 25,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 500,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 12
        }),
        new TomeBase(9, <TomeModel>{
            "name": new GameText("Most Spore Caps held in Inventory at once"),
            "keyQuantity": 9,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 13
        }),
        new TomeBase(10, <TomeModel>{
            "name": new GameText("Trophies Found"),
            "keyQuantity": 22,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 700,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 15
        }),
        new TomeBase(11, <TomeModel>{
            "name": new GameText("Account Skills LV"),
            "keyQuantity": 18000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 1200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 1
        }),
        new TomeBase(12, <TomeModel>{
            "name": new GameText("Best Spiketrap Surprise round"),
            "keyQuantity": 13,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 100,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 18
        }),
        new TomeBase(13, <TomeModel>{
            "name": new GameText("Total AFK Hours claimed"),
            "keyQuantity": 2000000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 350,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 22
        }),
        new TomeBase(14, <TomeModel>{
            "name": new GameText("DPS Record on Shimmer Island"),
            "keyQuantity": 20,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 350,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 23
        }),
        new TomeBase(15, <TomeModel>{
            "name": new GameText("Star Talent Points Owned"),
            "keyQuantity": 2500,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 27
        }),
        new TomeBase(16, <TomeModel>{
            "name": new GameText("Average kills for a Crystal Spawn"),
            "keyQuantity": 30,
            "scaling": new GameText("inverseDecay"),
            "scalingId": 3,
            "totalValue": 350,
            "decimalDisplay": undefined,
            "description": new GameText("This_tracks_your_Crystal_Mob_spawn_chance!_While_this_is_capped_at_1_in_10,_you_get_BONUS_Exp_and_Drops_if_your_Crystal_Spawn_is_better!_For_example,_if_your_average_kills_is_1_in_5,_you're_getting_2x_Exp_and_Drops_from_Crystals!"),
            "uiPosition": 28
        }),
        new TomeBase(17, <TomeModel>{
            "name": new GameText("Dungeon Rank"),
            "keyQuantity": 30,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 29
        }),
        new TomeBase(18, <TomeModel>{
            "name": new GameText("Highest Drop Rate Multi"),
            "keyQuantity": 40,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 350,
            "decimalDisplay": 1,
            "description": new GameText("filler"),
            "uiPosition": 30
        }),
        new TomeBase(19, <TomeModel>{
            "name": new GameText("Constellations Completed"),
            "keyQuantity": 49,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 31
        }),
        new TomeBase(20, <TomeModel>{
            "name": new GameText("Most DMG Dealt to Gravestone in a Weekly Battle"),
            "keyQuantity": 300000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("Gravestone_appears_when_you_defeat_all_weekly_bosses._This_is_the_negative_number_shown_after."),
            "uiPosition": 101
        }),
        new TomeBase(21, <TomeModel>{
            "name": new GameText("Unique Obols Found"),
            "keyQuantity": 107,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 32
        }),
        new TomeBase(22, <TomeModel>{
            "name": new GameText("Total Bubble LV"),
            "keyQuantity": 1000000,
            "scaling": new GameText("boundedDecay"),
            "scalingId": 4,
            "totalValue": 1750,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 4
        }),
        new TomeBase(23, <TomeModel>{
            "name": new GameText("Total Vial LV"),
            "keyQuantity": 962,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 600,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 33
        }),
        new TomeBase(24, <TomeModel>{
            "name": new GameText("Total Sigil LV"),
            "keyQuantity": 120,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 500,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 34
        }),
        new TomeBase(25, <TomeModel>{
            "name": new GameText("Jackpots Hit in Arcade"),
            "keyQuantity": 4,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 80,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 26
        }),
        new TomeBase(26, <TomeModel>{
            "name": new GameText("Post Office PO Boxes Earned"),
            "keyQuantity": 20000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 35
        }),
        new TomeBase(27, <TomeModel>{
            "name": new GameText("Highest Killroy Score on a Warrior"),
            "keyQuantity": 3000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 36
        }),
        new TomeBase(28, <TomeModel>{
            "name": new GameText("Highest Killroy Score on an Archer"),
            "keyQuantity": 3000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 37
        }),
        new TomeBase(29, <TomeModel>{
            "name": new GameText("Highest Killroy Score on a Mage"),
            "keyQuantity": 3000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 38
        }),
        new TomeBase(30, <TomeModel>{
            "name": new GameText("Fastest Time to kill Chaotic Efaunt (in Seconds)"),
            "keyQuantity": 10,
            "scaling": new GameText("inverseDecay"),
            "scalingId": 3,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 42
        }),
        new TomeBase(31, <TomeModel>{
            "name": new GameText("Largest Oak Log Printer Sample"),
            "keyQuantity": 9,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 43
        }),
        new TomeBase(32, <TomeModel>{
            "name": new GameText("Largest Copper Ore Printer Sample"),
            "keyQuantity": 9,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 44
        }),
        new TomeBase(33, <TomeModel>{
            "name": new GameText("Largest Spore Cap Printer Sample"),
            "keyQuantity": 9,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 45
        }),
        new TomeBase(34, <TomeModel>{
            "name": new GameText("Largest Goldfish Printer Sample"),
            "keyQuantity": 9,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 46
        }),
        new TomeBase(35, <TomeModel>{
            "name": new GameText("Largest Fly Printer Sample"),
            "keyQuantity": 9,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 47
        }),
        new TomeBase(36, <TomeModel>{
            "name": new GameText("Best Non Duplicate Goblin Gorefest Wave"),
            "keyQuantity": 120,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("Non_Duplicate_means_you_can_only_place_1_of_each_Wizard_Type,_2_or_more_invalidates_the_attempt."),
            "uiPosition": 49
        }),
        new TomeBase(37, <TomeModel>{
            "name": new GameText("Total Best Wave in Worship"),
            "keyQuantity": 1000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 48
        }),
        new TomeBase(38, <TomeModel>{
            "name": new GameText("Total Digits of all Deathnote Kills"),
            "keyQuantity": 700,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 600,
            "decimalDisplay": undefined,
            "description": new GameText("For_example,_1,520_kills_would_be_4_digits,_and_this_is_for_all_monster_types."),
            "uiPosition": 51
        }),
        new TomeBase(39, <TomeModel>{
            "name": new GameText("Equinox Clouds Completed"),
            "keyQuantity": 31,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 750,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 56
        }),
        new TomeBase(40, <TomeModel>{
            "name": new GameText("Total Refinery Rank"),
            "keyQuantity": 120,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 450,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 53
        }),
        new TomeBase(41, <TomeModel>{
            "name": new GameText("Total Atom Upgrade LV"),
            "keyQuantity": 150,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 54
        }),
        new TomeBase(42, <TomeModel>{
            "name": new GameText("Total Construct Buildings LV"),
            "keyQuantity": 4000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 900,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 55
        }),
        new TomeBase(43, <TomeModel>{
            "name": new GameText("Most Tottoise in Storage"),
            "keyQuantity": 5,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 150,
            "decimalDisplay": undefined,
            "description": new GameText("Tottoise_is_the_11th_Shiny_Critter_unlocked_from_the_Jade_Emporium_in_World_6"),
            "uiPosition": 102
        }),
        new TomeBase(44, <TomeModel>{
            "name": new GameText("Most Greenstacks in Storage"),
            "keyQuantity": 150,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 600,
            "decimalDisplay": undefined,
            "description": new GameText("Greenstack_is_when_you_have_10,000,000_or_more_of_a_single_item_in_your_Storage_Chest."),
            "uiPosition": 57
        }),
        new TomeBase(45, <TomeModel>{
            "name": new GameText("Rift Levels Completed"),
            "keyQuantity": 49,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 500,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 65
        }),
        new TomeBase(46, <TomeModel>{
            "name": new GameText("Highest Power Mob"),
            "keyQuantity": 5,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 150,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 60
        }),
        new TomeBase(47, <TomeModel>{
            "name": new GameText("Fastest Time reaching Round 100 Arena (in Seconds)"),
            "keyQuantity": 50,
            "scaling": new GameText("inverseDecay"),
            "scalingId": 3,
            "totalValue": 180,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 61
        }),
        new TomeBase(48, <TomeModel>{
            "name": new GameText("Total Kitchen Upgrade LV"),
            "keyQuantity": 8000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 59
        }),
        new TomeBase(49, <TomeModel>{
            "name": new GameText("Total Shiny Mob LV"),
            "keyQuantity": 750,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 62
        }),
        new TomeBase(50, <TomeModel>{
            "name": new GameText("Total Cooking Meals LV"),
            "keyQuantity": 5400,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 750,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 58
        }),
        new TomeBase(51, <TomeModel>{
            "name": new GameText("Total Mob Breedability LV"),
            "keyQuantity": 500,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 63
        }),
        new TomeBase(52, <TomeModel>{
            "name": new GameText("Total Lab Chips Owned"),
            "keyQuantity": 100,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 150,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 64
        }),
        new TomeBase(53, <TomeModel>{
            "name": new GameText("Total Colosseum Score"),
            "keyQuantity": 10,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 14
        }),
        new TomeBase(54, <TomeModel>{
            "name": new GameText("Most Giants Killed in a Single Week"),
            "keyQuantity": 25,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 52
        }),
        new TomeBase(55, <TomeModel>{
            "name": new GameText("Total Onyx Statues"),
            "keyQuantity": 28,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 450,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 66
        }),
        new TomeBase(56, <TomeModel>{
            "name": new GameText("Fastest Time to Kill 200 Tremor Wurms (in Seconds)"),
            "keyQuantity": 30,
            "scaling": new GameText("inverseDecay"),
            "scalingId": 3,
            "totalValue": 150,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 77
        }),
        new TomeBase(57, <TomeModel>{
            "name": new GameText("Total Boat Upgrade LV"),
            "keyQuantity": 10000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 68
        }),
        new TomeBase(58, <TomeModel>{
            "name": new GameText("God Rank in Divinity"),
            "keyQuantity": 10,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 76
        }),
        new TomeBase(59, <TomeModel>{
            "name": new GameText("Total Gaming Plants Evolved"),
            "keyQuantity": 100000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 72
        }),
        new TomeBase(60, <TomeModel>{
            "name": new GameText("Total Artifacts Found"),
            "keyQuantity": 185,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 1000,
            "decimalDisplay": undefined,
            "description": new GameText("Rarer_versions_of_an_artifact_count_for_more,_so_an_Ancient_Form_Artifact_counts_as_+2,_Eldritch_Form_counts_as_+3,_and_so_on..."),
            "uiPosition": 67
        }),
        new TomeBase(61, <TomeModel>{
            "name": new GameText("Gold Bar Sailing Treasure Owned"),
            "keyQuantity": 14,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 69
        }),
        new TomeBase(62, <TomeModel>{
            "name": new GameText("Highest Captain LV"),
            "keyQuantity": 25,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 150,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 70
        }),
        new TomeBase(63, <TomeModel>{
            "name": new GameText("Highest Immortal Snail LV"),
            "keyQuantity": 50,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 74
        }),
        new TomeBase(64, <TomeModel>{
            "name": new GameText("Best Gold Nugget"),
            "keyQuantity": 9,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 73
        }),
        new TomeBase(65, <TomeModel>{
            "name": new GameText("Items Found"),
            "keyQuantity": 1800,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 1300,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 3
        }),
        new TomeBase(66, <TomeModel>{
            "name": new GameText("Most Gaming Bits Owned"),
            "keyQuantity": 80,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 71
        }),
        new TomeBase(67, <TomeModel>{
            "name": new GameText("Highest Crop OG"),
            "keyQuantity": 6,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 90
        }),
        new TomeBase(68, <TomeModel>{
            "name": new GameText("Total Crops Discovered"),
            "keyQuantity": 120,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 350,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 88
        }),
        new TomeBase(69, <TomeModel>{
            "name": new GameText("Total Golden Food Beanstacks"),
            "keyQuantity": 30,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("Supersized_Gold_Food_Beanstacks_count_as_2_Beanstacks!"),
            "uiPosition": 89
        }),
        new TomeBase(70, <TomeModel>{
            "name": new GameText("Total Summoning Upgrades LV"),
            "keyQuantity": 10000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 98
        }),
        new TomeBase(71, <TomeModel>{
            "name": new GameText("Total Career Summoning Wins"),
            "keyQuantity": 160,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 500,
            "decimalDisplay": undefined,
            "description": new GameText("Rack_up_those_wins!_Endless_Summoning_wins_count_for_this_too,_of_course!"),
            "uiPosition": 97
        }),
        new TomeBase(72, <TomeModel>{
            "name": new GameText("Ninja Floors Unlocked"),
            "keyQuantity": 12,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 94
        }),
        new TomeBase(73, <TomeModel>{
            "name": new GameText("Familiars Owned in Summoning"),
            "keyQuantity": 600,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 150,
            "decimalDisplay": undefined,
            "description": new GameText("Measured_in_terms_of_Grey_Slime,_so_a_Vrumbi_would_count_as_3,_Bloomy_as_12,_and_so_on."),
            "uiPosition": 99
        }),
        new TomeBase(74, <TomeModel>{
            "name": new GameText("Jade Emporium Upgrades Purchased"),
            "keyQuantity": 50,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 700,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 95
        }),
        new TomeBase(75, <TomeModel>{
            "name": new GameText("Total Minigame Highscore"),
            "keyQuantity": 450,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 100,
            "decimalDisplay": undefined,
            "description": new GameText("This_is_Choppin_game,_Mining_Cart_game,_Fishing_game,_Catching_Hoops_game,_and_Trapping_game"),
            "uiPosition": 21
        }),
        new TomeBase(76, <TomeModel>{
            "name": new GameText("Total Prayer Upgrade LV"),
            "keyQuantity": 673,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 50
        }),
        new TomeBase(77, <TomeModel>{
            "name": new GameText("Total Land Rank"),
            "keyQuantity": 5000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("Land_Ranks_are_from_the_Farming_skill,_in_World_6._Unlocked_from_the_Night_Market!"),
            "uiPosition": 91
        }),
        new TomeBase(78, <TomeModel>{
            "name": new GameText("Largest Magic Bean Trade"),
            "keyQuantity": 1000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 92
        }),
        new TomeBase(79, <TomeModel>{
            "name": new GameText("Most Balls earned from LBoFaF"),
            "keyQuantity": 1000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 150,
            "decimalDisplay": undefined,
            "description": new GameText("LBoFaF_means_Lava's_Ballpit_of_Fire_and_Fury,_the_bonus_round_in_Arcade"),
            "uiPosition": 25
        }),
        new TomeBase(80, <TomeModel>{
            "name": new GameText("Total Arcade Gold Ball Shop Upgrade LV"),
            "keyQuantity": 6800,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 1200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 24
        }),
        new TomeBase(81, <TomeModel>{
            "name": new GameText("Vault Upgrade bonus LV"),
            "keyQuantity": 1200,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 1200,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 11
        }),
        new TomeBase(82, <TomeModel>{
            "name": new GameText("Total Gambit Time (in Seconds)"),
            "keyQuantity": 3600,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("Gambit_is_the_14th_Cavern_in_The_Hole."),
            "uiPosition": 86
        }),
        new TomeBase(83, <TomeModel>{
            "name": new GameText("Total Digits of all Cavern Resources"),
            "keyQuantity": 500,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 750,
            "decimalDisplay": undefined,
            "description": new GameText("For_example,_if_you_had_1273_gravel_and_422_gold_dust,_thats_7_Digits._If_you_then_got_23_quaver_notes_from_harp,_thats_another_2_digits,_making_your_total_9_Digits."),
            "uiPosition": 80
        }),
        new TomeBase(84, <TomeModel>{
            "name": new GameText("Total LV of Cavern Villagers"),
            "keyQuantity": 200,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 350,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 79
        }),
        new TomeBase(85, <TomeModel>{
            "name": new GameText("Megafeathers Earned from Orion"),
            "keyQuantity": 12,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 39
        }),
        new TomeBase(86, <TomeModel>{
            "name": new GameText("Megafish Earned from Poppy"),
            "keyQuantity": 12,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 40
        }),
        new TomeBase(87, <TomeModel>{
            "name": new GameText("Best Bravery Monument Round"),
            "keyQuantity": 50,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("Bravery_Monument_is_the_4th_Cavern_in_The_Hole._The_Hole_is_found_in_World_5."),
            "uiPosition": 83
        }),
        new TomeBase(88, <TomeModel>{
            "name": new GameText("Best Justice Monument Round"),
            "keyQuantity": 200,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("Justice_Monument_is_the_10th_Cavern_in_The_Hole._'Best_Round'_here_means_your_highest_Court_Case_reached_in_a_run."),
            "uiPosition": 84
        }),
        new TomeBase(89, <TomeModel>{
            "name": new GameText("Best Wisdom Monument Round"),
            "keyQuantity": 18,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("Wisdom_Monument_is_the_13th_Cavern_in_The_Hole."),
            "uiPosition": 85
        }),
        new TomeBase(90, <TomeModel>{
            "name": new GameText("Best Deathbringer Max Damage in Wraith Mode"),
            "keyQuantity": 10,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("Deathbringer_is_the_Blood_Berserker's_Master_Class,_given_by_Masterius_NPC_in_World_6._You_need_to_open_your_grimoire_to_register_damage."),
            "uiPosition": 103
        }),
        new TomeBase(91, <TomeModel>{
            "name": new GameText("Best Dawg Den score"),
            "keyQuantity": 7,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("The_Dawg_Den_is_the_3rd_Cavern_in_The_Hole._The_Hole_is_found_in_World_5."),
            "uiPosition": 82
        }),
        new TomeBase(92, <TomeModel>{
            "name": new GameText("Total Resource Layers Destroyed"),
            "keyQuantity": 150,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 350,
            "decimalDisplay": undefined,
            "description": new GameText("Destroying_Layers_includes_the_following_caverns..._Motherlode,_Eternal_Hive,_and_Evertree_Cavern,_with_more_added_later!"),
            "uiPosition": 81
        }),
        new TomeBase(93, <TomeModel>{
            "name": new GameText("Total Opals Found"),
            "keyQuantity": 500,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 78
        }),
        new TomeBase(94, <TomeModel>{
            "name": new GameText("Best Pure Memory Round Reached"),
            "keyQuantity": 13,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 50,
            "decimalDisplay": undefined,
            "description": new GameText("Yea_nah,_I_aint_snitchin'._This_is_a_SECRET_mode."),
            "uiPosition": 87
        }),
        new TomeBase(95, <TomeModel>{
            "name": new GameText("Spirited Valley Emperor Boss Kills"),
            "keyQuantity": 100,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("This_counts_your_current_Showdown_for_the_Emperor_boss_in_World_6,_not_the_total_amount_of_kills."),
            "uiPosition": 109
        }),
        new TomeBase(96, <TomeModel>{
            "name": new GameText("Total Summoning Boss Stone victories"),
            "keyQuantity": 28,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("This_is_the_TOTAL_wins_you_have_against_all_Summoning_Bosses_combined._These_are_the_bossfights_from_the_stones,_like_the_one_next_to_Tribal_Shaman_NPC!"),
            "uiPosition": 100
        }),
        new TomeBase(97, <TomeModel>{
            "name": new GameText("Total Coral Reef upgrades"),
            "keyQuantity": 37,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("The_Coral_Reef_is_a_feature_in_World_7_town,_unlocked_by_rescuing_Humble_Hugh's_missing_Fishies!"),
            "uiPosition": 110
        }),
        new TomeBase(98, <TomeModel>{
            "name": new GameText("Deepest Depth reached in a single Delve"),
            "keyQuantity": 100,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("This_is_for_the_Spelunking_skill,_it's_just_the_deepest_you've_gone_in_a_single_attempt."),
            "uiPosition": 113
        }),
        new TomeBase(99, <TomeModel>{
            "name": new GameText("Total Ninja Knowledge Upgrades LV"),
            "keyQuantity": 5000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 500,
            "decimalDisplay": undefined,
            "description": new GameText("Ninja_Knowledge_is_the_upgrade_tree_accessed_within_Sneaking._This_includes_mini_knowledge_upgrades,_but_you'll_unlock_those_later..."),
            "uiPosition": 96
        }),
        new TomeBase(100, <TomeModel>{
            "name": new GameText("Best Windwalker Max Damage in Tempest Mode"),
            "keyQuantity": 10,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("Windwalker_is_the_Beast_Masters's_Master_Class,_given_by_Masterius_NPC_in_World_6._You_need_to_open_your_Compass_to_register_damage."),
            "uiPosition": 104
        }),
        new TomeBase(101, <TomeModel>{
            "name": new GameText("Best Arcane Cultist Max Damage in Arcanist Mode"),
            "keyQuantity": 10,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("Arcane_Cultist_is_the_Bubonic_Conjuror's_Master_Class,_given_by_Masterius_NPC_in_World_6._You_need_to_open_your_Tesseract_to_register_damage."),
            "uiPosition": 105
        }),
        new TomeBase(102, <TomeModel>{
            "name": new GameText("Biggest Haul in a single Delve"),
            "keyQuantity": 25,
            "scaling": new GameText("decayLog"),
            "scalingId": 1,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("This_is_for_the_Spelunking_skill,_it's_just_the_most_amount_of_Amber_you've_gotten_in_a_single_attempt."),
            "uiPosition": 114
        }),
        new TomeBase(103, <TomeModel>{
            "name": new GameText("Total Spelunk Shop Upgrades LV"),
            "keyQuantity": 2000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 500,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 111
        }),
        new TomeBase(104, <TomeModel>{
            "name": new GameText("Total Spelunk Discoveries made"),
            "keyQuantity": 90,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("A_Discovery_is_when_you_destroy_a_rock_for_the_first_time_in_a_cave._It's_basically_how_many_unique_'things'_you've_encountered_while_spelunking!"),
            "uiPosition": 112
        }),
        new TomeBase(105, <TomeModel>{
            "name": new GameText("Highest leveled Spelunker"),
            "keyQuantity": 200,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": new GameText("In_other_words,_this_is_the_Spelunking_LV_of_the_highest_leveled_spelunker_in_your_account."),
            "uiPosition": 115
        }),
        new TomeBase(106, <TomeModel>{
            "name": new GameText("Lava Dev Streams watched"),
            "keyQuantity": 20,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("To_get_+1_Stream_Watched,_you_need_to_tune_in_at_Twitch.tv/_Lava贫Flame2_and_keep_an_eye_out_for_when_I_enable_+1_TOME_mode!_It'll_happen_multiple_times_per_stream."),
            "uiPosition": 20
        }),
        new TomeBase(107, <TomeModel>{
            "name": new GameText("Nametags Found"),
            "keyQuantity": 20,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 700,
            "decimalDisplay": undefined,
            "description": new GameText("This_only_counts_the_amount_of_unique_nametags_you_found..._but_don't_throw_away_your_duplicate_nametags!_You'll_need_them_for_The_Gallery_in_World_7!"),
            "uiPosition": 16
        }),
        new TomeBase(108, <TomeModel>{
            "name": new GameText("Megaflesh Earned from Bubba"),
            "keyQuantity": 12,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 41
        }),
        new TomeBase(109, <TomeModel>{
            "name": new GameText("Premium Hats Found"),
            "keyQuantity": 75,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 700,
            "decimalDisplay": undefined,
            "description": new GameText("This_metric_is_based_on_the_total_hats_you've_deposited_to_the_Hat_Rack_in_World_3!"),
            "uiPosition": 17
        }),
        new TomeBase(110, <TomeModel>{
            "name": new GameText("Minehead Opponents Defeated"),
            "keyQuantity": 40,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 600,
            "decimalDisplay": undefined,
            "description": new GameText("Haven't_heard_of_Mr_Minehead's_Depth_Charge_game_yet?_It's_great,_you'll_find_it_deep_in_World_7!"),
            "uiPosition": 116
        }),
        new TomeBase(111, <TomeModel>{
            "name": new GameText("Rat King Crowns Reclaimed"),
            "keyQuantity": 100,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("The_Rat_King_is_one_of_the_last_Import_Items_you_buy_in_Gaming,_and_he_unlocks_the_ROYALE_sprout_mutation,_which,_when_harvested,_has_a_chance_to_reclaim_Crowns!"),
            "uiPosition": 75
        }),
        new TomeBase(112, <TomeModel>{
            "name": new GameText("Farming Stickers Found"),
            "keyQuantity": 150,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": new GameText("You_need_to_unlock_the_Sticker_Depot_from_Research_in_World_7,_and_grow_some_Megacrops_to_find_Stickers!"),
            "uiPosition": 93
        }),
        new TomeBase(113, <TomeModel>{
            "name": new GameText("Tournaments Registrations"),
            "keyQuantity": 365,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 365,
            "decimalDisplay": undefined,
            "description": new GameText("This_metric_tracks_how_many_days_you've_registered_for_a_Tournament!_It_currently_caps_at_365,_so_you_aren't_permanently_behind_if_you_miss_a_day!"),
            "uiPosition": 19
        }),
        new TomeBase(114, <TomeModel>{
            "name": new GameText("Total Research Grid Upgrades"),
            "keyQuantity": 109,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 750,
            "decimalDisplay": undefined,
            "description": new GameText("Research_is_a_World_7_skill,_you_need_to_progress_past_the_Ballonfish_Map_to_unlock_it!"),
            "uiPosition": 117
        }),
        new TomeBase(115, <TomeModel>{
            "name": new GameText("Total Glimbo Trades"),
            "keyQuantity": 1500,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": new GameText("Glimbo_can_be_found_deep_in_World_7,_he_increases_your_Upgrade_Vault_max_LV's_in_exchange_for_valuable_items!"),
            "uiPosition": 118
        }),
        new TomeBase(116, <TomeModel>{
            "name": new GameText("Unique Sushi Created"),
            "keyQuantity": 64,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 800,
            "decimalDisplay": undefined,
            "description": new GameText("Basically,_the_highest_Tier_of_Sushi_you've_created_over_at_the_Sushi_Station_in_World_7!"),
            "uiPosition": 119
        }),
        new TomeBase(117, <TomeModel>{
            "name": new GameText("Button Presses"),
            "keyQuantity": 300,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 500,
            "decimalDisplay": undefined,
            "description": new GameText("This_is_referring_to_THE_BUTTON,_found_in_the_Mantaray_map_in_World_7!_This_map_is_the_12th_map_away_from_town,_to_give_you_an_idea_of_where_this_map_is."),
            "uiPosition": 120
        }),
        new TomeBase(118, <TomeModel>{
            "name": new GameText("Total Royal Statue LV"),
            "keyQuantity": 100,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 600,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 106
        }),
        new TomeBase(119, <TomeModel>{
            "name": new GameText("Royal Guardian Outposts Built"),
            "keyQuantity": 65,
            "scaling": new GameText("linearToMax"),
            "scalingId": 2,
            "totalValue": 650,
            "decimalDisplay": undefined,
            "description": new GameText("filler"),
            "uiPosition": 107
        }),
        new TomeBase(120, <TomeModel>{
            "name": new GameText("Total Resource Grade"),
            "keyQuantity": 1000,
            "scaling": new GameText("decay"),
            "scalingId": 0,
            "totalValue": 600,
            "decimalDisplay": undefined,
            "description": new GameText("Resource_Grade_refers_to_the_Royal_Guardian_resource_system,_where_you_increase_each_resource_node's_Grade_by_collecting_all_its_resources."),
            "uiPosition": 108
        }),
        new TomeBase(121, <TomeModel>{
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
