import { GameText } from '../model/gameText';
import { PetModel } from '../model/petModel';
import { ShinyBonusModel } from '../model/shinyBonusModel';

export class PetBase { constructor(public index: number, public data: PetModel) { } }



export const initPetRepo = () => {
    return [    
        new PetBase(0, <PetModel>{
            "petId": "mushG",
            "unlockOrder": 1,
            "geneIndex": 0,
            "shinyBonus": {
                "index": 16,
                "description": new GameText("+{%_Faster_Shiny_Mob_Lv_Up_Rate"),
                "perLevel": 3
            },
            "world": 0,
            "displayName": new GameText("Green Mushroom")
        }),
        new PetBase(1, <PetModel>{
            "petId": "Pet0",
            "unlockOrder": 2,
            "geneIndex": 2,
            "shinyBonus": {
                "index": 3,
                "description": new GameText("+{_Infinite_Star_Signs"),
                "perLevel": 2
            },
            "world": 0,
            "displayName": new GameText("Squirrel")
        }),
        new PetBase(2, <PetModel>{
            "petId": "frogG",
            "unlockOrder": 3,
            "geneIndex": 7,
            "shinyBonus": {
                "index": 5,
                "description": new GameText("+{%_Total_Damage"),
                "perLevel": 1
            },
            "world": 0,
            "displayName": new GameText("Frog")
        }),
        new PetBase(3, <PetModel>{
            "petId": "beanG",
            "unlockOrder": 4,
            "geneIndex": 3,
            "shinyBonus": {
                "index": 15,
                "description": new GameText("+{%_Faster_Refinery_Speed"),
                "perLevel": 2
            },
            "world": 0,
            "displayName": new GameText("Bored Bean")
        }),
        new PetBase(4, <PetModel>{
            "petId": "mushR",
            "unlockOrder": 5,
            "geneIndex": 0,
            "shinyBonus": {
                "index": 20,
                "description": new GameText("+{%_Bonuses_from_All_Meals"),
                "perLevel": 1
            },
            "world": 0,
            "displayName": new GameText("Red Mushroom")
        }),
        new PetBase(5, <PetModel>{
            "petId": "slimeG",
            "unlockOrder": 6,
            "geneIndex": 12,
            "shinyBonus": {
                "index": 0,
                "description": new GameText("+{%_Drop_Rate"),
                "perLevel": 1
            },
            "world": 0,
            "displayName": new GameText("Slime")
        }),
        new PetBase(6, <PetModel>{
            "petId": "Pet1",
            "unlockOrder": 8,
            "geneIndex": 9,
            "shinyBonus": {
                "index": 3,
                "description": new GameText("+{_Infinite_Star_Signs"),
                "perLevel": 2
            },
            "world": 0,
            "displayName": new GameText("Mr Pig")
        }),
        new PetBase(7, <PetModel>{
            "petId": "snakeG",
            "unlockOrder": 9,
            "geneIndex": 20,
            "shinyBonus": {
                "index": 4,
                "description": new GameText("+{%_Multikill_Per_Tier"),
                "perLevel": 1
            },
            "world": 0,
            "displayName": new GameText("Baby Boa")
        }),
        new PetBase(8, <PetModel>{
            "petId": "carrotO",
            "unlockOrder": 11,
            "geneIndex": 6,
            "shinyBonus": {
                "index": 22,
                "description": new GameText("+{_Base_Efficiency_for_All_Skills"),
                "perLevel": 20
            },
            "world": 0,
            "displayName": new GameText("Carrotman")
        }),
        new PetBase(9, <PetModel>{
            "petId": "goblinG",
            "unlockOrder": 13,
            "geneIndex": 22,
            "shinyBonus": {
                "index": 3,
                "description": new GameText("+{_Infinite_Star_Signs"),
                "perLevel": 2
            },
            "world": 0,
            "displayName": new GameText("Glublin")
        }),
        new PetBase(10, <PetModel>{
            "petId": "plank",
            "unlockOrder": 16,
            "geneIndex": 26,
            "shinyBonus": {
                "index": 16,
                "description": new GameText("+{%_Faster_Shiny_Mob_Lv_Up_Rate"),
                "perLevel": 3
            },
            "world": 0,
            "displayName": new GameText("Wode Board")
        }),
        new PetBase(11, <PetModel>{
            "petId": "frogBIG",
            "unlockOrder": 19,
            "geneIndex": 9,
            "shinyBonus": {
                "index": 22,
                "description": new GameText("+{_Base_Efficiency_for_All_Skills"),
                "perLevel": 20
            },
            "world": 0,
            "displayName": new GameText("Gigafrog")
        }),
        new PetBase(12, <PetModel>{
            "petId": "Pet2",
            "unlockOrder": 22,
            "geneIndex": 28,
            "shinyBonus": {
                "index": 7,
                "description": new GameText("+{_Base_AGI"),
                "perLevel": 2
            },
            "world": 0,
            "displayName": new GameText("Wild Boar")
        }),
        new PetBase(13, <PetModel>{
            "petId": "branch",
            "unlockOrder": 28,
            "geneIndex": 22,
            "shinyBonus": {
                "index": 23,
                "description": new GameText("+{_Base_Critters_per_Trap"),
                "perLevel": 1
            },
            "world": 0,
            "displayName": new GameText("Walking Stick")
        }),
        new PetBase(14, <PetModel>{
            "petId": "acorn",
            "unlockOrder": 33,
            "geneIndex": 33,
            "shinyBonus": {
                "index": 5,
                "description": new GameText("+{%_Total_Damage"),
                "perLevel": 1
            },
            "world": 0,
            "displayName": new GameText("Nutto")
        }),
        new PetBase(15, <PetModel>{
            "petId": "poopSmall",
            "unlockOrder": 38,
            "geneIndex": 10,
            "shinyBonus": {
                "index": 24,
                "description": new GameText("+{%_Farming_EXP_gain"),
                "perLevel": 1
            },
            "world": 0,
            "displayName": new GameText("Poop")
        }),
        new PetBase(16, <PetModel>{
            "petId": "ratB",
            "unlockOrder": 44,
            "geneIndex": 16,
            "shinyBonus": {
                "index": 4,
                "description": new GameText("+{%_Multikill_Per_Tier"),
                "perLevel": 1
            },
            "world": 0,
            "displayName": new GameText("Rat")
        }),
        new PetBase(17, <PetModel>{
            "petId": "jarSand",
            "unlockOrder": 7,
            "geneIndex": 21,
            "shinyBonus": {
                "index": 1,
                "description": new GameText("+{%_Class_EXP"),
                "perLevel": 1
            },
            "world": 1,
            "displayName": new GameText("Sandy Pot")
        }),
        new PetBase(18, <PetModel>{
            "petId": "mimicA",
            "unlockOrder": 10,
            "geneIndex": 1,
            "shinyBonus": {
                "index": 10,
                "description": new GameText("+{_Tab_1_Talent_Pts"),
                "perLevel": 2
            },
            "world": 1,
            "displayName": new GameText("Mimic")
        }),
        new PetBase(19, <PetModel>{
            "petId": "crabcake",
            "unlockOrder": 12,
            "geneIndex": 3,
            "shinyBonus": {
                "index": 2,
                "description": new GameText("+{%_Skill_EXP"),
                "perLevel": 2
            },
            "world": 1,
            "displayName": new GameText("Crabcake")
        }),
        new PetBase(20, <PetModel>{
            "petId": "coconut",
            "unlockOrder": 14,
            "geneIndex": 2,
            "shinyBonus": {
                "index": 11,
                "description": new GameText("+{_Tab_2_Talent_Pts"),
                "perLevel": 2
            },
            "world": 1,
            "displayName": new GameText("Mafioso")
        }),
        new PetBase(21, <PetModel>{
            "petId": "Pet3",
            "unlockOrder": 15,
            "geneIndex": 15,
            "shinyBonus": {
                "index": 19,
                "description": new GameText("+{%_Line_Width_in_Lab"),
                "perLevel": 1
            },
            "world": 1,
            "displayName": new GameText("Mallay")
        }),
        new PetBase(22, <PetModel>{
            "petId": "sandcastle",
            "unlockOrder": 17,
            "geneIndex": 19,
            "shinyBonus": {
                "index": 6,
                "description": new GameText("+{_Base_STR"),
                "perLevel": 2
            },
            "world": 1,
            "displayName": new GameText("Sand Castle")
        }),
        new PetBase(23, <PetModel>{
            "petId": "pincermin",
            "unlockOrder": 18,
            "geneIndex": 0,
            "shinyBonus": {
                "index": 5,
                "description": new GameText("+{%_Total_Damage"),
                "perLevel": 1
            },
            "world": 1,
            "displayName": new GameText("Pincermin")
        }),
        new PetBase(24, <PetModel>{
            "petId": "potato",
            "unlockOrder": 19,
            "geneIndex": 9,
            "shinyBonus": {
                "index": 22,
                "description": new GameText("+{_Base_Efficiency_for_All_Skills"),
                "perLevel": 20
            },
            "world": 1,
            "displayName": new GameText("Mashed Potato")
        }),
        new PetBase(25, <PetModel>{
            "petId": "steak",
            "unlockOrder": 20,
            "geneIndex": 13,
            "shinyBonus": {
                "index": 21,
                "description": new GameText("+{%_Higher_Artifact_Find_Chance"),
                "perLevel": 2
            },
            "world": 1,
            "displayName": new GameText("Tyson")
        }),
        new PetBase(26, <PetModel>{
            "petId": "Pet4",
            "unlockOrder": 24,
            "geneIndex": 18,
            "shinyBonus": {
                "index": 15,
                "description": new GameText("+{%_Faster_Refinery_Speed"),
                "perLevel": 2
            },
            "world": 1,
            "displayName": new GameText("Whale")
        }),
        new PetBase(27, <PetModel>{
            "petId": "moonman",
            "unlockOrder": 26,
            "geneIndex": 6,
            "shinyBonus": {
                "index": 8,
                "description": new GameText("+{_Base_WIS"),
                "perLevel": 2
            },
            "world": 1,
            "displayName": new GameText("Moonmoon")
        }),
        new PetBase(28, <PetModel>{
            "petId": "sandgiant",
            "unlockOrder": 30,
            "geneIndex": 11,
            "shinyBonus": {
                "index": 22,
                "description": new GameText("+{_Base_Efficiency_for_All_Skills"),
                "perLevel": 20
            },
            "world": 1,
            "displayName": new GameText("Sand Giant")
        }),
        new PetBase(29, <PetModel>{
            "petId": "snailZ",
            "unlockOrder": 35,
            "geneIndex": 16,
            "shinyBonus": {
                "index": 13,
                "description": new GameText("+{_Tab_4_Talent_Pts"),
                "perLevel": 2
            },
            "world": 1,
            "displayName": new GameText("Snelbie")
        }),
        new PetBase(30, <PetModel>{
            "petId": "shovelR",
            "unlockOrder": 46,
            "geneIndex": 24,
            "shinyBonus": {
                "index": 24,
                "description": new GameText("+{%_Farming_EXP_gain"),
                "perLevel": 1
            },
            "world": 1,
            "displayName": new GameText("Dig Doug")
        }),
        new PetBase(31, <PetModel>{
            "petId": "steakR",
            "unlockOrder": 53,
            "geneIndex": 25,
            "shinyBonus": {
                "index": 9,
                "description": new GameText("+{_Base_LUK"),
                "perLevel": 2
            },
            "world": 1,
            "displayName": new GameText("Beefie")
        }),
        new PetBase(32, <PetModel>{
            "petId": "potatoB",
            "unlockOrder": 60,
            "geneIndex": 16,
            "shinyBonus": {
                "index": 16,
                "description": new GameText("+{%_Faster_Shiny_Mob_Lv_Up_Rate"),
                "perLevel": 3
            },
            "world": 1,
            "displayName": new GameText("Crescent Spud")
        }),
        new PetBase(33, <PetModel>{
            "petId": "Pet5",
            "unlockOrder": 62,
            "geneIndex": 23,
            "shinyBonus": {
                "index": 25,
                "description": new GameText("+{%_Summoning_EXP_gain"),
                "perLevel": 1
            },
            "world": 1,
            "displayName": new GameText("Chippy")
        }),
        new PetBase(34, <PetModel>{
            "petId": "sheep",
            "unlockOrder": 21,
            "geneIndex": 8,
            "shinyBonus": {
                "index": 20,
                "description": new GameText("+{%_Bonuses_from_All_Meals"),
                "perLevel": 1
            },
            "world": 2,
            "displayName": new GameText("Sheepie")
        }),
        new PetBase(35, <PetModel>{
            "petId": "flake",
            "unlockOrder": 23,
            "geneIndex": 30,
            "shinyBonus": {
                "index": 12,
                "description": new GameText("+{_Tab_3_Talent_Pts"),
                "perLevel": 2
            },
            "world": 2,
            "displayName": new GameText("Frost Flake")
        }),
        new PetBase(36, <PetModel>{
            "petId": "stache",
            "unlockOrder": 25,
            "geneIndex": 23,
            "shinyBonus": {
                "index": 3,
                "description": new GameText("+{_Infinite_Star_Signs"),
                "perLevel": 2
            },
            "world": 2,
            "displayName": new GameText("Sir Stache")
        }),
        new PetBase(37, <PetModel>{
            "petId": "skele",
            "unlockOrder": 27,
            "geneIndex": 15,
            "shinyBonus": {
                "index": 0,
                "description": new GameText("+{%_Drop_Rate"),
                "perLevel": 1
            },
            "world": 2,
            "displayName": new GameText("Xylobone")
        }),
        new PetBase(38, <PetModel>{
            "petId": "Pet6",
            "unlockOrder": 29,
            "geneIndex": 14,
            "shinyBonus": {
                "index": 9,
                "description": new GameText("+{_Base_LUK"),
                "perLevel": 2
            },
            "world": 2,
            "displayName": new GameText("Bunny")
        }),
        new PetBase(39, <PetModel>{
            "petId": "bloque",
            "unlockOrder": 31,
            "geneIndex": 17,
            "shinyBonus": {
                "index": 4,
                "description": new GameText("+{%_Multikill_Per_Tier"),
                "perLevel": 1
            },
            "world": 2,
            "displayName": new GameText("Bloque")
        }),
        new PetBase(40, <PetModel>{
            "petId": "mamoth",
            "unlockOrder": 32,
            "geneIndex": 21,
            "shinyBonus": {
                "index": 21,
                "description": new GameText("+{%_Higher_Artifact_Find_Chance"),
                "perLevel": 2
            },
            "world": 2,
            "displayName": new GameText("Mamooth")
        }),
        new PetBase(41, <PetModel>{
            "petId": "snowball",
            "unlockOrder": 34,
            "geneIndex": 19,
            "shinyBonus": {
                "index": 1,
                "description": new GameText("+{%_Class_EXP"),
                "perLevel": 1
            },
            "world": 2,
            "displayName": new GameText("Snowman")
        }),
        new PetBase(42, <PetModel>{
            "petId": "penguin",
            "unlockOrder": 36,
            "geneIndex": 13,
            "shinyBonus": {
                "index": 3,
                "description": new GameText("+{_Infinite_Star_Signs"),
                "perLevel": 2
            },
            "world": 2,
            "displayName": new GameText("Penguin")
        }),
        new PetBase(43, <PetModel>{
            "petId": "thermostat",
            "unlockOrder": 37,
            "geneIndex": 8,
            "shinyBonus": {
                "index": 2,
                "description": new GameText("+{%_Skill_EXP"),
                "perLevel": 2
            },
            "world": 2,
            "displayName": new GameText("Thermister")
        }),
        new PetBase(44, <PetModel>{
            "petId": "glass",
            "unlockOrder": 39,
            "geneIndex": 7,
            "shinyBonus": {
                "index": 16,
                "description": new GameText("+{%_Faster_Shiny_Mob_Lv_Up_Rate"),
                "perLevel": 3
            },
            "world": 2,
            "displayName": new GameText("Quenchie")
        }),
        new PetBase(45, <PetModel>{
            "petId": "snakeB",
            "unlockOrder": 40,
            "geneIndex": 23,
            "shinyBonus": {
                "index": 14,
                "description": new GameText("+{_Star_Talent_Pts"),
                "perLevel": 2
            },
            "world": 2,
            "displayName": new GameText("Cryosnake")
        }),
        new PetBase(46, <PetModel>{
            "petId": "Pet7",
            "unlockOrder": 43,
            "geneIndex": 25,
            "shinyBonus": {
                "index": 6,
                "description": new GameText("+{_Base_STR"),
                "perLevel": 2
            },
            "world": 2,
            "displayName": new GameText("Mechanical Mouse")
        }),
        new PetBase(47, <PetModel>{
            "petId": "speaker",
            "unlockOrder": 51,
            "geneIndex": 27,
            "shinyBonus": {
                "index": 3,
                "description": new GameText("+{_Infinite_Star_Signs"),
                "perLevel": 2
            },
            "world": 2,
            "displayName": new GameText("Bop Box")
        }),
        new PetBase(48, <PetModel>{
            "petId": "eye",
            "unlockOrder": 54,
            "geneIndex": 24,
            "shinyBonus": {
                "index": 24,
                "description": new GameText("+{%_Farming_EXP_gain"),
                "perLevel": 1
            },
            "world": 2,
            "displayName": new GameText("Neyeptune")
        }),
        new PetBase(49, <PetModel>{
            "petId": "ram",
            "unlockOrder": 58,
            "geneIndex": 9,
            "shinyBonus": {
                "index": 4,
                "description": new GameText("+{%_Multikill_Per_Tier"),
                "perLevel": 1
            },
            "world": 2,
            "displayName": new GameText("Dedotated Ram")
        }),
        new PetBase(50, <PetModel>{
            "petId": "skele2",
            "unlockOrder": 61,
            "geneIndex": 20,
            "shinyBonus": {
                "index": 24,
                "description": new GameText("+{%_Farming_EXP_gain"),
                "perLevel": 1
            },
            "world": 2,
            "displayName": new GameText("Bloodbone")
        }),
        new PetBase(51, <PetModel>{
            "petId": "Pet8",
            "unlockOrder": 64,
            "geneIndex": 27,
            "shinyBonus": {
                "index": 5,
                "description": new GameText("+{%_Total_Damage"),
                "perLevel": 1
            },
            "world": 2,
            "displayName": new GameText("Panda")
        }),
        new PetBase(52, <PetModel>{
            "petId": "mushP",
            "unlockOrder": 38,
            "geneIndex": 10,
            "shinyBonus": {
                "index": 24,
                "description": new GameText("+{%_Farming_EXP_gain"),
                "perLevel": 1
            },
            "world": 3,
            "displayName": new GameText("Purp Mushroom")
        }),
        new PetBase(53, <PetModel>{
            "petId": "w4a2",
            "unlockOrder": 41,
            "geneIndex": 11,
            "shinyBonus": {
                "index": 17,
                "description": new GameText("+{%_Sail_Captain_EXP_Gain"),
                "perLevel": 3
            },
            "world": 3,
            "displayName": new GameText("TV")
        }),
        new PetBase(54, <PetModel>{
            "petId": "w4a3",
            "unlockOrder": 42,
            "geneIndex": 14,
            "shinyBonus": {
                "index": 25,
                "description": new GameText("+{%_Summoning_EXP_gain"),
                "perLevel": 1
            },
            "world": 3,
            "displayName": new GameText("Donut")
        }),
        new PetBase(55, <PetModel>{
            "petId": "demonP",
            "unlockOrder": 45,
            "geneIndex": 31,
            "shinyBonus": {
                "index": 15,
                "description": new GameText("+{%_Faster_Refinery_Speed"),
                "perLevel": 2
            },
            "world": 3,
            "displayName": new GameText("Demon Genie")
        }),
        new PetBase(56, <PetModel>{
            "petId": "w4b1",
            "unlockOrder": 47,
            "geneIndex": 33,
            "shinyBonus": {
                "index": 7,
                "description": new GameText("+{_Base_AGI"),
                "perLevel": 2
            },
            "world": 3,
            "displayName": new GameText("Flying Worm")
        }),
        new PetBase(57, <PetModel>{
            "petId": "Pet9",
            "unlockOrder": 48,
            "geneIndex": 32,
            "shinyBonus": {
                "index": 18,
                "description": new GameText("+{%_Lower_Minimum_Travel_Time_for_Sailing"),
                "perLevel": 1
            },
            "world": 3,
            "displayName": new GameText("Dog")
        }),
        new PetBase(58, <PetModel>{
            "petId": "w4b2",
            "unlockOrder": 49,
            "geneIndex": 29,
            "shinyBonus": {
                "index": 21,
                "description": new GameText("+{%_Higher_Artifact_Find_Chance"),
                "perLevel": 2
            },
            "world": 3,
            "displayName": new GameText("Soda Can")
        }),
        new PetBase(59, <PetModel>{
            "petId": "w4b3",
            "unlockOrder": 50,
            "geneIndex": 14,
            "shinyBonus": {
                "index": 5,
                "description": new GameText("+{%_Total_Damage"),
                "perLevel": 1
            },
            "world": 3,
            "displayName": new GameText("Gelatinous Cuboid")
        }),
        new PetBase(60, <PetModel>{
            "petId": "w4b4",
            "unlockOrder": 52,
            "geneIndex": 31,
            "shinyBonus": {
                "index": 0,
                "description": new GameText("+{%_Drop_Rate"),
                "perLevel": 1
            },
            "world": 3,
            "displayName": new GameText("Choccie")
        }),
        new PetBase(61, <PetModel>{
            "petId": "w4b5",
            "unlockOrder": 55,
            "geneIndex": 10,
            "shinyBonus": {
                "index": 1,
                "description": new GameText("+{%_Class_EXP"),
                "perLevel": 1
            },
            "world": 3,
            "displayName": new GameText("Biggole Wurm")
        }),
        new PetBase(62, <PetModel>{
            "petId": "Pet10",
            "unlockOrder": 56,
            "geneIndex": 33,
            "shinyBonus": {
                "index": 6,
                "description": new GameText("+{_Base_STR"),
                "perLevel": 2
            },
            "world": 3,
            "displayName": new GameText("Cool Bird")
        }),
        new PetBase(63, <PetModel>{
            "petId": "w4c1",
            "unlockOrder": 57,
            "geneIndex": 6,
            "shinyBonus": {
                "index": 2,
                "description": new GameText("+{%_Skill_EXP"),
                "perLevel": 2
            },
            "world": 3,
            "displayName": new GameText("Clammie")
        }),
        new PetBase(64, <PetModel>{
            "petId": "w4c2",
            "unlockOrder": 59,
            "geneIndex": 12,
            "shinyBonus": {
                "index": 23,
                "description": new GameText("+{_Base_Critters_per_Trap"),
                "perLevel": 1
            },
            "world": 3,
            "displayName": new GameText("Octodar")
        }),
        new PetBase(65, <PetModel>{
            "petId": "w4c3",
            "unlockOrder": 63,
            "geneIndex": 25,
            "shinyBonus": {
                "index": 7,
                "description": new GameText("+{_Base_AGI"),
                "perLevel": 2
            },
            "world": 3,
            "displayName": new GameText("Flombeige")
        }),
        new PetBase(66, <PetModel>{
            "petId": "w4c4",
            "unlockOrder": 65,
            "geneIndex": 33,
            "shinyBonus": {
                "index": 8,
                "description": new GameText("+{_Base_WIS"),
                "perLevel": 2
            },
            "world": 3,
            "displayName": new GameText("Stilted Seeker")
        }),
        new PetBase(67, <PetModel>{
            "petId": "Pet11",
            "unlockOrder": 66,
            "geneIndex": 32,
            "shinyBonus": {
                "index": 9,
                "description": new GameText("+{_Base_LUK"),
                "perLevel": 2
            },
            "world": 3,
            "displayName": new GameText("Hedgehog")
        }),
        new PetBase(68, <PetModel>{
            "petId": "_",
            "unlockOrder": 10,
            "geneIndex": 1,
            "shinyBonus": {
                "index": 10,
                "description": new GameText("+{_Tab_1_Talent_Pts"),
                "perLevel": 2
            },
            "world": 4,
            "displayName": undefined
        }),
        new PetBase(69, <PetModel>{
            "petId": "_",
            "unlockOrder": 10,
            "geneIndex": 1,
            "shinyBonus": {
                "index": 10,
                "description": new GameText("+{_Tab_1_Talent_Pts"),
                "perLevel": 2
            },
            "world": 5,
            "displayName": undefined
        }),
        new PetBase(70, <PetModel>{
            "petId": "_",
            "unlockOrder": 10,
            "geneIndex": 1,
            "shinyBonus": {
                "index": 10,
                "description": new GameText("+{_Tab_1_Talent_Pts"),
                "perLevel": 2
            },
            "world": 6,
            "displayName": undefined
        }),
        new PetBase(71, <PetModel>{
            "petId": "_",
            "unlockOrder": 10,
            "geneIndex": 1,
            "shinyBonus": {
                "index": 10,
                "description": new GameText("+{_Tab_1_Talent_Pts"),
                "perLevel": 2
            },
            "world": 7,
            "displayName": undefined
        })    
]
}
