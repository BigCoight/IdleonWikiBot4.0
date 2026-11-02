import { BreedingPetModel } from '../model/breedingPetModel';
import { BreedingShinyBonusModel } from '../model/breedingShinyBonusModel';
import { GameText } from '../model/gameText';

export class BreedingPetBase { constructor(public index: number, public data: BreedingPetModel) { } }



export const initBreedingPetRepo = () => {
    return [    
        new BreedingPetBase(0, <BreedingPetModel>{
            "petId": "mushG",
            "unlockOrder": 1,
            "geneIndex": 0,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 3,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 16,
                "description": new GameText("+{%_Faster_Shiny_Mob_Lv_Up_Rate"),
                "perLevel": 3
            },
            "world": 0,
            "displayName": new GameText("Green Mushroom")
        }),
        new BreedingPetBase(1, <BreedingPetModel>{
            "petId": "Pet0",
            "unlockOrder": 2,
            "geneIndex": 2,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 3,
                "description": new GameText("+{_Infinite_Star_Signs"),
                "perLevel": 2
            },
            "world": 0,
            "displayName": new GameText("Squirrel")
        }),
        new BreedingPetBase(2, <BreedingPetModel>{
            "petId": "frogG",
            "unlockOrder": 3,
            "geneIndex": 7,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 1,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 5,
                "description": new GameText("+{%_Total_Damage"),
                "perLevel": 1
            },
            "world": 0,
            "displayName": new GameText("Frog")
        }),
        new BreedingPetBase(3, <BreedingPetModel>{
            "petId": "beanG",
            "unlockOrder": 4,
            "geneIndex": 3,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 15,
                "description": new GameText("+{%_Faster_Refinery_Speed"),
                "perLevel": 2
            },
            "world": 0,
            "displayName": new GameText("Bored Bean")
        }),
        new BreedingPetBase(4, <BreedingPetModel>{
            "petId": "mushR",
            "unlockOrder": 5,
            "geneIndex": 0,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 1,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 20,
                "description": new GameText("+{%_Bonuses_from_All_Meals"),
                "perLevel": 1
            },
            "world": 0,
            "displayName": new GameText("Red Mushroom")
        }),
        new BreedingPetBase(5, <BreedingPetModel>{
            "petId": "slimeG",
            "unlockOrder": 6,
            "geneIndex": 12,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 1,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 0,
                "description": new GameText("+{%_Drop_Rate"),
                "perLevel": 1
            },
            "world": 0,
            "displayName": new GameText("Slime")
        }),
        new BreedingPetBase(6, <BreedingPetModel>{
            "petId": "Pet1",
            "unlockOrder": 8,
            "geneIndex": 9,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 3,
                "description": new GameText("+{_Infinite_Star_Signs"),
                "perLevel": 2
            },
            "world": 0,
            "displayName": new GameText("Mr Pig")
        }),
        new BreedingPetBase(7, <BreedingPetModel>{
            "petId": "snakeG",
            "unlockOrder": 9,
            "geneIndex": 20,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 1,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 4,
                "description": new GameText("+{%_Multikill_Per_Tier"),
                "perLevel": 1
            },
            "world": 0,
            "displayName": new GameText("Baby Boa")
        }),
        new BreedingPetBase(8, <BreedingPetModel>{
            "petId": "carrotO",
            "unlockOrder": 11,
            "geneIndex": 6,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 20,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 22,
                "description": new GameText("+{_Base_Efficiency_for_All_Skills"),
                "perLevel": 20
            },
            "world": 0,
            "displayName": new GameText("Carrotman")
        }),
        new BreedingPetBase(9, <BreedingPetModel>{
            "petId": "goblinG",
            "unlockOrder": 13,
            "geneIndex": 22,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 3,
                "description": new GameText("+{_Infinite_Star_Signs"),
                "perLevel": 2
            },
            "world": 0,
            "displayName": new GameText("Glublin")
        }),
        new BreedingPetBase(10, <BreedingPetModel>{
            "petId": "plank",
            "unlockOrder": 16,
            "geneIndex": 26,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 3,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 16,
                "description": new GameText("+{%_Faster_Shiny_Mob_Lv_Up_Rate"),
                "perLevel": 3
            },
            "world": 0,
            "displayName": new GameText("Wode Board")
        }),
        new BreedingPetBase(11, <BreedingPetModel>{
            "petId": "frogBIG",
            "unlockOrder": 19,
            "geneIndex": 9,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 20,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 22,
                "description": new GameText("+{_Base_Efficiency_for_All_Skills"),
                "perLevel": 20
            },
            "world": 0,
            "displayName": new GameText("Gigafrog")
        }),
        new BreedingPetBase(12, <BreedingPetModel>{
            "petId": "Pet2",
            "unlockOrder": 22,
            "geneIndex": 28,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 7,
                "description": new GameText("+{_Base_AGI"),
                "perLevel": 2
            },
            "world": 0,
            "displayName": new GameText("Wild Boar")
        }),
        new BreedingPetBase(13, <BreedingPetModel>{
            "petId": "branch",
            "unlockOrder": 28,
            "geneIndex": 22,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 1,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 23,
                "description": new GameText("+{_Base_Critters_per_Trap"),
                "perLevel": 1
            },
            "world": 0,
            "displayName": new GameText("Walking Stick")
        }),
        new BreedingPetBase(14, <BreedingPetModel>{
            "petId": "acorn",
            "unlockOrder": 33,
            "geneIndex": 33,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 1,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 5,
                "description": new GameText("+{%_Total_Damage"),
                "perLevel": 1
            },
            "world": 0,
            "displayName": new GameText("Nutto")
        }),
        new BreedingPetBase(15, <BreedingPetModel>{
            "petId": "poopSmall",
            "unlockOrder": 38,
            "geneIndex": 10,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 1,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 24,
                "description": new GameText("+{%_Farming_EXP_gain"),
                "perLevel": 1
            },
            "world": 0,
            "displayName": new GameText("Poop")
        }),
        new BreedingPetBase(16, <BreedingPetModel>{
            "petId": "ratB",
            "unlockOrder": 44,
            "geneIndex": 16,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 1,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 4,
                "description": new GameText("+{%_Multikill_Per_Tier"),
                "perLevel": 1
            },
            "world": 0,
            "displayName": new GameText("Rat")
        }),
        new BreedingPetBase(17, <BreedingPetModel>{
            "petId": "jarSand",
            "unlockOrder": 7,
            "geneIndex": 21,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 1,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 1,
                "description": new GameText("+{%_Class_EXP"),
                "perLevel": 1
            },
            "world": 1,
            "displayName": new GameText("Sandy Pot")
        }),
        new BreedingPetBase(18, <BreedingPetModel>{
            "petId": "mimicA",
            "unlockOrder": 10,
            "geneIndex": 1,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 10,
                "description": new GameText("+{_Tab_1_Talent_Pts"),
                "perLevel": 2
            },
            "world": 1,
            "displayName": new GameText("Mimic")
        }),
        new BreedingPetBase(19, <BreedingPetModel>{
            "petId": "crabcake",
            "unlockOrder": 12,
            "geneIndex": 3,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 2,
                "description": new GameText("+{%_Skill_EXP"),
                "perLevel": 2
            },
            "world": 1,
            "displayName": new GameText("Crabcake")
        }),
        new BreedingPetBase(20, <BreedingPetModel>{
            "petId": "coconut",
            "unlockOrder": 14,
            "geneIndex": 2,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 11,
                "description": new GameText("+{_Tab_2_Talent_Pts"),
                "perLevel": 2
            },
            "world": 1,
            "displayName": new GameText("Mafioso")
        }),
        new BreedingPetBase(21, <BreedingPetModel>{
            "petId": "Pet3",
            "unlockOrder": 15,
            "geneIndex": 15,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 1,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 19,
                "description": new GameText("+{%_Line_Width_in_Lab"),
                "perLevel": 1
            },
            "world": 1,
            "displayName": new GameText("Mallay")
        }),
        new BreedingPetBase(22, <BreedingPetModel>{
            "petId": "sandcastle",
            "unlockOrder": 17,
            "geneIndex": 19,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 6,
                "description": new GameText("+{_Base_STR"),
                "perLevel": 2
            },
            "world": 1,
            "displayName": new GameText("Sand Castle")
        }),
        new BreedingPetBase(23, <BreedingPetModel>{
            "petId": "pincermin",
            "unlockOrder": 18,
            "geneIndex": 0,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 1,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 5,
                "description": new GameText("+{%_Total_Damage"),
                "perLevel": 1
            },
            "world": 1,
            "displayName": new GameText("Pincermin")
        }),
        new BreedingPetBase(24, <BreedingPetModel>{
            "petId": "potato",
            "unlockOrder": 19,
            "geneIndex": 9,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 20,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 22,
                "description": new GameText("+{_Base_Efficiency_for_All_Skills"),
                "perLevel": 20
            },
            "world": 1,
            "displayName": new GameText("Mashed Potato")
        }),
        new BreedingPetBase(25, <BreedingPetModel>{
            "petId": "steak",
            "unlockOrder": 20,
            "geneIndex": 13,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 21,
                "description": new GameText("+{%_Higher_Artifact_Find_Chance"),
                "perLevel": 2
            },
            "world": 1,
            "displayName": new GameText("Tyson")
        }),
        new BreedingPetBase(26, <BreedingPetModel>{
            "petId": "Pet4",
            "unlockOrder": 24,
            "geneIndex": 18,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 15,
                "description": new GameText("+{%_Faster_Refinery_Speed"),
                "perLevel": 2
            },
            "world": 1,
            "displayName": new GameText("Whale")
        }),
        new BreedingPetBase(27, <BreedingPetModel>{
            "petId": "moonman",
            "unlockOrder": 26,
            "geneIndex": 6,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 8,
                "description": new GameText("+{_Base_WIS"),
                "perLevel": 2
            },
            "world": 1,
            "displayName": new GameText("Moonmoon")
        }),
        new BreedingPetBase(28, <BreedingPetModel>{
            "petId": "sandgiant",
            "unlockOrder": 30,
            "geneIndex": 11,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 20,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 22,
                "description": new GameText("+{_Base_Efficiency_for_All_Skills"),
                "perLevel": 20
            },
            "world": 1,
            "displayName": new GameText("Sand Giant")
        }),
        new BreedingPetBase(29, <BreedingPetModel>{
            "petId": "snailZ",
            "unlockOrder": 35,
            "geneIndex": 16,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 13,
                "description": new GameText("+{_Tab_4_Talent_Pts"),
                "perLevel": 2
            },
            "world": 1,
            "displayName": new GameText("Snelbie")
        }),
        new BreedingPetBase(30, <BreedingPetModel>{
            "petId": "shovelR",
            "unlockOrder": 46,
            "geneIndex": 24,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 1,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 24,
                "description": new GameText("+{%_Farming_EXP_gain"),
                "perLevel": 1
            },
            "world": 1,
            "displayName": new GameText("Dig Doug")
        }),
        new BreedingPetBase(31, <BreedingPetModel>{
            "petId": "steakR",
            "unlockOrder": 53,
            "geneIndex": 25,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 9,
                "description": new GameText("+{_Base_LUK"),
                "perLevel": 2
            },
            "world": 1,
            "displayName": new GameText("Beefie")
        }),
        new BreedingPetBase(32, <BreedingPetModel>{
            "petId": "potatoB",
            "unlockOrder": 60,
            "geneIndex": 16,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 3,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 16,
                "description": new GameText("+{%_Faster_Shiny_Mob_Lv_Up_Rate"),
                "perLevel": 3
            },
            "world": 1,
            "displayName": new GameText("Crescent Spud")
        }),
        new BreedingPetBase(33, <BreedingPetModel>{
            "petId": "Pet5",
            "unlockOrder": 62,
            "geneIndex": 23,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 1,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 25,
                "description": new GameText("+{%_Summoning_EXP_gain"),
                "perLevel": 1
            },
            "world": 1,
            "displayName": new GameText("Chippy")
        }),
        new BreedingPetBase(34, <BreedingPetModel>{
            "petId": "sheep",
            "unlockOrder": 21,
            "geneIndex": 8,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 1,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 20,
                "description": new GameText("+{%_Bonuses_from_All_Meals"),
                "perLevel": 1
            },
            "world": 2,
            "displayName": new GameText("Sheepie")
        }),
        new BreedingPetBase(35, <BreedingPetModel>{
            "petId": "flake",
            "unlockOrder": 23,
            "geneIndex": 30,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 12,
                "description": new GameText("+{_Tab_3_Talent_Pts"),
                "perLevel": 2
            },
            "world": 2,
            "displayName": new GameText("Frost Flake")
        }),
        new BreedingPetBase(36, <BreedingPetModel>{
            "petId": "stache",
            "unlockOrder": 25,
            "geneIndex": 23,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 3,
                "description": new GameText("+{_Infinite_Star_Signs"),
                "perLevel": 2
            },
            "world": 2,
            "displayName": new GameText("Sir Stache")
        }),
        new BreedingPetBase(37, <BreedingPetModel>{
            "petId": "skele",
            "unlockOrder": 27,
            "geneIndex": 15,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 1,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 0,
                "description": new GameText("+{%_Drop_Rate"),
                "perLevel": 1
            },
            "world": 2,
            "displayName": new GameText("Xylobone")
        }),
        new BreedingPetBase(38, <BreedingPetModel>{
            "petId": "Pet6",
            "unlockOrder": 29,
            "geneIndex": 14,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 9,
                "description": new GameText("+{_Base_LUK"),
                "perLevel": 2
            },
            "world": 2,
            "displayName": new GameText("Bunny")
        }),
        new BreedingPetBase(39, <BreedingPetModel>{
            "petId": "bloque",
            "unlockOrder": 31,
            "geneIndex": 17,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 1,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 4,
                "description": new GameText("+{%_Multikill_Per_Tier"),
                "perLevel": 1
            },
            "world": 2,
            "displayName": new GameText("Bloque")
        }),
        new BreedingPetBase(40, <BreedingPetModel>{
            "petId": "mamoth",
            "unlockOrder": 32,
            "geneIndex": 21,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 21,
                "description": new GameText("+{%_Higher_Artifact_Find_Chance"),
                "perLevel": 2
            },
            "world": 2,
            "displayName": new GameText("Mamooth")
        }),
        new BreedingPetBase(41, <BreedingPetModel>{
            "petId": "snowball",
            "unlockOrder": 34,
            "geneIndex": 19,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 1,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 1,
                "description": new GameText("+{%_Class_EXP"),
                "perLevel": 1
            },
            "world": 2,
            "displayName": new GameText("Snowman")
        }),
        new BreedingPetBase(42, <BreedingPetModel>{
            "petId": "penguin",
            "unlockOrder": 36,
            "geneIndex": 13,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 3,
                "description": new GameText("+{_Infinite_Star_Signs"),
                "perLevel": 2
            },
            "world": 2,
            "displayName": new GameText("Penguin")
        }),
        new BreedingPetBase(43, <BreedingPetModel>{
            "petId": "thermostat",
            "unlockOrder": 37,
            "geneIndex": 8,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 2,
                "description": new GameText("+{%_Skill_EXP"),
                "perLevel": 2
            },
            "world": 2,
            "displayName": new GameText("Thermister")
        }),
        new BreedingPetBase(44, <BreedingPetModel>{
            "petId": "glass",
            "unlockOrder": 39,
            "geneIndex": 7,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 3,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 16,
                "description": new GameText("+{%_Faster_Shiny_Mob_Lv_Up_Rate"),
                "perLevel": 3
            },
            "world": 2,
            "displayName": new GameText("Quenchie")
        }),
        new BreedingPetBase(45, <BreedingPetModel>{
            "petId": "snakeB",
            "unlockOrder": 40,
            "geneIndex": 23,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 14,
                "description": new GameText("+{_Star_Talent_Pts"),
                "perLevel": 2
            },
            "world": 2,
            "displayName": new GameText("Cryosnake")
        }),
        new BreedingPetBase(46, <BreedingPetModel>{
            "petId": "Pet7",
            "unlockOrder": 43,
            "geneIndex": 25,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 6,
                "description": new GameText("+{_Base_STR"),
                "perLevel": 2
            },
            "world": 2,
            "displayName": new GameText("Mechanical Mouse")
        }),
        new BreedingPetBase(47, <BreedingPetModel>{
            "petId": "speaker",
            "unlockOrder": 51,
            "geneIndex": 27,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 3,
                "description": new GameText("+{_Infinite_Star_Signs"),
                "perLevel": 2
            },
            "world": 2,
            "displayName": new GameText("Bop Box")
        }),
        new BreedingPetBase(48, <BreedingPetModel>{
            "petId": "eye",
            "unlockOrder": 54,
            "geneIndex": 24,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 1,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 24,
                "description": new GameText("+{%_Farming_EXP_gain"),
                "perLevel": 1
            },
            "world": 2,
            "displayName": new GameText("Neyeptune")
        }),
        new BreedingPetBase(49, <BreedingPetModel>{
            "petId": "ram",
            "unlockOrder": 58,
            "geneIndex": 9,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 1,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 4,
                "description": new GameText("+{%_Multikill_Per_Tier"),
                "perLevel": 1
            },
            "world": 2,
            "displayName": new GameText("Dedotated Ram")
        }),
        new BreedingPetBase(50, <BreedingPetModel>{
            "petId": "skele2",
            "unlockOrder": 61,
            "geneIndex": 20,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 1,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 24,
                "description": new GameText("+{%_Farming_EXP_gain"),
                "perLevel": 1
            },
            "world": 2,
            "displayName": new GameText("Bloodbone")
        }),
        new BreedingPetBase(51, <BreedingPetModel>{
            "petId": "Pet8",
            "unlockOrder": 64,
            "geneIndex": 27,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 1,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 5,
                "description": new GameText("+{%_Total_Damage"),
                "perLevel": 1
            },
            "world": 2,
            "displayName": new GameText("Panda")
        }),
        new BreedingPetBase(52, <BreedingPetModel>{
            "petId": "mushP",
            "unlockOrder": 38,
            "geneIndex": 10,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 1,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 24,
                "description": new GameText("+{%_Farming_EXP_gain"),
                "perLevel": 1
            },
            "world": 3,
            "displayName": new GameText("Purp Mushroom")
        }),
        new BreedingPetBase(53, <BreedingPetModel>{
            "petId": "w4a2",
            "unlockOrder": 41,
            "geneIndex": 11,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 3,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 17,
                "description": new GameText("+{%_Sail_Captain_EXP_Gain"),
                "perLevel": 3
            },
            "world": 3,
            "displayName": new GameText("TV")
        }),
        new BreedingPetBase(54, <BreedingPetModel>{
            "petId": "w4a3",
            "unlockOrder": 42,
            "geneIndex": 14,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 1,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 25,
                "description": new GameText("+{%_Summoning_EXP_gain"),
                "perLevel": 1
            },
            "world": 3,
            "displayName": new GameText("Donut")
        }),
        new BreedingPetBase(55, <BreedingPetModel>{
            "petId": "demonP",
            "unlockOrder": 45,
            "geneIndex": 31,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 15,
                "description": new GameText("+{%_Faster_Refinery_Speed"),
                "perLevel": 2
            },
            "world": 3,
            "displayName": new GameText("Demon Genie")
        }),
        new BreedingPetBase(56, <BreedingPetModel>{
            "petId": "w4b1",
            "unlockOrder": 47,
            "geneIndex": 33,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 7,
                "description": new GameText("+{_Base_AGI"),
                "perLevel": 2
            },
            "world": 3,
            "displayName": new GameText("Flying Worm")
        }),
        new BreedingPetBase(57, <BreedingPetModel>{
            "petId": "Pet9",
            "unlockOrder": 48,
            "geneIndex": 32,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 1,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 18,
                "description": new GameText("+{%_Lower_Minimum_Travel_Time_for_Sailing"),
                "perLevel": 1
            },
            "world": 3,
            "displayName": new GameText("Dog")
        }),
        new BreedingPetBase(58, <BreedingPetModel>{
            "petId": "w4b2",
            "unlockOrder": 49,
            "geneIndex": 29,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 21,
                "description": new GameText("+{%_Higher_Artifact_Find_Chance"),
                "perLevel": 2
            },
            "world": 3,
            "displayName": new GameText("Soda Can")
        }),
        new BreedingPetBase(59, <BreedingPetModel>{
            "petId": "w4b3",
            "unlockOrder": 50,
            "geneIndex": 14,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 1,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 5,
                "description": new GameText("+{%_Total_Damage"),
                "perLevel": 1
            },
            "world": 3,
            "displayName": new GameText("Gelatinous Cuboid")
        }),
        new BreedingPetBase(60, <BreedingPetModel>{
            "petId": "w4b4",
            "unlockOrder": 52,
            "geneIndex": 31,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 1,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 0,
                "description": new GameText("+{%_Drop_Rate"),
                "perLevel": 1
            },
            "world": 3,
            "displayName": new GameText("Choccie")
        }),
        new BreedingPetBase(61, <BreedingPetModel>{
            "petId": "w4b5",
            "unlockOrder": 55,
            "geneIndex": 10,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 1,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 1,
                "description": new GameText("+{%_Class_EXP"),
                "perLevel": 1
            },
            "world": 3,
            "displayName": new GameText("Biggole Wurm")
        }),
        new BreedingPetBase(62, <BreedingPetModel>{
            "petId": "Pet10",
            "unlockOrder": 56,
            "geneIndex": 33,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 6,
                "description": new GameText("+{_Base_STR"),
                "perLevel": 2
            },
            "world": 3,
            "displayName": new GameText("Cool Bird")
        }),
        new BreedingPetBase(63, <BreedingPetModel>{
            "petId": "w4c1",
            "unlockOrder": 57,
            "geneIndex": 6,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 2,
                "description": new GameText("+{%_Skill_EXP"),
                "perLevel": 2
            },
            "world": 3,
            "displayName": new GameText("Clammie")
        }),
        new BreedingPetBase(64, <BreedingPetModel>{
            "petId": "w4c2",
            "unlockOrder": 59,
            "geneIndex": 12,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 1,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 23,
                "description": new GameText("+{_Base_Critters_per_Trap"),
                "perLevel": 1
            },
            "world": 3,
            "displayName": new GameText("Octodar")
        }),
        new BreedingPetBase(65, <BreedingPetModel>{
            "petId": "w4c3",
            "unlockOrder": 63,
            "geneIndex": 25,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 7,
                "description": new GameText("+{_Base_AGI"),
                "perLevel": 2
            },
            "world": 3,
            "displayName": new GameText("Flombeige")
        }),
        new BreedingPetBase(66, <BreedingPetModel>{
            "petId": "w4c4",
            "unlockOrder": 65,
            "geneIndex": 33,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 8,
                "description": new GameText("+{_Base_WIS"),
                "perLevel": 2
            },
            "world": 3,
            "displayName": new GameText("Stilted Seeker")
        }),
        new BreedingPetBase(67, <BreedingPetModel>{
            "petId": "Pet11",
            "unlockOrder": 66,
            "geneIndex": 32,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 9,
                "description": new GameText("+{_Base_LUK"),
                "perLevel": 2
            },
            "world": 3,
            "displayName": new GameText("Hedgehog")
        }),
        new BreedingPetBase(68, <BreedingPetModel>{
            "petId": "_",
            "unlockOrder": 10,
            "geneIndex": 1,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 10,
                "description": new GameText("+{_Tab_1_Talent_Pts"),
                "perLevel": 2
            },
            "world": 4,
            "displayName": undefined
        }),
        new BreedingPetBase(69, <BreedingPetModel>{
            "petId": "_",
            "unlockOrder": 10,
            "geneIndex": 1,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 10,
                "description": new GameText("+{_Tab_1_Talent_Pts"),
                "perLevel": 2
            },
            "world": 5,
            "displayName": undefined
        }),
        new BreedingPetBase(70, <BreedingPetModel>{
            "petId": "_",
            "unlockOrder": 10,
            "geneIndex": 1,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 10,
                "description": new GameText("+{_Tab_1_Talent_Pts"),
                "perLevel": 2
            },
            "world": 6,
            "displayName": undefined
        }),
        new BreedingPetBase(71, <BreedingPetModel>{
            "petId": "_",
            "unlockOrder": 10,
            "geneIndex": 1,
            "shinyBonus": {
                "bonusCurve": {
                    "kind": "add",
                    "per": 2,
                    "base": 0,
                    "every": 0,
                    "x1": 0,
                    "x2": 0,
                    "round": "",
                    "formula": ""
                },
                "index": 10,
                "description": new GameText("+{_Tab_1_Talent_Pts"),
                "perLevel": 2
            },
            "world": 7,
            "displayName": undefined
        })    
]
}
