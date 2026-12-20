import { CardModel } from '../model/cardModel';
import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';

export class CardBase { constructor(public index: number, public data: CardModel) { } }



export const initCardRepo = () => {
    return [    
        new CardBase(0, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 12,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "mushG",
            "id": "A0",
            "tierRequirement": 5,
            "effect": new GameText("+{_Base_HP"),
            "bonus": 12,
            "displayName": "Green Mushroom Card",
            "category": "Blunder Hills",
            "order": 1
        }),
        new CardBase(1, <CardModel>{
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
            "monster": "mushR",
            "id": "A1",
            "tierRequirement": 10,
            "effect": new GameText("+{_Base_LUK"),
            "bonus": 3,
            "displayName": "Red Mushroom Card",
            "category": "Blunder Hills",
            "order": 2
        }),
        new CardBase(2, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "frogG",
            "id": "A2",
            "tierRequirement": 6,
            "effect": new GameText("+{_Base_MP"),
            "bonus": 10,
            "displayName": "Frog Card",
            "category": "Blunder Hills",
            "order": 3
        }),
        new CardBase(3, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 7,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "beanG",
            "id": "A3",
            "tierRequirement": 7,
            "effect": new GameText("+{_Base_Damage"),
            "bonus": 7,
            "displayName": "Bored Bean Card",
            "category": "Blunder Hills",
            "order": 4
        }),
        new CardBase(4, <CardModel>{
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
            "monster": "slimeG",
            "id": "A4",
            "tierRequirement": 8,
            "effect": new GameText("+{_Base_WIS"),
            "bonus": 2,
            "displayName": "Slime Card",
            "category": "Blunder Hills",
            "order": 5
        }),
        new CardBase(5, <CardModel>{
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
            "monster": "snakeG",
            "id": "A5",
            "tierRequirement": 9,
            "effect": new GameText("+{_Move_Spd"),
            "bonus": 1,
            "displayName": "Baby Boa Card",
            "category": "Blunder Hills",
            "order": 6
        }),
        new CardBase(6, <CardModel>{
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
            "monster": "carrotO",
            "id": "A6",
            "tierRequirement": 10,
            "effect": new GameText("+{_Base_AGI"),
            "bonus": 2,
            "displayName": "Carrotman Card",
            "category": "Blunder Hills",
            "order": 7
        }),
        new CardBase(7, <CardModel>{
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
            "monster": "goblinG",
            "id": "A7",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Total_HP"),
            "bonus": 2,
            "displayName": "Glublin Card",
            "category": "Blunder Hills",
            "order": 8
        }),
        new CardBase(8, <CardModel>{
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
            "monster": "plank",
            "id": "A8",
            "tierRequirement": 10,
            "effect": new GameText("+{_Base_STR"),
            "bonus": 2,
            "displayName": "Wode Board Card",
            "category": "Blunder Hills",
            "order": 9
        }),
        new CardBase(9, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "frogBIG",
            "id": "A9",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Card_Drop_Chance"),
            "bonus": 5,
            "displayName": "Gigafrog Card",
            "category": "Blunder Hills",
            "order": 10
        }),
        new CardBase(10, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "poopSmall",
            "id": "A10",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Crystal_Mob_Spawn_Chance"),
            "bonus": 10,
            "displayName": "Poop Card",
            "category": "Blunder Hills",
            "order": 11
        }),
        new CardBase(11, <CardModel>{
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
            "monster": "ratB",
            "id": "A11",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Critical_Chance"),
            "bonus": 1,
            "displayName": "Rat Card",
            "category": "Blunder Hills",
            "order": 12
        }),
        new CardBase(12, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "branch",
            "id": "A12",
            "tierRequirement": 10,
            "effect": new GameText("+{_Base_WIS"),
            "bonus": 5,
            "displayName": "Walking Stick Card",
            "category": "Blunder Hills",
            "order": 13
        }),
        new CardBase(13, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "acorn",
            "id": "A13",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Money_from_Monsters"),
            "bonus": 5,
            "displayName": "Nutto Card",
            "category": "Blunder Hills",
            "order": 14
        }),
        new CardBase(14, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Crystal0",
            "id": "A14",
            "tierRequirement": 3,
            "effect": new GameText("+{%_Total_Drop_Rate"),
            "bonus": 5,
            "displayName": "Crystal Carrot Card",
            "category": "Blunder Hills",
            "order": 15
        }),
        new CardBase(15, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "mushW",
            "id": "A16",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Total_Accuracy"),
            "bonus": 5,
            "displayName": "Wood Mushroom Card",
            "category": "Blunder Hills",
            "order": 16
        }),
        new CardBase(16, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 12,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "jarSand",
            "id": "B1",
            "tierRequirement": 10,
            "effect": new GameText("+{%_EXP_Conversion_from_Talent"),
            "bonus": 12,
            "displayName": "Sandy Pot Card",
            "category": "Yum-Yum Desert",
            "order": 1
        }),
        new CardBase(17, <CardModel>{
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
            "monster": "mimicA",
            "id": "B2",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Total_Drop_Rate"),
            "bonus": 2,
            "displayName": "Mimic Card",
            "category": "Yum-Yum Desert",
            "order": 2
        }),
        new CardBase(18, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "crabcake",
            "id": "B3",
            "tierRequirement": 10,
            "effect": new GameText("+{%_To_not_consume_Food"),
            "bonus": 5,
            "displayName": "Crabcake Card",
            "category": "Yum-Yum Desert",
            "order": 3
        }),
        new CardBase(19, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "coconut",
            "id": "B4",
            "tierRequirement": 10,
            "effect": new GameText("+{_Base_AGI"),
            "bonus": 5,
            "displayName": "Mafioso Card",
            "category": "Yum-Yum Desert",
            "order": 4
        }),
        new CardBase(20, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "sandcastle",
            "id": "B5",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Total_Accuracy"),
            "bonus": 4,
            "displayName": "Sand Castle Card",
            "category": "Yum-Yum Desert",
            "order": 5
        }),
        new CardBase(21, <CardModel>{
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
            "monster": "pincermin",
            "id": "B6",
            "tierRequirement": 10,
            "effect": new GameText("+{_Weapon_Power"),
            "bonus": 1,
            "displayName": "Pincermin Card",
            "category": "Yum-Yum Desert",
            "order": 6
        }),
        new CardBase(22, <CardModel>{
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
            "monster": "potato",
            "id": "B7",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Critical_Damage"),
            "bonus": 3,
            "displayName": "Mashed Potato Card",
            "category": "Yum-Yum Desert",
            "order": 7
        }),
        new CardBase(23, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "steak",
            "id": "B8",
            "tierRequirement": 10,
            "effect": new GameText("+{_Base_STR"),
            "bonus": 5,
            "displayName": "Tyson Card",
            "category": "Yum-Yum Desert",
            "order": 8
        }),
        new CardBase(24, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 8,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "moonman",
            "id": "B9",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Monster_EXP_While_Active"),
            "bonus": 8,
            "displayName": "Moonmoon Card",
            "category": "Yum-Yum Desert",
            "order": 9
        }),
        new CardBase(25, <CardModel>{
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
            "monster": "sandgiant",
            "id": "B10",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Minimum_Damage"),
            "bonus": 2,
            "displayName": "Sand Giant Card",
            "category": "Yum-Yum Desert",
            "order": 10
        }),
        new CardBase(26, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 8,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "snailZ",
            "id": "B11",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Card_Drop_Chance"),
            "bonus": 8,
            "displayName": "Snelbie Card",
            "category": "Yum-Yum Desert",
            "order": 11
        }),
        new CardBase(27, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 6,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "shovelR",
            "id": "B12",
            "tierRequirement": 10,
            "effect": new GameText("+{_Base_LUK"),
            "bonus": 6,
            "displayName": "Dig Doug Card",
            "category": "Yum-Yum Desert",
            "order": 12
        }),
        new CardBase(28, <CardModel>{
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
            "monster": "Crystal1",
            "id": "B13",
            "tierRequirement": 3,
            "effect": new GameText("+{%_EXP_from_monsters"),
            "bonus": 2,
            "displayName": "Crystal Crabal Card",
            "category": "Yum-Yum Desert",
            "order": 13
        }),
        new CardBase(29, <CardModel>{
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
            "monster": "Bandit_Bob",
            "id": "B14",
            "tierRequirement": 1,
            "effect": new GameText("+{%_Money_from_Monsters"),
            "bonus": 1,
            "displayName": "Bandit Bob Card",
            "category": "Yum-Yum Desert",
            "order": 14
        }),
        new CardBase(30, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Yum-Yum Desert",
            "order": 15
        }),
        new CardBase(31, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Yum-Yum Desert",
            "order": 16
        }),
        new CardBase(32, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Copper",
            "id": "C1",
            "tierRequirement": 10,
            "effect": new GameText("+{_Base_accuracy"),
            "bonus": 4,
            "displayName": "Copper Ore Card",
            "category": "Easy Resources",
            "order": 1
        }),
        new CardBase(33, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Iron",
            "id": "C2",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Total_Mining_Efficiency"),
            "bonus": 5,
            "displayName": "Iron Ore Card",
            "category": "Easy Resources",
            "order": 2
        }),
        new CardBase(34, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Gold",
            "id": "C3",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Mining_EXP"),
            "bonus": 5,
            "displayName": "Gold Ore Card",
            "category": "Easy Resources",
            "order": 3
        }),
        new CardBase(35, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "ForgeA",
            "id": "C16",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Smithing_EXP_(Passive)"),
            "bonus": 4,
            "displayName": "Fire Forge Card",
            "category": "Easy Resources",
            "order": 4
        }),
        new CardBase(36, <CardModel>{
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
            "monster": "OakTree",
            "id": "C4",
            "tierRequirement": 10,
            "effect": new GameText("+{_Base_Defence"),
            "bonus": 3,
            "displayName": "Oak Logs Card",
            "category": "Easy Resources",
            "order": 5
        }),
        new CardBase(37, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "BirchTree",
            "id": "C5",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Total_Choppin_Efficiency"),
            "bonus": 5,
            "displayName": "Bleach Logs Card",
            "category": "Easy Resources",
            "order": 6
        }),
        new CardBase(38, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "JungleTree",
            "id": "C6",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Choppin_EXP"),
            "bonus": 5,
            "displayName": "Jungle Logs Card",
            "category": "Easy Resources",
            "order": 7
        }),
        new CardBase(39, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 8,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "ForestTree",
            "id": "C7",
            "tierRequirement": 10,
            "effect": new GameText("+{%_EXP_Conversion_from_Talent"),
            "bonus": 8,
            "displayName": "Forest Fibres Card",
            "category": "Easy Resources",
            "order": 8
        }),
        new CardBase(40, <CardModel>{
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
            "monster": "Fish1",
            "id": "C8",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Total_MP"),
            "bonus": 3,
            "displayName": "Goldfish Card",
            "category": "Easy Resources",
            "order": 9
        }),
        new CardBase(41, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Fish2",
            "id": "C9",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Total_Fishing_Efficiency"),
            "bonus": 5,
            "displayName": "Hermit Can Card",
            "category": "Easy Resources",
            "order": 10
        }),
        new CardBase(42, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Fish3",
            "id": "C10",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Fishing_EXP"),
            "bonus": 5,
            "displayName": "Jellyfish Card",
            "category": "Easy Resources",
            "order": 11
        }),
        new CardBase(43, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Bug1",
            "id": "C11",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Monster_EXP_While_Active"),
            "bonus": 4,
            "displayName": "Fly Card",
            "category": "Easy Resources",
            "order": 12
        }),
        new CardBase(44, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Bug2",
            "id": "C12",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Total_Catching_Efficiency"),
            "bonus": 5,
            "displayName": "Butterfly Card",
            "category": "Easy Resources",
            "order": 13
        }),
        new CardBase(45, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Easy Resources",
            "order": 14
        }),
        new CardBase(46, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Easy Resources",
            "order": 15
        }),
        new CardBase(47, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Easy Resources",
            "order": 16
        }),
        new CardBase(48, <CardModel>{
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
            "monster": "Plat",
            "id": "D2",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Mining_Away_Gains"),
            "bonus": 2,
            "displayName": "Platinum Ore Card",
            "category": "Medium Resources",
            "order": 1
        }),
        new CardBase(49, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Dementia",
            "id": "D1",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Mining_Speed"),
            "bonus": 4,
            "displayName": "Dementia Ore Card",
            "category": "Medium Resources",
            "order": 2
        }),
        new CardBase(50, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 6,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Void",
            "id": "D3",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Total_Mining_Efficiency"),
            "bonus": 6,
            "displayName": "Void Ore Card",
            "category": "Medium Resources",
            "order": 3
        }),
        new CardBase(51, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Lustre",
            "id": "D4",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Mining_Speed"),
            "bonus": 5,
            "displayName": "Lustre Ore Card",
            "category": "Medium Resources",
            "order": 4
        }),
        new CardBase(52, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 7,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "ForgeB",
            "id": "D16",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Smithing_EXP_(Passive)"),
            "bonus": 7,
            "displayName": "Cinder Forge Card",
            "category": "Medium Resources",
            "order": 5
        }),
        new CardBase(53, <CardModel>{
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
            "monster": "PalmTree",
            "id": "D7",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Choppin_Away_Gains"),
            "bonus": 2,
            "displayName": "Tropilogs Card",
            "category": "Medium Resources",
            "order": 6
        }),
        new CardBase(54, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "ToiletTree",
            "id": "D5",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Choppin_Speed"),
            "bonus": 4,
            "displayName": "Potty Rolls Card",
            "category": "Medium Resources",
            "order": 7
        }),
        new CardBase(55, <CardModel>{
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
            "monster": "StumpTree",
            "id": "D6",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Total_Accuracy"),
            "bonus": 3,
            "displayName": "Veiny Logs Card",
            "category": "Medium Resources",
            "order": 8
        }),
        new CardBase(56, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "SaharanFoal",
            "id": "D8",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Choppin_Away_Gains"),
            "bonus": 2.5,
            "displayName": "Tundra Logs Card",
            "category": "Medium Resources",
            "order": 9
        }),
        new CardBase(57, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 6,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Tree7",
            "id": "F2",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Choppin_Speed"),
            "bonus": 6,
            "displayName": "Wispy Lumber Card",
            "category": "Medium Resources",
            "order": 10
        }),
        new CardBase(58, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 8,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "AlienTree",
            "id": "F13",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Total_Choppin_Efficiency"),
            "bonus": 8,
            "displayName": "Alien Hive Chunk Card",
            "category": "Medium Resources",
            "order": 11
        }),
        new CardBase(59, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 7,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Tree8",
            "id": "F12",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Choppin_Speed"),
            "bonus": 7,
            "displayName": "Cubed Logs Card",
            "category": "Medium Resources",
            "order": 12
        }),
        new CardBase(60, <CardModel>{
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
            "monster": "Fish4",
            "id": "D11",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Fishing_Away_Gains"),
            "bonus": 2,
            "displayName": "Bloach Card",
            "category": "Medium Resources",
            "order": 13
        }),
        new CardBase(61, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 8,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Fish5",
            "id": "F20",
            "tierRequirement": 8,
            "effect": new GameText("+{%_Total_Fishing_Efficiency"),
            "bonus": 8,
            "displayName": "Skelefish Card",
            "category": "Medium Resources",
            "order": 14
        }),
        new CardBase(62, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Fish6",
            "id": "F21",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Fishing_Speed"),
            "bonus": 4,
            "displayName": "Sand Shark Card",
            "category": "Medium Resources",
            "order": 15
        }),
        new CardBase(63, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Fish7",
            "id": "F22",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Fishing_EXP"),
            "bonus": 10,
            "displayName": "Manta Ray Card",
            "category": "Medium Resources",
            "order": 16
        }),
        new CardBase(64, <CardModel>{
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
            "monster": "Fish8",
            "id": "F23",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Fishing_Away_Gains"),
            "bonus": 3,
            "displayName": "Kraken Card",
            "category": "Medium Resources",
            "order": 17
        }),
        new CardBase(65, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Bug3",
            "id": "D10",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Catching_EXP"),
            "bonus": 5,
            "displayName": "Sentient Cereal Card",
            "category": "Medium Resources",
            "order": 18
        }),
        new CardBase(66, <CardModel>{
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
            "monster": "Bug4",
            "id": "D9",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Catching_Away_Gains"),
            "bonus": 2,
            "displayName": "Fruitfly Card",
            "category": "Medium Resources",
            "order": 19
        }),
        new CardBase(67, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 7,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Bug5",
            "id": "F8",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Total_Catching_Efficiency"),
            "bonus": 7,
            "displayName": "Mosquisnow Card",
            "category": "Medium Resources",
            "order": 20
        }),
        new CardBase(68, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Bug6",
            "id": "F9",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Catching_Away_Gains"),
            "bonus": 2.5,
            "displayName": "Flycicle Card",
            "category": "Medium Resources",
            "order": 21
        }),
        new CardBase(69, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 8,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Bug7",
            "id": "F14",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Total_Catching_Efficiency"),
            "bonus": 8,
            "displayName": "Worker Bee Card",
            "category": "Medium Resources",
            "order": 22
        }),
        new CardBase(70, <CardModel>{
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
            "monster": "SoulCard1",
            "id": "D17",
            "tierRequirement": 3,
            "effect": new GameText("+{%_Defence_from_Equipment"),
            "bonus": 3,
            "displayName": "Forest Soul Card",
            "category": "Medium Resources",
            "order": 23
        }),
        new CardBase(71, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "SoulCard2",
            "id": "D18",
            "tierRequirement": 3,
            "effect": new GameText("+{_Starting_Pts_in_Worship"),
            "bonus": 4,
            "displayName": "Dune Soul Card",
            "category": "Medium Resources",
            "order": 24
        }),
        new CardBase(72, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 6,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "SoulCard3",
            "id": "F3",
            "tierRequirement": 3,
            "effect": new GameText("+{_Starting_Pts_in_Worship"),
            "bonus": 6,
            "displayName": "Rooted Soul Card",
            "category": "Medium Resources",
            "order": 25
        }),
        new CardBase(73, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 7,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "SoulCard4",
            "id": "F10",
            "tierRequirement": 4,
            "effect": new GameText("+{%_Max_Charge"),
            "bonus": 7,
            "displayName": "Frigid Soul Card",
            "category": "Medium Resources",
            "order": 26
        }),
        new CardBase(74, <CardModel>{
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
            "monster": "CritterCard1",
            "id": "D19",
            "tierRequirement": 4,
            "effect": new GameText("+{%_Shiny_Critter_Chance"),
            "bonus": 3,
            "displayName": "Froge Card",
            "category": "Medium Resources",
            "order": 27
        }),
        new CardBase(75, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "CritterCard2",
            "id": "D20",
            "tierRequirement": 4,
            "effect": new GameText("+{%_Trapping_Efficiency"),
            "bonus": 5,
            "displayName": "Crabbo Card",
            "category": "Medium Resources",
            "order": 28
        }),
        new CardBase(76, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "CritterCard3",
            "id": "D21",
            "tierRequirement": 4,
            "effect": new GameText("+{%_Trapping_EXP"),
            "bonus": 5,
            "displayName": "Scorpie Card",
            "category": "Medium Resources",
            "order": 29
        }),
        new CardBase(77, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "CritterCard4",
            "id": "F4",
            "tierRequirement": 4,
            "effect": new GameText("+{%_Shiny_Critter_Chance"),
            "bonus": 5,
            "displayName": "Mousey Card",
            "category": "Medium Resources",
            "order": 30
        }),
        new CardBase(78, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1.25,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "CritterCard5",
            "id": "F5",
            "tierRequirement": 4,
            "effect": new GameText("+{%_EXP_from_monsters"),
            "bonus": 1.25,
            "displayName": "Owlio Card",
            "category": "Medium Resources",
            "order": 31
        }),
        new CardBase(79, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Medium Resources",
            "order": 32
        }),
        new CardBase(80, <CardModel>{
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
            "monster": "sheep",
            "id": "E0",
            "tierRequirement": 11,
            "effect": new GameText("+{%_Defence_from_Equipment"),
            "bonus": 3,
            "displayName": "Sheepie Card",
            "category": "Frostbite Tundra",
            "order": 1
        }),
        new CardBase(81, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 7,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "flake",
            "id": "E1",
            "tierRequirement": 12,
            "effect": new GameText("+{_Base_STR"),
            "bonus": 7,
            "displayName": "Frost Flake Card",
            "category": "Frostbite Tundra",
            "order": 2
        }),
        new CardBase(82, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 9,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "stache",
            "id": "E2",
            "tierRequirement": 13,
            "effect": new GameText("+{%_Card_Drop_Chance"),
            "bonus": 9,
            "displayName": "Sir Stache Card",
            "category": "Frostbite Tundra",
            "order": 3
        }),
        new CardBase(83, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 7,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "bloque",
            "id": "E3",
            "tierRequirement": 14,
            "effect": new GameText("+{_Base_AGI"),
            "bonus": 7,
            "displayName": "Bloque Card",
            "category": "Frostbite Tundra",
            "order": 4
        }),
        new CardBase(84, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "mamoth",
            "id": "E4",
            "tierRequirement": 15,
            "effect": new GameText("+{%_Total_HP"),
            "bonus": 3.5,
            "displayName": "Mamooth Card",
            "category": "Frostbite Tundra",
            "order": 5
        }),
        new CardBase(85, <CardModel>{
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
            "monster": "snowball",
            "id": "E5",
            "tierRequirement": 15,
            "effect": new GameText("+{%_Total_Damage"),
            "bonus": 3,
            "displayName": "Snowman Card",
            "category": "Frostbite Tundra",
            "order": 6
        }),
        new CardBase(86, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 7,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "penguin",
            "id": "E6",
            "tierRequirement": 15,
            "effect": new GameText("+{_Base_WIS"),
            "bonus": 7,
            "displayName": "Penguin Card",
            "category": "Frostbite Tundra",
            "order": 7
        }),
        new CardBase(87, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "thermostat",
            "id": "E7",
            "tierRequirement": 15,
            "effect": new GameText("+{%_Critical_Damage"),
            "bonus": 4,
            "displayName": "Thermister Card",
            "category": "Frostbite Tundra",
            "order": 8
        }),
        new CardBase(88, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 7,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "glass",
            "id": "E8",
            "tierRequirement": 17,
            "effect": new GameText("+{_Base_LUK"),
            "bonus": 7,
            "displayName": "Quenchie Card",
            "category": "Frostbite Tundra",
            "order": 9
        }),
        new CardBase(89, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "snakeB",
            "id": "E9",
            "tierRequirement": 17,
            "effect": new GameText("+{%_MP_regen_rate"),
            "bonus": 5,
            "displayName": "Cryosnake Card",
            "category": "Frostbite Tundra",
            "order": 10
        }),
        new CardBase(90, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "speaker",
            "id": "E10",
            "tierRequirement": 17,
            "effect": new GameText("+{%_Total_Drop_Rate"),
            "bonus": 3.5,
            "displayName": "Bop Box Card",
            "category": "Frostbite Tundra",
            "order": 11
        }),
        new CardBase(91, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "eye",
            "id": "E11",
            "tierRequirement": 17,
            "effect": new GameText("+{%_Total_Accuracy"),
            "bonus": 5,
            "displayName": "Neyeptune Card",
            "category": "Frostbite Tundra",
            "order": 12
        }),
        new CardBase(92, <CardModel>{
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
            "monster": "ram",
            "id": "E14",
            "tierRequirement": 20,
            "effect": new GameText("+{_Weapon_Power"),
            "bonus": 2,
            "displayName": "Dedotated Ram Card",
            "category": "Frostbite Tundra",
            "order": 13
        }),
        new CardBase(93, <CardModel>{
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
            "monster": "skele",
            "id": "E12",
            "tierRequirement": 15,
            "effect": new GameText("+{%_Critical_Chance"),
            "bonus": 1,
            "displayName": "Xylobone Card",
            "category": "Frostbite Tundra",
            "order": 14
        }),
        new CardBase(94, <CardModel>{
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
            "monster": "skele2",
            "id": "E13",
            "tierRequirement": 15,
            "effect": new GameText("+{%_Total_Damage"),
            "bonus": 3,
            "displayName": "Bloodbone Card",
            "category": "Frostbite Tundra",
            "order": 15
        }),
        new CardBase(95, <CardModel>{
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
            "monster": "Crystal2",
            "id": "E15",
            "tierRequirement": 10,
            "effect": new GameText("+{%_EXP_from_monsters"),
            "bonus": 3,
            "displayName": "Crystal Cattle Card",
            "category": "Frostbite Tundra",
            "order": 16
        }),
        new CardBase(96, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 8,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Starfire",
            "id": "F16",
            "tierRequirement": 12,
            "effect": new GameText("+{%_Mining_EXP"),
            "bonus": 8,
            "displayName": "Starfire Ore Card",
            "category": "Hard Resources",
            "order": 1
        }),
        new CardBase(97, <CardModel>{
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
            "monster": "Dreadlo",
            "id": "F29",
            "tierRequirement": 15,
            "effect": new GameText("+{%_Mining_Away_Gains"),
            "bonus": 3,
            "displayName": "Dreadlo Ore Card",
            "category": "Hard Resources",
            "order": 2
        }),
        new CardBase(98, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 30,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Godshard",
            "id": "F39",
            "tierRequirement": 400,
            "effect": new GameText("+{%_Forge_Cap_and_SPD_(Passive)"),
            "bonus": 30,
            "displayName": "Godshard Ore Card",
            "category": "Hard Resources",
            "order": 3
        }),
        new CardBase(99, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Prehistrium",
            "id": "F44",
            "tierRequirement": 5000,
            "effect": new GameText("+{%_Mining_Away_Gains"),
            "bonus": 5,
            "displayName": "Prehistrium Ore Card",
            "category": "Hard Resources",
            "order": 4
        }),
        new CardBase(100, <CardModel>{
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
            "monster": "Tree9",
            "id": "F24",
            "tierRequirement": 12,
            "effect": new GameText("+{%_Choppin_Away_Gains"),
            "bonus": 3,
            "displayName": "Maple Logs Card",
            "category": "Hard Resources",
            "order": 5
        }),
        new CardBase(101, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 8,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Tree10",
            "id": "F25",
            "tierRequirement": 15,
            "effect": new GameText("+{%_Choppin_Speed"),
            "bonus": 8,
            "displayName": "Dandielogs Card",
            "category": "Hard Resources",
            "order": 6
        }),
        new CardBase(102, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Tree12",
            "id": "F34",
            "tierRequirement": 15,
            "effect": new GameText("+{%_Total_Choppin_Efficiency"),
            "bonus": 10,
            "displayName": "Bamboo Logs Card",
            "category": "Hard Resources",
            "order": 7
        }),
        new CardBase(103, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Tree13",
            "id": "F35",
            "tierRequirement": 15,
            "effect": new GameText("+{%_Choppin_Away_Gains"),
            "bonus": 4,
            "displayName": "Effervescent Logs Card",
            "category": "Hard Resources",
            "order": 8
        }),
        new CardBase(104, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Tree14",
            "id": "F40",
            "tierRequirement": 1000,
            "effect": new GameText("+{%_Choppin_Away_Gains"),
            "bonus": 5,
            "displayName": "Seaweed Logs Card",
            "category": "Hard Resources",
            "order": 9
        }),
        new CardBase(105, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 15,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Fish9",
            "id": "F30",
            "tierRequirement": 15,
            "effect": new GameText("+{%_Fishing_EXP"),
            "bonus": 15,
            "displayName": "Icefish Card",
            "category": "Hard Resources",
            "order": 10
        }),
        new CardBase(106, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 12,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Fish10",
            "id": "F31",
            "tierRequirement": 18,
            "effect": new GameText("+{%_Total_Fishing_Efficiency"),
            "bonus": 12,
            "displayName": "Shellfish Card",
            "category": "Hard Resources",
            "order": 11
        }),
        new CardBase(107, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Fish11",
            "id": "F32",
            "tierRequirement": 24,
            "effect": new GameText("+{%_Fishing_Away_Gains"),
            "bonus": 3.5,
            "displayName": "Jumbo Shrimp Card",
            "category": "Hard Resources",
            "order": 12
        }),
        new CardBase(108, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 7,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Fish12",
            "id": "F33",
            "tierRequirement": 30,
            "effect": new GameText("+{%_Fishing_Speed"),
            "bonus": 7,
            "displayName": "Caulifish Card",
            "category": "Hard Resources",
            "order": 13
        }),
        new CardBase(109, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Bug8",
            "id": "F15",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Catching_Speed"),
            "bonus": 4,
            "displayName": "Fairy Card",
            "category": "Hard Resources",
            "order": 14
        }),
        new CardBase(110, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Bug9",
            "id": "F26",
            "tierRequirement": 12,
            "effect": new GameText("+{%_Total_Catching_Efficiency"),
            "bonus": 10,
            "displayName": "Scarab Card",
            "category": "Hard Resources",
            "order": 15
        }),
        new CardBase(111, <CardModel>{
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
            "monster": "Bug10",
            "id": "F27",
            "tierRequirement": 15,
            "effect": new GameText("+{%_Catching_Away_Gains"),
            "bonus": 3,
            "displayName": "Dust Mote Card",
            "category": "Hard Resources",
            "order": 16
        }),
        new CardBase(112, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Bug12",
            "id": "F37",
            "tierRequirement": 15,
            "effect": new GameText("+{%_Total_Catching_Efficiency"),
            "bonus": 5,
            "displayName": "Ladybug Card",
            "category": "Hard Resources",
            "order": 17
        }),
        new CardBase(113, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Bug13",
            "id": "F38",
            "tierRequirement": 15,
            "effect": new GameText("+{%_Catching_Speed"),
            "bonus": 5,
            "displayName": "Firefly Card",
            "category": "Hard Resources",
            "order": 18
        }),
        new CardBase(114, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 8,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Bug14",
            "id": "F46",
            "tierRequirement": 1000,
            "effect": new GameText("+{%_Total_Catching_Efficiency"),
            "bonus": 8,
            "displayName": "Fractal Fly Card",
            "category": "Hard Resources",
            "order": 19
        }),
        new CardBase(115, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 6,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "CritterCard6",
            "id": "F6",
            "tierRequirement": 5,
            "effect": new GameText("+{%_Shiny_Critter_Chance"),
            "bonus": 6,
            "displayName": "Pingy Card",
            "category": "Hard Resources",
            "order": 20
        }),
        new CardBase(116, <CardModel>{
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
            "monster": "CritterCard7",
            "id": "F7",
            "tierRequirement": 6,
            "effect": new GameText("+{%_Skill_AFK_gain_rate"),
            "bonus": 1,
            "displayName": "Bunny Card",
            "category": "Hard Resources",
            "order": 21
        }),
        new CardBase(117, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 7,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "CritterCard8",
            "id": "F17",
            "tierRequirement": 7,
            "effect": new GameText("+{%_Trapping_Efficiency"),
            "bonus": 7,
            "displayName": "Dung Beat Card",
            "category": "Hard Resources",
            "order": 22
        }),
        new CardBase(118, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 8,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "CritterCard9",
            "id": "F18",
            "tierRequirement": 9,
            "effect": new GameText("+{%_Trapping_EXP"),
            "bonus": 8,
            "displayName": "Honker Card",
            "category": "Hard Resources",
            "order": 23
        }),
        new CardBase(119, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 8,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "CritterCard10",
            "id": "F19",
            "tierRequirement": 12,
            "effect": new GameText("+{%_Shiny_Critter_Chance"),
            "bonus": 8,
            "displayName": "Blobfish Card",
            "category": "Hard Resources",
            "order": 24
        }),
        new CardBase(120, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 15,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "CritterCard11",
            "id": "F47",
            "tierRequirement": 50,
            "effect": new GameText("+{%_Shiny_Critter_Chance"),
            "bonus": 15,
            "displayName": "Tuttle Card",
            "category": "Hard Resources",
            "order": 25
        }),
        new CardBase(121, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "SoulCard5",
            "id": "F11",
            "tierRequirement": 5,
            "effect": new GameText("+{%_Charge_Rate"),
            "bonus": 5,
            "displayName": "Squishy Soul Card",
            "category": "Hard Resources",
            "order": 26
        }),
        new CardBase(122, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "SoulCard6",
            "id": "F28",
            "tierRequirement": 7,
            "effect": new GameText("+{%_Max_Charge"),
            "bonus": 10,
            "displayName": "Oozie Soul Card",
            "category": "Hard Resources",
            "order": 27
        }),
        new CardBase(123, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 7,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "SoulCard7",
            "id": "F36",
            "tierRequirement": 7,
            "effect": new GameText("+{%_Charge_Rate"),
            "bonus": 7,
            "displayName": "Breezy Soul Card",
            "category": "Hard Resources",
            "order": 28
        }),
        new CardBase(124, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 50,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "SoulCard8",
            "id": "F45",
            "tierRequirement": 250,
            "effect": new GameText("+{_Starting_Pts_in_Worship"),
            "bonus": 50,
            "displayName": "Deepsea Soul Card",
            "category": "Hard Resources",
            "order": 29
        }),
        new CardBase(125, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "SpelunkingCard0",
            "id": "F41",
            "tierRequirement": 100,
            "effect": new GameText("+{%_Spelunking_EXP"),
            "bonus": 4,
            "displayName": "Fearful Tunnel Card",
            "category": "Hard Resources",
            "order": 30
        }),
        new CardBase(126, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 8,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "SpelunkingCard1",
            "id": "F42",
            "tierRequirement": 300,
            "effect": new GameText("+{%_Spelunking_Efficiency"),
            "bonus": 8,
            "displayName": "Decaying Crevasse Card",
            "category": "Hard Resources",
            "order": 31
        }),
        new CardBase(127, <CardModel>{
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
            "monster": "SpelunkingCard2",
            "id": "F43",
            "tierRequirement": 3000,
            "effect": new GameText("+{%_Spelunking_AFK_Gain"),
            "bonus": 2,
            "displayName": "Buried Church Card",
            "category": "Hard Resources",
            "order": 32
        }),
        new CardBase(128, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 8,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "SpelunkingCard3",
            "id": "F48",
            "tierRequirement": 40000,
            "effect": new GameText("+{%_Spelunking_EXP"),
            "bonus": 8,
            "displayName": "One Way Opening Card",
            "category": "Hard Resources",
            "order": 33
        }),
        new CardBase(129, <CardModel>{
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
            "monster": "SpelunkingCard4",
            "id": "F49",
            "tierRequirement": 150000,
            "effect": new GameText("+{%_Spelunking_AFK_Gain"),
            "bonus": 2,
            "displayName": "Plunder Cranny Card",
            "category": "Hard Resources",
            "order": 34
        }),
        new CardBase(130, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 15,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "SpelunkingCard5",
            "id": "F50",
            "tierRequirement": 2500000,
            "effect": new GameText("+{%_Spelunking_EXP"),
            "bonus": 15,
            "displayName": "Kelp Forest Card",
            "category": "Hard Resources",
            "order": 35
        }),
        new CardBase(131, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 30,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "SpelunkingCard6",
            "id": "F51",
            "tierRequirement": 4000000,
            "effect": new GameText("+{%_Spelunking_EXP"),
            "bonus": 30,
            "displayName": "Burned Tunnel Card",
            "category": "Hard Resources",
            "order": 36
        }),
        new CardBase(132, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Hard Resources",
            "order": 37
        }),
        new CardBase(133, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Hard Resources",
            "order": 38
        }),
        new CardBase(134, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Hard Resources",
            "order": 39
        }),
        new CardBase(135, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Hard Resources",
            "order": 40
        }),
        new CardBase(136, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 8,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "mushP",
            "id": "G1",
            "tierRequirement": 15,
            "effect": new GameText("+{%_Money_from_Monsters"),
            "bonus": 8,
            "displayName": "Purp Mushroom Card",
            "category": "Hyperion Nebula",
            "order": 1
        }),
        new CardBase(137, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w4a2",
            "id": "G2",
            "tierRequirement": 17,
            "effect": new GameText("+{%_Breeding_EXP_(Passive)"),
            "bonus": 5,
            "displayName": "TV Card",
            "category": "Hyperion Nebula",
            "order": 2
        }),
        new CardBase(138, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w4a3",
            "id": "G3",
            "tierRequirement": 18,
            "effect": new GameText("+{%_Defence_from_Equipment"),
            "bonus": 4,
            "displayName": "Donut Card",
            "category": "Hyperion Nebula",
            "order": 3
        }),
        new CardBase(139, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 15,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "demonP",
            "id": "G4",
            "tierRequirement": 19,
            "effect": new GameText("+{%_Crystal_Mob_Spawn_Chance"),
            "bonus": 15,
            "displayName": "Demon Genie Card",
            "category": "Hyperion Nebula",
            "order": 4
        }),
        new CardBase(140, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w4b2",
            "id": "G6",
            "tierRequirement": 20,
            "effect": new GameText("+{_Star_Talent_Pts_(Passive)"),
            "bonus": 5,
            "displayName": "Soda Can Card",
            "category": "Hyperion Nebula",
            "order": 5
        }),
        new CardBase(141, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 12,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w4b1",
            "id": "G5",
            "tierRequirement": 21,
            "effect": new GameText("+{_Base_WIS"),
            "bonus": 12,
            "displayName": "Flying Worm Card",
            "category": "Hyperion Nebula",
            "order": 6
        }),
        new CardBase(142, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w4b3",
            "id": "G7",
            "tierRequirement": 22,
            "effect": new GameText("+{%_Lab_EXP_gain"),
            "bonus": 4,
            "displayName": "Gelatinous Cuboid Card",
            "category": "Hyperion Nebula",
            "order": 7
        }),
        new CardBase(143, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w4b4",
            "id": "G8",
            "tierRequirement": 23,
            "effect": new GameText("+{_Weapon_Power"),
            "bonus": 2.5,
            "displayName": "Choccie Card",
            "category": "Hyperion Nebula",
            "order": 8
        }),
        new CardBase(144, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 12,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w4b5",
            "id": "G9",
            "tierRequirement": 24,
            "effect": new GameText("+{_Base_AGI"),
            "bonus": 12,
            "displayName": "Biggole Wurm Card",
            "category": "Hyperion Nebula",
            "order": 9
        }),
        new CardBase(145, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w4c1",
            "id": "G10",
            "tierRequirement": 26,
            "effect": new GameText("+{%_Multikill_per_tier"),
            "bonus": 1.5,
            "displayName": "Clammie Card",
            "category": "Hyperion Nebula",
            "order": 10
        }),
        new CardBase(146, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 12,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w4c2",
            "id": "G11",
            "tierRequirement": 27,
            "effect": new GameText("+{_Base_STR"),
            "bonus": 12,
            "displayName": "Octodar Card",
            "category": "Hyperion Nebula",
            "order": 11
        }),
        new CardBase(147, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w4c3",
            "id": "G12",
            "tierRequirement": 28,
            "effect": new GameText("+{%_Critical_Chance_(Passive)"),
            "bonus": 1.5,
            "displayName": "Flombeige Card",
            "category": "Hyperion Nebula",
            "order": 12
        }),
        new CardBase(148, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 0.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w4c4",
            "id": "G13",
            "tierRequirement": 30,
            "effect": new GameText("+{%_All_Stat"),
            "bonus": 0.5,
            "displayName": "Stilted Seeker Card",
            "category": "Hyperion Nebula",
            "order": 13
        }),
        new CardBase(149, <CardModel>{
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
            "monster": "Crystal3",
            "id": "G14",
            "tierRequirement": 10,
            "effect": new GameText("+{px_Line_Width_(Passive)"),
            "bonus": 2,
            "displayName": "Crystal Custard Card",
            "category": "Hyperion Nebula",
            "order": 14
        }),
        new CardBase(150, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Base_HP"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Hyperion Nebula",
            "order": 15
        }),
        new CardBase(151, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Base_HP"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Hyperion Nebula",
            "order": 16
        }),
        new CardBase(152, <CardModel>{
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
            "monster": "w5a1",
            "id": "H1",
            "tierRequirement": 25,
            "effect": new GameText("+{%_Multikill_per_tier"),
            "bonus": 2,
            "displayName": "Suggma Card",
            "category": "Smolderin' Plateau",
            "order": 1
        }),
        new CardBase(153, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w5a2",
            "id": "H2",
            "tierRequirement": 28,
            "effect": new GameText("+{%_Defence_from_Equipment"),
            "bonus": 5,
            "displayName": "Maccie Card",
            "category": "Smolderin' Plateau",
            "order": 2
        }),
        new CardBase(154, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 6,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w5a3",
            "id": "H3",
            "tierRequirement": 32,
            "effect": new GameText("+{%_Total_Drop_Rate"),
            "bonus": 6,
            "displayName": "Mister Brightside Card",
            "category": "Smolderin' Plateau",
            "order": 3
        }),
        new CardBase(155, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w5a4",
            "id": "H4",
            "tierRequirement": 35,
            "effect": new GameText("+{%_Skill_EXP_(Passive)"),
            "bonus": 5,
            "displayName": "Cheese Nub Card",
            "category": "Smolderin' Plateau",
            "order": 4
        }),
        new CardBase(156, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 6,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w5a5",
            "id": "H5",
            "tierRequirement": 45,
            "effect": new GameText("+{%_Divinity_EXP_(Passive)"),
            "bonus": 6,
            "displayName": "Stiltmole Card",
            "category": "Smolderin' Plateau",
            "order": 5
        }),
        new CardBase(157, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 7,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w5b1",
            "id": "H6",
            "tierRequirement": 48,
            "effect": new GameText("+{%_Money_from_mobs_(Passive)"),
            "bonus": 7,
            "displayName": "Molti Card",
            "category": "Smolderin' Plateau",
            "order": 6
        }),
        new CardBase(158, <CardModel>{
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
            "monster": "w5b2",
            "id": "H7",
            "tierRequirement": 52,
            "effect": new GameText("+{_Weapon_Power_(Passive)"),
            "bonus": 1,
            "displayName": "Purgatory Stalker Card",
            "category": "Smolderin' Plateau",
            "order": 7
        }),
        new CardBase(159, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w5b3",
            "id": "H8",
            "tierRequirement": 60,
            "effect": new GameText("+{%_Total_Damage"),
            "bonus": 4.5,
            "displayName": "Citringe Card",
            "category": "Smolderin' Plateau",
            "order": 8
        }),
        new CardBase(160, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w5b4",
            "id": "H9",
            "tierRequirement": 65,
            "effect": new GameText("+{%_EXP_from_monsters"),
            "bonus": 4,
            "displayName": "Lampar Card",
            "category": "Smolderin' Plateau",
            "order": 9
        }),
        new CardBase(161, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 15,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w5b5",
            "id": "H10",
            "tierRequirement": 70,
            "effect": new GameText("+{_Base_LUK"),
            "bonus": 15,
            "displayName": "Fire Spirit Card",
            "category": "Smolderin' Plateau",
            "order": 10
        }),
        new CardBase(162, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 6,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w5b6",
            "id": "H11",
            "tierRequirement": 75,
            "effect": new GameText("+{%_Mining_Speed"),
            "bonus": 6,
            "displayName": "Biggole Mole Card",
            "category": "Smolderin' Plateau",
            "order": 11
        }),
        new CardBase(163, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w5c1",
            "id": "H12",
            "tierRequirement": 80,
            "effect": new GameText("+{%_Sailing_Speed_(Passive)"),
            "bonus": 4,
            "displayName": "Crawler Card",
            "category": "Smolderin' Plateau",
            "order": 12
        }),
        new CardBase(164, <CardModel>{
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
            "monster": "w5c2",
            "id": "H13",
            "tierRequirement": 100,
            "effect": new GameText("+{%_All_Stat"),
            "bonus": 1,
            "displayName": "Tremor Wurm Card",
            "category": "Smolderin' Plateau",
            "order": 13
        }),
        new CardBase(165, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "caveB",
            "id": "H15",
            "tierRequirement": 5000,
            "effect": new GameText("+{%_Villager_EXP_(Passive)"),
            "bonus": 4,
            "displayName": "Gloomie Mushroom Card",
            "category": "Smolderin' Plateau",
            "order": 14
        }),
        new CardBase(166, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "caveC",
            "id": "H16",
            "tierRequirement": 10000,
            "effect": new GameText("+{%_Total_Drop_Rate_(Passive)"),
            "bonus": 4,
            "displayName": "Ancient Golem Card",
            "category": "Smolderin' Plateau",
            "order": 15
        }),
        new CardBase(167, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 6,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "caveD",
            "id": "H17",
            "tierRequirement": 1000000,
            "effect": new GameText("+{%_Total_Drop_Rate_(Passive)"),
            "bonus": 6,
            "displayName": "Crystal Glunko Card",
            "category": "Smolderin' Plateau",
            "order": 16
        }),
        new CardBase(168, <CardModel>{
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
            "monster": "Crystal4",
            "id": "H14",
            "tierRequirement": 15,
            "effect": new GameText("+{%_Skill_Efficncy_(Passive)"),
            "bonus": 3,
            "displayName": "Crystal Capybara Card",
            "category": "Smolderin' Plateau",
            "order": 17
        }),
        new CardBase(169, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Base_HP"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Smolderin' Plateau",
            "order": 18
        }),
        new CardBase(170, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Base_HP"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Smolderin' Plateau",
            "order": 19
        }),
        new CardBase(171, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Base_HP"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Smolderin' Plateau",
            "order": 20
        }),
        new CardBase(172, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Base_HP"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Smolderin' Plateau",
            "order": 21
        }),
        new CardBase(173, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Base_HP"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Smolderin' Plateau",
            "order": 22
        }),
        new CardBase(174, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Base_HP"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Smolderin' Plateau",
            "order": 23
        }),
        new CardBase(175, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Base_HP"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Smolderin' Plateau",
            "order": 24
        }),
        new CardBase(176, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w6a1",
            "id": "I1",
            "tierRequirement": 50,
            "effect": new GameText("+{%_Total_Damage"),
            "bonus": 5,
            "displayName": "Sprout Spirit Card",
            "category": "Spirited Valley",
            "order": 1
        }),
        new CardBase(177, <CardModel>{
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
            "monster": "w6a2",
            "id": "I2",
            "tierRequirement": 60,
            "effect": new GameText("+{%_DEF_from_Equips_(Passive)"),
            "bonus": 3,
            "displayName": "Ricecake Card",
            "category": "Spirited Valley",
            "order": 2
        }),
        new CardBase(178, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w6a3",
            "id": "I3",
            "tierRequirement": 75,
            "effect": new GameText("+{%_All_Stat"),
            "bonus": 1.5,
            "displayName": "River Spirit Card",
            "category": "Spirited Valley",
            "order": 3
        }),
        new CardBase(179, <CardModel>{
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
            "monster": "w6a4",
            "id": "I4",
            "tierRequirement": 85,
            "effect": new GameText("+{%_Sneaking_EXP_(Passive)"),
            "bonus": 3,
            "displayName": "Baby Troll Card",
            "category": "Spirited Valley",
            "order": 4
        }),
        new CardBase(180, <CardModel>{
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
            "monster": "w6a5",
            "id": "I5",
            "tierRequirement": 100,
            "effect": new GameText("+{%_Multikill_per_tier"),
            "bonus": 3,
            "displayName": "Woodlin Spirit Card",
            "category": "Spirited Valley",
            "order": 5
        }),
        new CardBase(181, <CardModel>{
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
            "monster": "w6b1",
            "id": "I6",
            "tierRequirement": 150,
            "effect": new GameText("+{%_Summoning_EXP_(Passive)"),
            "bonus": 3,
            "displayName": "Bamboo Spirit Card",
            "category": "Spirited Valley",
            "order": 6
        }),
        new CardBase(182, <CardModel>{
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
            "monster": "w6b2",
            "id": "I7",
            "tierRequirement": 170,
            "effect": new GameText("+{%_Farming_EXP_(Passive)"),
            "bonus": 2,
            "displayName": "Lantern Spirit Card",
            "category": "Spirited Valley",
            "order": 7
        }),
        new CardBase(183, <CardModel>{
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
            "monster": "w6b3",
            "id": "I8",
            "tierRequirement": 200,
            "effect": new GameText("+{%_Skill_AFK_gain_rate"),
            "bonus": 2,
            "displayName": "Mama Troll Card",
            "category": "Spirited Valley",
            "order": 8
        }),
        new CardBase(184, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w6b4",
            "id": "I9",
            "tierRequirement": 250,
            "effect": new GameText("+{%_Jade_Coin_gain_(Passive)"),
            "bonus": 4,
            "displayName": "Leek Spirit Card",
            "category": "Spirited Valley",
            "order": 9
        }),
        new CardBase(185, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w6c1",
            "id": "I10",
            "tierRequirement": 400,
            "effect": new GameText("+{%_Cooking_Spd_Multi_(Passive)"),
            "bonus": 5,
            "displayName": "Ceramic Spirit Card",
            "category": "Spirited Valley",
            "order": 10
        }),
        new CardBase(186, <CardModel>{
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
            "monster": "w6c2",
            "id": "I11",
            "tierRequirement": 500,
            "effect": new GameText("+{_Base_LUK"),
            "bonus": 20,
            "displayName": "Skydoggie Spirit Card",
            "category": "Spirited Valley",
            "order": 11
        }),
        new CardBase(187, <CardModel>{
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
            "monster": "w6d1",
            "id": "I12",
            "tierRequirement": 900,
            "effect": new GameText("+{%_Fighting_AFK_(Passive)"),
            "bonus": 1,
            "displayName": "Royal Egg Card",
            "category": "Spirited Valley",
            "order": 12
        }),
        new CardBase(188, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 8,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w6d2",
            "id": "I13",
            "tierRequirement": 1300,
            "effect": new GameText("+{%_Total_Drop_Rate"),
            "bonus": 8,
            "displayName": "Minichief Spirit Card",
            "category": "Spirited Valley",
            "order": 13
        }),
        new CardBase(189, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w6d3",
            "id": "I14",
            "tierRequirement": 2500,
            "effect": new GameText("+{%_All_AFK_Gains(Passive)"),
            "bonus": 1.5,
            "displayName": "Samurai Guardian Card",
            "category": "Spirited Valley",
            "order": 14
        }),
        new CardBase(190, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Crystal5",
            "id": "I15",
            "tierRequirement": 5000,
            "effect": new GameText("+{%_Sneaking_Stealth_(Passive)"),
            "bonus": 4,
            "displayName": "Crystal Candalight Card",
            "category": "Spirited Valley",
            "order": 15
        }),
        new CardBase(191, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Base_HP"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Spirited Valley",
            "order": 16
        }),
        new CardBase(192, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 7,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w7a1",
            "id": "J1",
            "tierRequirement": 5000,
            "effect": new GameText("+{%_Spelunking_Efficiency"),
            "bonus": 7,
            "displayName": "Equinox Broadbass Card",
            "category": "Shimmerfin Deep",
            "order": 1
        }),
        new CardBase(193, <CardModel>{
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
            "monster": "w7a2",
            "id": "J2",
            "tierRequirement": 7000,
            "effect": new GameText("+{%_Total_Damage_Multi"),
            "bonus": 3,
            "displayName": "Doodlefish Card",
            "category": "Shimmerfin Deep",
            "order": 2
        }),
        new CardBase(194, <CardModel>{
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
            "monster": "w7a3",
            "id": "J3",
            "tierRequirement": 8500,
            "effect": new GameText("+{%_Class_EXP_Multi"),
            "bonus": 3,
            "displayName": "Eamsy Earl Card",
            "category": "Shimmerfin Deep",
            "order": 3
        }),
        new CardBase(195, <CardModel>{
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
            "monster": "w7a4",
            "id": "J4",
            "tierRequirement": 11000,
            "effect": new GameText("+{%_Spelunking_AFK_Gain"),
            "bonus": 3,
            "displayName": "Shellslug Card",
            "category": "Shimmerfin Deep",
            "order": 4
        }),
        new CardBase(196, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w7a5",
            "id": "J5",
            "tierRequirement": 15000,
            "effect": new GameText("+{%_Spelunk_POW_(Passive)"),
            "bonus": 4,
            "displayName": "Balloonfish Card",
            "category": "Shimmerfin Deep",
            "order": 5
        }),
        new CardBase(197, <CardModel>{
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
            "monster": "w7a6",
            "id": "J6",
            "tierRequirement": 25000,
            "effect": new GameText("+{%_Spelunking_EXP"),
            "bonus": 3,
            "displayName": "Noble Clam Card",
            "category": "Shimmerfin Deep",
            "order": 6
        }),
        new CardBase(198, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w7a7",
            "id": "J7",
            "tierRequirement": 35000,
            "effect": new GameText("+{%_Spelunk_Amber_(Passive)"),
            "bonus": 5,
            "displayName": "Litterfish Card",
            "category": "Shimmerfin Deep",
            "order": 7
        }),
        new CardBase(199, <CardModel>{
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
            "monster": "w7a8",
            "id": "J8",
            "tierRequirement": 65000,
            "effect": new GameText("+{%_Class_EXP_Multi"),
            "bonus": 3,
            "displayName": "Pufferblob Card",
            "category": "Shimmerfin Deep",
            "order": 8
        }),
        new CardBase(200, <CardModel>{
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
            "monster": "w7a9",
            "id": "J9",
            "tierRequirement": 100000,
            "effect": new GameText("+{%_Daily_Coral_(Passive)"),
            "bonus": 2,
            "displayName": "Demonblub Card",
            "category": "Shimmerfin Deep",
            "order": 9
        }),
        new CardBase(201, <CardModel>{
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
            "monster": "w7a10",
            "id": "J10",
            "tierRequirement": 150000,
            "effect": new GameText("+{%_Stamina_Regen_(Passive)"),
            "bonus": 2,
            "displayName": "Spearfish Card",
            "category": "Shimmerfin Deep",
            "order": 10
        }),
        new CardBase(202, <CardModel>{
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
            "monster": "w7a11",
            "id": "J11",
            "tierRequirement": 250000,
            "effect": new GameText("+{%_Gallery_Bonus_(Passive)"),
            "bonus": 1,
            "displayName": "Coralcave Crab Card",
            "category": "Shimmerfin Deep",
            "order": 11
        }),
        new CardBase(203, <CardModel>{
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
            "monster": "w7a12",
            "id": "J12",
            "tierRequirement": 400000,
            "effect": new GameText("+{%_Drop_Rate_Multi"),
            "bonus": 1,
            "displayName": "Coralcave Guardian Card",
            "category": "Shimmerfin Deep",
            "order": 12
        }),
        new CardBase(204, <CardModel>{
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
            "monster": "w7b1",
            "id": "J13",
            "tierRequirement": 100000,
            "effect": new GameText("+{%_Research_EXP_(Passive)"),
            "bonus": 1,
            "displayName": "Trench Fish Card",
            "category": "Shimmerfin Deep",
            "order": 13
        }),
        new CardBase(205, <CardModel>{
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
            "monster": "w7b2",
            "id": "J14",
            "tierRequirement": 300000,
            "effect": new GameText("+{%_Gaming_Bit_Multi_(Passive)"),
            "bonus": 20,
            "displayName": "Boomy Mine Card",
            "category": "Shimmerfin Deep",
            "order": 14
        }),
        new CardBase(206, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w7b3",
            "id": "J15",
            "tierRequirement": 500000,
            "effect": new GameText("+{%_Flaggy_Rate_Multi_(Passive)"),
            "bonus": 10,
            "displayName": "Pirate Underling Card",
            "category": "Shimmerfin Deep",
            "order": 15
        }),
        new CardBase(207, <CardModel>{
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
            "monster": "w7b4",
            "id": "J16",
            "tierRequirement": 900000,
            "effect": new GameText("+{%_Research_EXP_(Passive)"),
            "bonus": 2,
            "displayName": "Eggroll Card",
            "category": "Shimmerfin Deep",
            "order": 16
        }),
        new CardBase(208, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 50,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w7b5",
            "id": "J17",
            "tierRequirement": 1500000,
            "effect": new GameText("+{%_Farming_EVO_Multi_(Passive)"),
            "bonus": 50,
            "displayName": "Jellofish Card",
            "category": "Shimmerfin Deep",
            "order": 17
        }),
        new CardBase(209, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w7b6",
            "id": "J18",
            "tierRequirement": 3500000,
            "effect": new GameText("+{%_Class_EXP_Multi"),
            "bonus": 5,
            "displayName": "Kelpfish Card",
            "category": "Shimmerfin Deep",
            "order": 18
        }),
        new CardBase(210, <CardModel>{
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
            "monster": "w7b7",
            "id": "J19",
            "tierRequirement": 6000000,
            "effect": new GameText("+{%_Drop_Rate_Multi"),
            "bonus": 1,
            "displayName": "Mantaray Card",
            "category": "Shimmerfin Deep",
            "order": 19
        }),
        new CardBase(211, <CardModel>{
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
            "monster": "w7b8",
            "id": "J20",
            "tierRequirement": 10000000,
            "effect": new GameText("+{%_Research_EXP_(Passive)"),
            "bonus": 3,
            "displayName": "Glowfish Card",
            "category": "Shimmerfin Deep",
            "order": 20
        }),
        new CardBase(212, <CardModel>{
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
            "monster": "w7b9",
            "id": "J21",
            "tierRequirement": 20000000,
            "effect": new GameText("+{%_Drop_Rate_Multi"),
            "bonus": 1,
            "displayName": "Ancientfish Card",
            "category": "Shimmerfin Deep",
            "order": 21
        }),
        new CardBase(213, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w7b10",
            "id": "J22",
            "tierRequirement": 30000000,
            "effect": new GameText("+{%_Lumi_Hourly_Gains_(Passive)"),
            "bonus": 5,
            "displayName": "Magni Pufferfin Card",
            "category": "Shimmerfin Deep",
            "order": 22
        }),
        new CardBase(214, <CardModel>{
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
            "monster": "w7b11",
            "id": "J23",
            "tierRequirement": 20000000,
            "effect": new GameText("+{%_Research_AFK_gain_(Passive)"),
            "bonus": 1,
            "displayName": "Pirate Deckhand Card",
            "category": "Shimmerfin Deep",
            "order": 23
        }),
        new CardBase(215, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "w7b12",
            "id": "J24",
            "tierRequirement": 40000000,
            "effect": new GameText("+{%_Spelunk_Amber_(Passive)"),
            "bonus": 10,
            "displayName": "Dreadnaught Captain Card",
            "category": "Shimmerfin Deep",
            "order": 24
        }),
        new CardBase(216, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Crystal6",
            "id": "J99",
            "tierRequirement": 2500000,
            "effect": new GameText("+{%_Damage_Multi_(Passive)"),
            "bonus": 1.5,
            "displayName": "Crystal Cuttlefish Card",
            "category": "Shimmerfin Deep",
            "order": 25
        }),
        new CardBase(217, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Base_HP"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Shimmerfin Deep",
            "order": 26
        }),
        new CardBase(218, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Base_HP"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Shimmerfin Deep",
            "order": 27
        }),
        new CardBase(219, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Base_HP"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Shimmerfin Deep",
            "order": 28
        }),
        new CardBase(220, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Base_HP"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Shimmerfin Deep",
            "order": 29
        }),
        new CardBase(221, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Base_HP"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Shimmerfin Deep",
            "order": 30
        }),
        new CardBase(222, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Base_HP"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Shimmerfin Deep",
            "order": 31
        }),
        new CardBase(223, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Base_HP"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Shimmerfin Deep",
            "order": 32
        }),
        new CardBase(224, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 25,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Ore1",
            "id": "K1",
            "tierRequirement": 10000,
            "effect": new GameText("+{%_Mining_Effncy_Multi_(Passive)"),
            "bonus": 25,
            "displayName": "Sparkie Ore Card",
            "category": "Extreme Resources",
            "order": 1
        }),
        new CardBase(225, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 80,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Ore2",
            "id": "K2",
            "tierRequirement": 20000,
            "effect": new GameText("+{%_Mining_EXP_Multi_(Passive)"),
            "bonus": 80,
            "displayName": "Flintil Ore Card",
            "category": "Extreme Resources",
            "order": 2
        }),
        new CardBase(226, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 50,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Ore3",
            "id": "K3",
            "tierRequirement": 50000,
            "effect": new GameText("+{%_Mining_Effncy_Multi_(Passive)"),
            "bonus": 50,
            "displayName": "Lunarite Ore Card",
            "category": "Extreme Resources",
            "order": 3
        }),
        new CardBase(227, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Ore4",
            "id": "K4",
            "tierRequirement": 100000,
            "effect": new GameText("+{%_Multi_Ore_Drop_(Passive)"),
            "bonus": 5,
            "displayName": "Celestium Ore Card",
            "category": "Extreme Resources",
            "order": 4
        }),
        new CardBase(228, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 150,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Ore5",
            "id": "K5",
            "tierRequirement": 200000,
            "effect": new GameText("+{%_Mining_EXP_Multi_(Passive)"),
            "bonus": 150,
            "displayName": "Faberge Ore Card",
            "category": "Extreme Resources",
            "order": 5
        }),
        new CardBase(229, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 75,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Ore6",
            "id": "K6",
            "tierRequirement": 350000,
            "effect": new GameText("+{%_Mining_Effncy_Multi_(Passive)"),
            "bonus": 75,
            "displayName": "Vampirium Ore Card",
            "category": "Extreme Resources",
            "order": 6
        }),
        new CardBase(230, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 100,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Ore7",
            "id": "K7",
            "tierRequirement": 500000,
            "effect": new GameText("+{%_Mining_Effncy_Multi_(Passive)"),
            "bonus": 100,
            "displayName": "Glausse Ore Card",
            "category": "Extreme Resources",
            "order": 7
        }),
        new CardBase(231, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 250,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Ore8",
            "id": "K8",
            "tierRequirement": 1000000,
            "effect": new GameText("+{%_Mining_EXP_Multi_(Passive)"),
            "bonus": 250,
            "displayName": "Evermere Ore Card",
            "category": "Extreme Resources",
            "order": 8
        }),
        new CardBase(232, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 7,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Ore9",
            "id": "K9",
            "tierRequirement": 2000000,
            "effect": new GameText("+{%_Multi_Ore_Drop_(Passive)"),
            "bonus": 7,
            "displayName": "Molt Ore Card",
            "category": "Extreme Resources",
            "order": 9
        }),
        new CardBase(233, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 300,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Ore10",
            "id": "K10",
            "tierRequirement": 2500000,
            "effect": new GameText("+{%_Mining_EXP_Multi_(Passive)"),
            "bonus": 300,
            "displayName": "Bauble Ore Card",
            "category": "Extreme Resources",
            "order": 10
        }),
        new CardBase(234, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 150,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Ore11",
            "id": "K11",
            "tierRequirement": 5000000,
            "effect": new GameText("+{%_Mining_Effncy_Multi_(Passive)"),
            "bonus": 150,
            "displayName": "Gemerald Ore Card",
            "category": "Extreme Resources",
            "order": 11
        }),
        new CardBase(235, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 500,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Ore12",
            "id": "K12",
            "tierRequirement": 10000000,
            "effect": new GameText("+{%_Mining_EXP_Multi_(Passive)"),
            "bonus": 500,
            "displayName": "Topazium Ore Card",
            "category": "Extreme Resources",
            "order": 12
        }),
        new CardBase(236, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 200,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Ore13",
            "id": "K13",
            "tierRequirement": 20000000,
            "effect": new GameText("+{%_Mining_Effncy_Multi_(Passive)"),
            "bonus": 200,
            "displayName": "Quartz Ore Card",
            "category": "Extreme Resources",
            "order": 13
        }),
        new CardBase(237, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 18,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Ore14",
            "id": "K14",
            "tierRequirement": 35000000,
            "effect": new GameText("+{%_Multi_Ore_Drop_(Passive)"),
            "bonus": 18,
            "displayName": "Behemoure Ore Card",
            "category": "Extreme Resources",
            "order": 14
        }),
        new CardBase(238, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Extreme Resources",
            "order": 15
        }),
        new CardBase(239, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Extreme Resources",
            "order": 16
        }),
        new CardBase(240, <CardModel>{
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
            "monster": "frogP",
            "id": "X0",
            "tierRequirement": 1.5,
            "effect": new GameText("+{_Base_Dungeon_MP"),
            "bonus": 2,
            "displayName": "Poisonic Frog Card",
            "category": "Dungeons",
            "order": 1
        }),
        new CardBase(241, <CardModel>{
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
            "monster": "frogD",
            "id": "X1",
            "tierRequirement": 2,
            "effect": new GameText("+{%_Block_Chance"),
            "bonus": 2,
            "displayName": "Globohopper Card",
            "category": "Dungeons",
            "order": 2
        }),
        new CardBase(242, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "frogY",
            "id": "X2",
            "tierRequirement": 2,
            "effect": new GameText("+{_Base_Dungeon_Damage"),
            "bonus": 1.5,
            "displayName": "King Frog Card",
            "category": "Dungeons",
            "order": 3
        }),
        new CardBase(243, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 6,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "frogR",
            "id": "X14",
            "tierRequirement": 2,
            "effect": new GameText("+{%_Dungeon_Card_Chance"),
            "bonus": 6,
            "displayName": "Lava Slimer Card",
            "category": "Dungeons",
            "order": 4
        }),
        new CardBase(244, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "frogW",
            "id": "X15",
            "tierRequirement": 3,
            "effect": new GameText("+{%_Dungeon_Credits"),
            "bonus": 2.5,
            "displayName": "Chromatium Frog Card",
            "category": "Dungeons",
            "order": 5
        }),
        new CardBase(245, <CardModel>{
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
            "monster": "frogGG",
            "id": "X22",
            "tierRequirement": 5,
            "effect": new GameText("{%_to_start_with_RNG_orb_(Passive)"),
            "bonus": 20,
            "displayName": "Eldritch Croaker Card",
            "category": "Dungeons",
            "order": 6
        }),
        new CardBase(246, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 15,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "frogGR",
            "id": "X3",
            "tierRequirement": 1.5,
            "effect": new GameText("{%_to_start_with_RNG_orb_(Passive)"),
            "bonus": 15,
            "displayName": "Grandfrogger Card",
            "category": "Dungeons",
            "order": 7
        }),
        new CardBase(247, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "frogGR2",
            "id": "X4",
            "tierRequirement": 1.5,
            "effect": new GameText("+{%_Dungeon_Flurbos"),
            "bonus": 4,
            "displayName": "Rotting Grandfrogger Card",
            "category": "Dungeons",
            "order": 8
        }),
        new CardBase(248, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "frogGR3",
            "id": "X5",
            "tierRequirement": 1.5,
            "effect": new GameText("+{%_Dungeon_Credits"),
            "bonus": 5,
            "displayName": "Forlorn Grandfrogger Card",
            "category": "Dungeons",
            "order": 9
        }),
        new CardBase(249, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 7,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "frogGR4",
            "id": "X21",
            "tierRequirement": 1,
            "effect": new GameText("+{%_Dungeon_Move_Speed"),
            "bonus": 7,
            "displayName": "Vengeful Grandfrogger Card",
            "category": "Dungeons",
            "order": 10
        }),
        new CardBase(250, <CardModel>{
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
            "monster": "target",
            "id": "X6",
            "tierRequirement": 2,
            "effect": new GameText("+{_Base_Dungeon_HP"),
            "bonus": 2,
            "displayName": "Target Card",
            "category": "Dungeons",
            "order": 11
        }),
        new CardBase(251, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 8,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "rocky",
            "id": "X7",
            "tierRequirement": 2,
            "effect": new GameText("+{%_Dungeon_Card_Chance"),
            "bonus": 8,
            "displayName": "Grumblo Card",
            "category": "Dungeons",
            "order": 12
        }),
        new CardBase(252, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 6,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "steakR",
            "id": "X9",
            "tierRequirement": 2,
            "effect": new GameText("+{%_Dungeon_Money"),
            "bonus": 6,
            "displayName": "Beefie Card",
            "category": "Dungeons",
            "order": 13
        }),
        new CardBase(253, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "totem",
            "id": "X16",
            "tierRequirement": 2,
            "effect": new GameText("+{%_RNG_item_rarity"),
            "bonus": 10,
            "displayName": "Lazlo Card",
            "category": "Dungeons",
            "order": 14
        }),
        new CardBase(254, <CardModel>{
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
            "monster": "cactus",
            "id": "X8",
            "tierRequirement": 2,
            "effect": new GameText("+{%_Dungeon_Boss_Dmg"),
            "bonus": 3,
            "displayName": "Cactopunk Card",
            "category": "Dungeons",
            "order": 15
        }),
        new CardBase(255, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "potatoB",
            "id": "X10",
            "tierRequirement": 5,
            "effect": new GameText("+{%_Dungeon_MP_regen"),
            "bonus": 5,
            "displayName": "Crescent Spud Card",
            "category": "Dungeons",
            "order": 16
        }),
        new CardBase(256, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "snakeZ",
            "id": "X11",
            "tierRequirement": 1.5,
            "effect": new GameText("+{%_Dungeon_Drop_Rate"),
            "bonus": 4,
            "displayName": "Snakenhotep Card",
            "category": "Dungeons",
            "order": 17
        }),
        new CardBase(257, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "snakeZ2",
            "id": "X12",
            "tierRequirement": 1.5,
            "effect": new GameText("+{%_Total_Dungeon_Dmg"),
            "bonus": 5,
            "displayName": "Enraged Snakenhotep Card",
            "category": "Dungeons",
            "order": 18
        }),
        new CardBase(258, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "snakeZ3",
            "id": "X13",
            "tierRequirement": 1.5,
            "effect": new GameText("+{%_Dungeon_Flurbos"),
            "bonus": 5,
            "displayName": "Inevitable Snakenhotep Card",
            "category": "Dungeons",
            "order": 19
        }),
        new CardBase(259, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 8,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "iceknight",
            "id": "X17",
            "tierRequirement": 8,
            "effect": new GameText("+{%_Dungeon_MP_regen"),
            "bonus": 8,
            "displayName": "Ice Guard Card",
            "category": "Dungeons",
            "order": 20
        }),
        new CardBase(260, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 15,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "iceBossZ",
            "id": "X18",
            "tierRequirement": 2,
            "effect": new GameText("+{%_Dungeon_Card_Chance"),
            "bonus": 15,
            "displayName": "Glaciaxus Card",
            "category": "Dungeons",
            "order": 21
        }),
        new CardBase(261, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 8,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "iceBossZ2",
            "id": "X19",
            "tierRequirement": 1.5,
            "effect": new GameText("+{%_Dungeon_Credits"),
            "bonus": 8,
            "displayName": "Golden Glaciaxus Card",
            "category": "Dungeons",
            "order": 22
        }),
        new CardBase(262, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 8,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "iceBossZ3",
            "id": "X20",
            "tierRequirement": 1.5,
            "effect": new GameText("+{%_Total_Dungeon_Dmg"),
            "bonus": 8,
            "displayName": "Caustic Glaciaxus Card",
            "category": "Dungeons",
            "order": 23
        }),
        new CardBase(263, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Base_HP"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Dungeons",
            "order": 24
        }),
        new CardBase(264, <CardModel>{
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
            "monster": "slimeB",
            "id": "Z26",
            "tierRequirement": 2,
            "effect": new GameText("+{_Weapon_Power"),
            "bonus": 2,
            "displayName": "Glunko The Massive Card",
            "category": "Bosses",
            "order": 1
        }),
        new CardBase(265, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "babayaga",
            "id": "Z0",
            "tierRequirement": 1.5,
            "effect": new GameText("+{%_Money_from_Monsters"),
            "bonus": 10,
            "displayName": "Baba Yaga Card",
            "category": "Bosses",
            "order": 2
        }),
        new CardBase(266, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "poopBig",
            "id": "Z1",
            "tierRequirement": 1.5,
            "effect": new GameText("+{%_Total_Damage"),
            "bonus": 5,
            "displayName": "Dr Defecaus Card",
            "category": "Bosses",
            "order": 3
        }),
        new CardBase(267, <CardModel>{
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
            "monster": "poopD",
            "id": "A15",
            "tierRequirement": 1,
            "effect": new GameText("+{%_Fighting_AFK_gain_rate"),
            "bonus": 1,
            "displayName": "Boop Card",
            "category": "Bosses",
            "order": 4
        }),
        new CardBase(268, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "wolfA",
            "id": "Z2",
            "tierRequirement": 1.5,
            "effect": new GameText("+{%_Skill_AFK_gain_rate"),
            "bonus": 2.5,
            "displayName": "Amarok Card",
            "category": "Bosses",
            "order": 5
        }),
        new CardBase(269, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "wolfB",
            "id": "Z4",
            "tierRequirement": 1.5,
            "effect": new GameText("+{%_Fighting_AFK_gain_rate"),
            "bonus": 2.5,
            "displayName": "Chaotic Amarok Card",
            "category": "Bosses",
            "order": 6
        }),
        new CardBase(270, <CardModel>{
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
            "monster": "wolfC",
            "id": "Z14",
            "tierRequirement": 10,
            "effect": new GameText("+{_Weapon_Power"),
            "bonus": 3,
            "displayName": "Radiant Amarok Card",
            "category": "Bosses",
            "order": 7
        }),
        new CardBase(271, <CardModel>{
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
            "monster": "babaHour",
            "id": "Z5",
            "tierRequirement": 1.5,
            "effect": new GameText("+{%_Double_AFK_claim_chance"),
            "bonus": 3,
            "displayName": "Biggie Hours Card",
            "category": "Bosses",
            "order": 8
        }),
        new CardBase(272, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 6,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "babaMummy",
            "id": "Z6",
            "tierRequirement": 1.5,
            "effect": new GameText("+{%_Total_Drop_Rate"),
            "bonus": 6,
            "displayName": "King Doot Card",
            "category": "Bosses",
            "order": 9
        }),
        new CardBase(273, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Boss2A",
            "id": "Z3",
            "tierRequirement": 1.5,
            "effect": new GameText("+{%_EXP_from_monsters"),
            "bonus": 5,
            "displayName": "Efaunt Card",
            "category": "Bosses",
            "order": 10
        }),
        new CardBase(274, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 3.75,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Boss2B",
            "id": "Z7",
            "tierRequirement": 1.5,
            "effect": new GameText("+{%_Skill_EXP"),
            "bonus": 3.75,
            "displayName": "Chaotic Efaunt Card",
            "category": "Bosses",
            "order": 11
        }),
        new CardBase(275, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 15,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Boss2C",
            "id": "Z15",
            "tierRequirement": 11,
            "effect": new GameText("+{_Star_Talent_Pts_(Passive)"),
            "bonus": 15,
            "displayName": "Gilded Efaunt Card",
            "category": "Bosses",
            "order": 12
        }),
        new CardBase(276, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 12,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "mini3a",
            "id": "Z12",
            "tierRequirement": 5,
            "effect": new GameText("+{%_Money_from_Monsters"),
            "bonus": 12,
            "displayName": "Dilapidated Slush Card",
            "category": "Bosses",
            "order": 13
        }),
        new CardBase(277, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 8,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Boss3A",
            "id": "Z8",
            "tierRequirement": 1.5,
            "effect": new GameText("+{%_Cog_Build_Spd_(Passive)"),
            "bonus": 8,
            "displayName": "Chizoar Card",
            "category": "Bosses",
            "order": 14
        }),
        new CardBase(278, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Boss3B",
            "id": "Z9",
            "tierRequirement": 1.5,
            "effect": new GameText("+{%_Shrine_Effects_(Passive)"),
            "bonus": 5,
            "displayName": "Chaotic Chizoar Card",
            "category": "Bosses",
            "order": 15
        }),
        new CardBase(279, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Boss3C",
            "id": "Z16",
            "tierRequirement": 12,
            "effect": new GameText("+{%_All_Stat"),
            "bonus": 1.5,
            "displayName": "Blighted Chizoar Card",
            "category": "Bosses",
            "order": 16
        }),
        new CardBase(280, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 6,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "mini4a",
            "id": "Z13",
            "tierRequirement": 5,
            "effect": new GameText("+{%_Cooking_EXP_gain"),
            "bonus": 6,
            "displayName": "Mutated Mush Card",
            "category": "Bosses",
            "order": 17
        }),
        new CardBase(281, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 6,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Boss4A",
            "id": "Z10",
            "tierRequirement": 2,
            "effect": new GameText("+{%_Kitchen_Speed_(Passive)"),
            "bonus": 6,
            "displayName": "Massive Troll Card",
            "category": "Bosses",
            "order": 18
        }),
        new CardBase(282, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 10,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Boss4B",
            "id": "Z11",
            "tierRequirement": 2,
            "effect": new GameText("+{%_All_Skill_Efficiency"),
            "bonus": 10,
            "displayName": "Chaotic Troll Card",
            "category": "Bosses",
            "order": 19
        }),
        new CardBase(283, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 7,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Boss4C",
            "id": "Z17",
            "tierRequirement": 4,
            "effect": new GameText("+{%_Total_Damage"),
            "bonus": 7,
            "displayName": "Blitzkrieg Troll Card",
            "category": "Bosses",
            "order": 20
        }),
        new CardBase(284, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 1.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "mini5a",
            "id": "Z24",
            "tierRequirement": 4,
            "effect": new GameText("+{%_Total_Drop_Rate_(Passive)"),
            "bonus": 1.5,
            "displayName": "Domeo Magmus Card",
            "category": "Bosses",
            "order": 21
        }),
        new CardBase(285, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 6,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Boss5A",
            "id": "Z18",
            "tierRequirement": 3,
            "effect": new GameText("+{%_Sailing_Speed_(Passive)"),
            "bonus": 6,
            "displayName": "Kattlekruk Card",
            "category": "Bosses",
            "order": 22
        }),
        new CardBase(286, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 8,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Boss5B",
            "id": "Z19",
            "tierRequirement": 4,
            "effect": new GameText("+{%_EXP_from_monsters"),
            "bonus": 8,
            "displayName": "Chaotic Kattlekruk Card",
            "category": "Bosses",
            "order": 23
        }),
        new CardBase(287, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 18,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Boss5C",
            "id": "Z20",
            "tierRequirement": 5,
            "effect": new GameText("+{%_Money_from_Monsters"),
            "bonus": 18,
            "displayName": "Sacrilegious Kattlekruk Card",
            "category": "Bosses",
            "order": 24
        }),
        new CardBase(288, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 2.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "mini6a",
            "id": "Z25",
            "tierRequirement": 5,
            "effect": new GameText("+{%_Fighting_AFK_gain_rate"),
            "bonus": 2.5,
            "displayName": "Demented Spiritlord Card",
            "category": "Bosses",
            "order": 25
        }),
        new CardBase(289, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 12,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Boss6A",
            "id": "Z21",
            "tierRequirement": 6,
            "effect": new GameText("+{%_Total_Drop_Rate"),
            "bonus": 12,
            "displayName": "Emperor Card",
            "category": "Bosses",
            "order": 26
        }),
        new CardBase(290, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 8,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "Boss6B",
            "id": "Z22",
            "tierRequirement": 9,
            "effect": new GameText("+{%_Total_Damage_Multi"),
            "bonus": 8,
            "displayName": "Chaotic Emperor Card",
            "category": "Bosses",
            "order": 27
        }),
        new CardBase(291, <CardModel>{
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
            "monster": "Boss6C",
            "id": "Z23",
            "tierRequirement": 13,
            "effect": new GameText("+{%_Multikill_per_tier"),
            "bonus": 20,
            "displayName": "Sovereign Emperor Card",
            "category": "Bosses",
            "order": 28
        }),
        new CardBase(292, <CardModel>{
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
            "monster": "fm_rat",
            "id": "Z27",
            "tierRequirement": 100000000,
            "effect": new GameText("+{%_Masterclass_Drops_(Passive)"),
            "bonus": 1,
            "displayName": "Verminous Card",
            "category": "Bosses",
            "order": 29
        }),
        new CardBase(293, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Base_HP"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Bosses",
            "order": 30
        }),
        new CardBase(294, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Base_HP"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Bosses",
            "order": 31
        }),
        new CardBase(295, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Base_HP"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Bosses",
            "order": 32
        }),
        new CardBase(296, <CardModel>{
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
            "monster": "ghost",
            "id": "Y0",
            "tierRequirement": 2,
            "effect": new GameText("+{%_Monster_EXP_While_Active"),
            "bonus": 3,
            "displayName": "Ghost Card",
            "category": "Event",
            "order": 1
        }),
        new CardBase(297, <CardModel>{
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
            "monster": "xmasEvent",
            "id": "Y1",
            "tierRequirement": 1.5,
            "effect": new GameText("+{%_Total_Drop_Rate"),
            "bonus": 3,
            "displayName": "Giftmas Blobulyte Card",
            "category": "Event",
            "order": 2
        }),
        new CardBase(298, <CardModel>{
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
            "monster": "xmasEvent2",
            "id": "Y2",
            "tierRequirement": 1.5,
            "effect": new GameText("+{%_Money_from_Monsters"),
            "bonus": 3,
            "displayName": "Meaning of Giftmas Card",
            "category": "Event",
            "order": 3
        }),
        new CardBase(299, <CardModel>{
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
            "monster": "slimeR",
            "id": "Y3",
            "tierRequirement": 2,
            "effect": new GameText("+{%_Defence_from_Equipment"),
            "bonus": 3,
            "displayName": "Valenslime Card",
            "category": "Event",
            "order": 4
        }),
        new CardBase(300, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "loveEvent",
            "id": "Y4",
            "tierRequirement": 1.5,
            "effect": new GameText("+{%_Total_HP"),
            "bonus": 5,
            "displayName": "Loveulyte Card",
            "category": "Event",
            "order": 5
        }),
        new CardBase(301, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "loveEvent2",
            "id": "Y5",
            "tierRequirement": 1.5,
            "effect": new GameText("+{%_Boost_Food_Effect"),
            "bonus": 4,
            "displayName": "Chocco Box Card",
            "category": "Event",
            "order": 6
        }),
        new CardBase(302, <CardModel>{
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
            "monster": "loveEvent3",
            "id": "Y15",
            "tierRequirement": 1.5,
            "effect": new GameText("+{%_EXP_from_monsters"),
            "bonus": 3,
            "displayName": "Giant Rose Card",
            "category": "Event",
            "order": 7
        }),
        new CardBase(303, <CardModel>{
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
            "monster": "sheepB",
            "id": "Y6",
            "tierRequirement": 3,
            "effect": new GameText("+{%_MP_regen_rate"),
            "bonus": 3,
            "displayName": "Floofie Card",
            "category": "Event",
            "order": 8
        }),
        new CardBase(304, <CardModel>{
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
            "monster": "snakeY",
            "id": "Y7",
            "tierRequirement": 3,
            "effect": new GameText("+{_Base_LUK"),
            "bonus": 3,
            "displayName": "Shell Snake Card",
            "category": "Event",
            "order": 9
        }),
        new CardBase(305, <CardModel>{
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
            "monster": "EasterEvent1",
            "id": "Y8",
            "tierRequirement": 1.5,
            "effect": new GameText("+{%_Card_Drop_Chance"),
            "bonus": 1,
            "displayName": "Egggulyte Card",
            "category": "Event",
            "order": 10
        }),
        new CardBase(306, <CardModel>{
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
            "monster": "EasterEvent2",
            "id": "Y9",
            "tierRequirement": 1.5,
            "effect": new GameText("+{%_Critical_Damage"),
            "bonus": 1,
            "displayName": "Egg Capsule Card",
            "category": "Event",
            "order": 11
        }),
        new CardBase(307, <CardModel>{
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
            "monster": "shovelY",
            "id": "Y13",
            "tierRequirement": 4,
            "effect": new GameText("+{_Base_Defence"),
            "bonus": 2,
            "displayName": "Plasti Doug Card",
            "category": "Event",
            "order": 12
        }),
        new CardBase(308, <CardModel>{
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
            "monster": "crabcakeB",
            "id": "Y10",
            "tierRequirement": 4,
            "effect": new GameText("+{%_Total_Drop_Rate"),
            "bonus": 3,
            "displayName": "Mr Blueberry Card",
            "category": "Event",
            "order": 13
        }),
        new CardBase(309, <CardModel>{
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
            "monster": "SummerEvent1",
            "id": "Y11",
            "tierRequirement": 8,
            "effect": new GameText("+{%_Fishing_Away_Gains"),
            "bonus": 1,
            "displayName": "Coastiolyte Card",
            "category": "Event",
            "order": 14
        }),
        new CardBase(310, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "SummerEvent2",
            "id": "Y12",
            "tierRequirement": 8,
            "effect": new GameText("+{%_Catching_EXP"),
            "bonus": 4,
            "displayName": "Summer Spirit Card",
            "category": "Event",
            "order": 15
        }),
        new CardBase(311, <CardModel>{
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
            "monster": "xmasEvent3",
            "id": "Y14",
            "tierRequirement": 1,
            "effect": new GameText("+{%_Defence_from_Equipment"),
            "bonus": 3,
            "displayName": "Golden Giftmas Box Card",
            "category": "Event",
            "order": 16
        }),
        new CardBase(312, <CardModel>{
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
            "monster": "springEvent1",
            "id": "Y16",
            "tierRequirement": 1,
            "effect": new GameText("+{%_Class_EXP_(Passive)"),
            "bonus": 2,
            "displayName": "Bubbulyte Card",
            "category": "Event",
            "order": 17
        }),
        new CardBase(313, <CardModel>{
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
            "monster": "springEvent2",
            "id": "Y17",
            "tierRequirement": 1,
            "effect": new GameText("+{%_All_Skill_EXP_(Passive)"),
            "bonus": 2,
            "displayName": "Spring Splendor Card",
            "category": "Event",
            "order": 18
        }),
        new CardBase(314, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "fallEvent1",
            "id": "Y18",
            "tierRequirement": 3,
            "effect": new GameText("+{_Star_Talent_Pts_(Passive)"),
            "bonus": 4,
            "displayName": "Halloween Pumpkin Card",
            "category": "Event",
            "order": 19
        }),
        new CardBase(315, <CardModel>{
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
            "monster": "anni4Event1",
            "id": "Y19",
            "tierRequirement": 4,
            "effect": new GameText("+{%_Drop_Rate_(Passive)"),
            "bonus": 2,
            "displayName": "IdleOn 4th Anniversary Card",
            "category": "Event",
            "order": 20
        }),
        new CardBase(316, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "cropfallEvent1",
            "id": "Y20",
            "tierRequirement": 6,
            "effect": new GameText("+{%_Gold_Food_Effect_(Passive)"),
            "bonus": 4,
            "displayName": "Bort The Cornhusk Card",
            "category": "Event",
            "order": 21
        }),
        new CardBase(317, <CardModel>{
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
            "monster": "xmasEvent4",
            "id": "Y21",
            "tierRequirement": 1,
            "effect": new GameText("+{%_Catching_Away_Gains"),
            "bonus": 2,
            "displayName": "Big Ol Giftmas Box Card",
            "category": "Event",
            "order": 22
        }),
        new CardBase(318, <CardModel>{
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
            "monster": "luckEvent1",
            "id": "Y22",
            "tierRequirement": 5,
            "effect": new GameText("+{%_Drop_Rate_(Passive)"),
            "bonus": 3,
            "displayName": "Luckulyte Card",
            "category": "Event",
            "order": 23
        }),
        new CardBase(319, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 4,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "luckEvent2",
            "id": "Y23",
            "tierRequirement": 5,
            "effect": new GameText("+{%_Money_from_Monsters"),
            "bonus": 4,
            "displayName": "Potluck Card",
            "category": "Event",
            "order": 24
        }),
        new CardBase(320, <CardModel>{
            "bonusCurve": {
                "kind": "add",
                "per": 5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "monster": "anni5Event1",
            "id": "Y24",
            "tierRequirement": 6,
            "effect": new GameText("+{%_Gold_Food_Effect_(Passive)"),
            "bonus": 5,
            "displayName": "IdleOn 5th Anniversary Card",
            "category": "Event",
            "order": 25
        }),
        new CardBase(321, <CardModel>{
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
            "monster": "fallEvent2",
            "id": "Y25",
            "tierRequirement": 5,
            "effect": new GameText("+{%_Total_Damage_(Passive)"),
            "bonus": 1,
            "displayName": "Halloween Grave Card",
            "category": "Event",
            "order": 26
        }),
        new CardBase(322, <CardModel>{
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
            "monster": "xmasEvent5",
            "id": "Y26",
            "tierRequirement": 6,
            "effect": new GameText("+{%_Class_EXP_(Passive)"),
            "bonus": 2,
            "displayName": "Giftmas Snowman Friend Card",
            "category": "Event",
            "order": 27
        }),
        new CardBase(323, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Base_HP"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Event",
            "order": 28
        }),
        new CardBase(324, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Base_HP"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Event",
            "order": 29
        }),
        new CardBase(325, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Base_HP"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Event",
            "order": 30
        }),
        new CardBase(326, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Base_HP"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Event",
            "order": 31
        }),
        new CardBase(327, <CardModel>{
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
            "monster": "Blank",
            "id": "A0",
            "tierRequirement": 10,
            "effect": new GameText("+{%_Base_HP"),
            "bonus": 3,
            "displayName": "Green Mushroom Card",
            "category": "Event",
            "order": 32
        })    
]
}
