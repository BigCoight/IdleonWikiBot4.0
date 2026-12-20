import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';
import { ResearchGridBonusModel } from '../model/researchGridBonusModel';

export class ResearchGridBonusBase { constructor(public index: number, public data: ResearchGridBonusModel) { } }



export const initResearchGridBonusRepo = () => {
    return [    
        new ResearchGridBonusBase(0, <ResearchGridBonusModel>{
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
            "square": 0,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(1, <ResearchGridBonusModel>{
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
            "square": 1,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(2, <ResearchGridBonusModel>{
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
            "square": 2,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(3, <ResearchGridBonusModel>{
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
            "square": 3,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(4, <ResearchGridBonusModel>{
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
            "square": 4,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(5, <ResearchGridBonusModel>{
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
            "square": 5,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(6, <ResearchGridBonusModel>{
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
            "square": 6,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(7, <ResearchGridBonusModel>{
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
            "square": 7,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(8, <ResearchGridBonusModel>{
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
            "square": 8,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(9, <ResearchGridBonusModel>{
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
            "square": 9,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(10, <ResearchGridBonusModel>{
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
            "square": 10,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(11, <ResearchGridBonusModel>{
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
            "square": 11,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(12, <ResearchGridBonusModel>{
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
            "square": 12,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(13, <ResearchGridBonusModel>{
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
            "square": 13,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(14, <ResearchGridBonusModel>{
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
            "square": 14,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(15, <ResearchGridBonusModel>{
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
            "square": 15,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(16, <ResearchGridBonusModel>{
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
            "square": 16,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(17, <ResearchGridBonusModel>{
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
            "square": 17,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(18, <ResearchGridBonusModel>{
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
            "square": 18,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(19, <ResearchGridBonusModel>{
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
            "square": 19,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(20, <ResearchGridBonusModel>{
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
            "square": 20,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(21, <ResearchGridBonusModel>{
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
            "square": 21,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(22, <ResearchGridBonusModel>{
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
            "square": 22,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(23, <ResearchGridBonusModel>{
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
            "square": 23,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(24, <ResearchGridBonusModel>{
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
            "square": 24,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(25, <ResearchGridBonusModel>{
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
            "square": 25,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(26, <ResearchGridBonusModel>{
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
            "square": 26,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(27, <ResearchGridBonusModel>{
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
            "square": 27,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(28, <ResearchGridBonusModel>{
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
            "square": 28,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(29, <ResearchGridBonusModel>{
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
            "square": 29,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(30, <ResearchGridBonusModel>{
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
            "square": 30,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(31, <ResearchGridBonusModel>{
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
            "square": 31,
            "name": new GameText("Smart_Eye"),
            "maxLevel": 3,
            "bonusPerLevel": 5,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Raises_the_minimum_possible_Roll_by_+1_for_each_failed_Roll,_up_to_+$._This_resets_back_to_0_upon_a_successful_Roll._Also_+{%_Research_EXP_Gain.")
        }),
        new ResearchGridBonusBase(32, <ResearchGridBonusModel>{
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
            "square": 32,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(33, <ResearchGridBonusModel>{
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
            "square": 33,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(34, <ResearchGridBonusModel>{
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
            "square": 34,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(35, <ResearchGridBonusModel>{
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
            "square": 35,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(36, <ResearchGridBonusModel>{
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
            "square": 36,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(37, <ResearchGridBonusModel>{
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
            "square": 37,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(38, <ResearchGridBonusModel>{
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
            "square": 38,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(39, <ResearchGridBonusModel>{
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
            "square": 39,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(40, <ResearchGridBonusModel>{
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
            "square": 40,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(41, <ResearchGridBonusModel>{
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
            "square": 41,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(42, <ResearchGridBonusModel>{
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
            "square": 42,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(43, <ResearchGridBonusModel>{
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
            "square": 43,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(44, <ResearchGridBonusModel>{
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
            "square": 44,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(45, <ResearchGridBonusModel>{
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
            "square": 45,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(46, <ResearchGridBonusModel>{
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
            "square": 46,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(47, <ResearchGridBonusModel>{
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
            "square": 47,
            "name": new GameText("Sticker-it_To_Em!"),
            "maxLevel": 2,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Unlocks_a_new_TRUE_Damage_Multiplier_as_shown_in_the_Sticker_Depot,_which_goes_up_by_+{%_for_every_Sticker_you_find!")
        }),
        new ResearchGridBonusBase(48, <ResearchGridBonusModel>{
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
            "square": 48,
            "name": new GameText("Materials_Science"),
            "maxLevel": 4,
            "bonusPerLevel": 25,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Reduces_the_Cycle_Time_for_the_Polymerization_tab_in_the_Refinery_by_{%")
        }),
        new ResearchGridBonusBase(49, <ResearchGridBonusModel>{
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
            "square": 49,
            "name": new GameText("Polymer_Refinery"),
            "maxLevel": 2,
            "bonusPerLevel": 5,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Unlocks_a_new_tab_in_the_Refinery,_POLYMERIZATION!_Also,_+{%_faster_refinery_cycles_for_ALL_tabs!")
        }),
        new ResearchGridBonusBase(50, <ResearchGridBonusModel>{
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
            "square": 50,
            "name": new GameText("Pts_Every_Ten"),
            "maxLevel": 1,
            "bonusPerLevel": 5,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Get_+|_extra_Research_PTS_every_10_Research_LVs!_Also,_+{%_Research_EXP_Gain!")
        }),
        new ResearchGridBonusBase(51, <ResearchGridBonusModel>{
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
            "square": 51,
            "name": new GameText("Sharp_Eye"),
            "maxLevel": 4,
            "bonusPerLevel": 5,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Increase_the_max_possible_Roll_while_searching_for_new_observations_by_+|,_and_+{%_Research_EXP_gain!")
        }),
        new ResearchGridBonusBase(52, <ResearchGridBonusModel>{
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
            "square": 52,
            "name": new GameText("Holding_Onto_You"),
            "maxLevel": 3,
            "bonusPerLevel": 10,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Twists_the_Kaleidoscope_behind_both_of_your_eyes,_increasing_their_effect_by_+{%")
        }),
        new ResearchGridBonusBase(53, <ResearchGridBonusModel>{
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
            "square": 53,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(54, <ResearchGridBonusModel>{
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
            "square": 54,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(55, <ResearchGridBonusModel>{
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
            "square": 55,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(56, <ResearchGridBonusModel>{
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
            "square": 56,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(57, <ResearchGridBonusModel>{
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
            "square": 57,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(58, <ResearchGridBonusModel>{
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
            "square": 58,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(59, <ResearchGridBonusModel>{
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
            "square": 59,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(60, <ResearchGridBonusModel>{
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
            "square": 60,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(61, <ResearchGridBonusModel>{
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
            "square": 61,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(62, <ResearchGridBonusModel>{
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
            "square": 62,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(63, <ResearchGridBonusModel>{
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
            "square": 63,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(64, <ResearchGridBonusModel>{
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
            "square": 64,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(65, <ResearchGridBonusModel>{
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
            "square": 65,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(66, <ResearchGridBonusModel>{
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
            "square": 66,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(67, <ResearchGridBonusModel>{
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
            "square": 67,
            "name": new GameText("Stickery_Crowns"),
            "maxLevel": 3,
            "bonusPerLevel": 25,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("For_every_King_Rat_Crown_you_reclaim,_your_Megacrop_growth_chance_goes_up_by_{%._Total_Bonus:^x")
        }),
        new ResearchGridBonusBase(68, <ResearchGridBonusModel>{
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
            "square": 68,
            "name": new GameText("Boony_Crowns"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("For_every_King_Rat_Crown_you_reclaim,_all_your_stickers_gives_{%_higher_bonuses._Total_Bonus:$%")
        }),
        new ResearchGridBonusBase(69, <ResearchGridBonusModel>{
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
            "square": 69,
            "name": new GameText("Adequate_Sized,_Actually"),
            "maxLevel": 2,
            "bonusPerLevel": 50,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("All_Tiny_Cogs_you_get_have_a_{%_chance_be_1_Tier_higher_than_they_otherwise_would've_been!_Huge,_honestly!")
        }),
        new ResearchGridBonusBase(70, <ResearchGridBonusModel>{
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
            "square": 70,
            "name": new GameText("Takin'_Notes"),
            "maxLevel": 4,
            "bonusPerLevel": 12,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Multiplies_Research_EXP_gain_by_}x,_TRUE_multiplier_style!_So_this_bonus_will_never_be_additive!")
        }),
        new ResearchGridBonusBase(71, <ResearchGridBonusModel>{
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
            "square": 71,
            "name": new GameText("Powered_Down_Research"),
            "maxLevel": 2,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Further_increases_your_Research_AFK_Gains_rate_by_+{%,_in_your_unending_quest_for_100%")
        }),
        new ResearchGridBonusBase(72, <ResearchGridBonusModel>{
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
            "square": 72,
            "name": new GameText("Kaleidoscope"),
            "maxLevel": 4,
            "bonusPerLevel": 5,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Gives_+|_Kaleidoscopes_to_use_for_Observations!_Also,_+{%_Kaleidoscope_effect!")
        }),
        new ResearchGridBonusBase(73, <ResearchGridBonusModel>{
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
            "square": 73,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(74, <ResearchGridBonusModel>{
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
            "square": 74,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(75, <ResearchGridBonusModel>{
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
            "square": 75,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(76, <ResearchGridBonusModel>{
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
            "square": 76,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(77, <ResearchGridBonusModel>{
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
            "square": 77,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(78, <ResearchGridBonusModel>{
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
            "square": 78,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(79, <ResearchGridBonusModel>{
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
            "square": 79,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(80, <ResearchGridBonusModel>{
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
            "square": 80,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(81, <ResearchGridBonusModel>{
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
            "square": 81,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(82, <ResearchGridBonusModel>{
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
            "square": 82,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(83, <ResearchGridBonusModel>{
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
            "square": 83,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(84, <ResearchGridBonusModel>{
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
            "square": 84,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(85, <ResearchGridBonusModel>{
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
            "square": 85,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(86, <ResearchGridBonusModel>{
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
            "square": 86,
            "name": new GameText("Equinox_Nightmares"),
            "maxLevel": 3,
            "bonusPerLevel": 20,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Unlocks_new_dreams_to_complete_at_the_Equinox_Valley_in_World_3!_@_Also_boosts_Equinox_Bar_Fill_Rate_by_}x")
        }),
        new ResearchGridBonusBase(87, <ResearchGridBonusModel>{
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
            "square": 87,
            "name": new GameText("Gaming_Zuperbits"),
            "maxLevel": 2,
            "bonusPerLevel": 200,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Unlocks_the_Zuperbits_page_of_Superbits_in_Gaming!_Yea,_you_ain't_done_with_those_just_yet!_Also_gives_}x_Gaming_Bit_Multi!")
        }),
        new ResearchGridBonusBase(88, <ResearchGridBonusModel>{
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
            "square": 88,
            "name": new GameText("Sticker_Depot"),
            "maxLevel": 3,
            "bonusPerLevel": 50,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Unlocks_the_Sticker_mechanic_for_Farming!_Also,_boosts_Megacrop_growth_chance_by_}x")
        }),
        new ResearchGridBonusBase(89, <ResearchGridBonusModel>{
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
            "square": 89,
            "name": new GameText("Tiny_Cogs"),
            "maxLevel": 4,
            "bonusPerLevel": 200,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Unlocks_the_Tiny_Cog_board,_and_generates_a_single_Tiny_Cog_per_day!_Also_boosts_Flaggy_Rate_by_}x")
        }),
        new ResearchGridBonusBase(90, <ResearchGridBonusModel>{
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
            "square": 90,
            "name": new GameText("Observationalistic"),
            "maxLevel": 4,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Gives_you_+|_more_Daily_Rolls_for_getting_new_Observations!_Also,_+{%_Research_EXP_gain!")
        }),
        new ResearchGridBonusBase(91, <ResearchGridBonusModel>{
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
            "square": 91,
            "name": new GameText("Optical_Monocle"),
            "maxLevel": 4,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Gives_+|_Optical_Monocles_to_use_for_Observations!_Also_+{%_Insight_EXP_gain,_to_level_up_your_Observations_faster_with!")
        }),
        new ResearchGridBonusBase(92, <ResearchGridBonusModel>{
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
            "square": 92,
            "name": new GameText("Oracular_Spectacular"),
            "maxLevel": 2,
            "bonusPerLevel": 25,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Taking_only_what_you_need_from_it,_your_Optical_Monocles_generate_+{%_more_Insight!")
        }),
        new ResearchGridBonusBase(93, <ResearchGridBonusModel>{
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
            "square": 93,
            "name": new GameText("Game_Design_101"),
            "maxLevel": 3,
            "bonusPerLevel": 4,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Psst..._you_forgot_to_give_Observation_LV_a_purpose_while_helping_Lava_research_new_content!_How_about_you_do..._Observations_give_}x_more_EXP_per_LV!")
        }),
        new ResearchGridBonusBase(94, <ResearchGridBonusModel>{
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
            "square": 94,
            "name": new GameText("Game_Design_102"),
            "maxLevel": 4,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Design_problem,_why_would_players_level_up_old_Observations?_How_about..._+{%_Research_EXP_per_TOTAL_Observation_LV!_@_Total_Bonus:$%")
        }),
        new ResearchGridBonusBase(95, <ResearchGridBonusModel>{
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
            "square": 95,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(96, <ResearchGridBonusModel>{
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
            "square": 96,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(97, <ResearchGridBonusModel>{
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
            "square": 97,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(98, <ResearchGridBonusModel>{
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
            "square": 98,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(99, <ResearchGridBonusModel>{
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
            "square": 99,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(100, <ResearchGridBonusModel>{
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
            "square": 100,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(101, <ResearchGridBonusModel>{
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
            "square": 101,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(102, <ResearchGridBonusModel>{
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
            "square": 102,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(103, <ResearchGridBonusModel>{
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
            "square": 103,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(104, <ResearchGridBonusModel>{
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
            "square": 104,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(105, <ResearchGridBonusModel>{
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
            "square": 105,
            "name": new GameText("Revival_of_the_Undead_Battalion"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Your_Sailing_Boats_turn_into_the_Undead_Battalion_at_LV_400+_These_boats_find_3x_more_Treasure,_are_3x_faster,_and_have_3x_higher_Artifact_Find_Chance!")
        }),
        new ResearchGridBonusBase(106, <ResearchGridBonusModel>{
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
            "square": 106,
            "name": new GameText("The_Maw"),
            "maxLevel": 4,
            "bonusPerLevel": 25,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Unlocks_a_new_island_in_Sailing,_THE_MAW!_@_Also,_}x_Artifact_Find_Chance._You'll_need_it.")
        }),
        new ResearchGridBonusBase(107, <ResearchGridBonusModel>{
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
            "square": 107,
            "name": new GameText("Palettable_Crowns"),
            "maxLevel": 1,
            "bonusPerLevel": 3,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("+{%_Palette_Luck_for_every_King_Rat_Crown_you_reclaim._@_Total_Bonus:$%")
        }),
        new ResearchGridBonusBase(108, <ResearchGridBonusModel>{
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
            "square": 108,
            "name": new GameText("Rat_King_of_Olde"),
            "maxLevel": 2,
            "bonusPerLevel": 25,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("You_can_now_buy_the_Rat_King_from_the_Import_Shop_in_Gaming!_Also,_+{%_King_Tokens_per_hour!")
        }),
        new ResearchGridBonusBase(109, <ResearchGridBonusModel>{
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
            "square": 109,
            "name": new GameText("Transcendent_Artifacts"),
            "maxLevel": 1,
            "bonusPerLevel": 25,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Unlocks_Transcendent_Sailing_Artifacts_tier,_and_boosts_Artifact_Find_Chance_by_a_smol_+{%")
        }),
        new ResearchGridBonusBase(110, <ResearchGridBonusModel>{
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
            "square": 110,
            "name": new GameText("All_Night_Studying"),
            "maxLevel": 2,
            "bonusPerLevel": 50,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Boosts_Research_EXP_gain_by_+{%_@_You'll_be_filling_out_this_Grid_in_no_time_at_all!")
        }),
        new ResearchGridBonusBase(111, <ResearchGridBonusModel>{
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
            "square": 111,
            "name": new GameText("Research_AFK_Gains"),
            "maxLevel": 2,
            "bonusPerLevel": 5,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("+{%_Research_AFK_Gains._This_affects_OFFLINE_gains_for_Research,_Minehead,_Insight..._everything_Research_related!")
        }),
        new ResearchGridBonusBase(112, <ResearchGridBonusModel>{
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
            "square": 112,
            "name": new GameText("See_'Em_All"),
            "maxLevel": 1,
            "bonusPerLevel": 5,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("+{%_Research_EXP_gain_per_Observation_found!_@_Total_Bonus:+$%")
        }),
        new ResearchGridBonusBase(113, <ResearchGridBonusModel>{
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
            "square": 113,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(114, <ResearchGridBonusModel>{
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
            "square": 114,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(115, <ResearchGridBonusModel>{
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
            "square": 115,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(116, <ResearchGridBonusModel>{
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
            "square": 116,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(117, <ResearchGridBonusModel>{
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
            "square": 117,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(118, <ResearchGridBonusModel>{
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
            "square": 118,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(119, <ResearchGridBonusModel>{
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
            "square": 119,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(120, <ResearchGridBonusModel>{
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
            "square": 120,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(121, <ResearchGridBonusModel>{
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
            "square": 121,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(122, <ResearchGridBonusModel>{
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
            "square": 122,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(123, <ResearchGridBonusModel>{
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
            "square": 123,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(124, <ResearchGridBonusModel>{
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
            "square": 124,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(125, <ResearchGridBonusModel>{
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
            "square": 125,
            "name": new GameText("Better_Button"),
            "maxLevel": 3,
            "bonusPerLevel": 5,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("All_button_bonuses_are_+{%_bigger,_which_is_ballin'_since_all_button_upgrades_sans_Class_EXP_are_multiplicative!")
        }),
        new ResearchGridBonusBase(126, <ResearchGridBonusModel>{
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
            "square": 126,
            "name": new GameText("Insta_Skips"),
            "maxLevel": 2,
            "bonusPerLevel": 3,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Every_week,_you_get_+|_Insta_uses_for_The_Button_on_the_Mantaray_map,_which_let_you_skip_the_current_demand._@_Also,_+{%_chance_for_+1_use_every_day")
        }),
        new ResearchGridBonusBase(127, <ResearchGridBonusModel>{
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
            "square": 127,
            "name": new GameText("Eclectoplasmaticism"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("What_kind_of_word_is_Eclectopl..._whatever,_this_gives_you_+{%_TRUE_DMG_Multi_per_Eclectic_Sigil!")
        }),
        new ResearchGridBonusBase(128, <ResearchGridBonusModel>{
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
            "square": 128,
            "name": new GameText("Eclectic_Sigils"),
            "maxLevel": 1,
            "bonusPerLevel": 10,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Sigils_can_be_upgraded_a_5th_time_to_Eclectic!_@_NOTE:You_must_defeat_Lore_Boss_7_in_Spelunking_first!")
        }),
        new ResearchGridBonusBase(129, <ResearchGridBonusModel>{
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
            "square": 129,
            "name": new GameText("Mr_Minehead_Linguistics"),
            "maxLevel": 4,
            "bonusPerLevel": 10,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("You_can_now_speak_to_Mr_Minehead_and_play_his_Depth_Charge_game!_Also,_+{_base_Minehead_Currency/hr")
        }),
        new ResearchGridBonusBase(130, <ResearchGridBonusModel>{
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
            "square": 130,
            "name": new GameText("Legendary_Yellow_Fever"),
            "maxLevel": 3,
            "bonusPerLevel": 5,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Raises_the_Max_LV_of_certain_Yellow_Legend_Talents_by_+|._Also,_}x_Class_EXP_gain!")
        }),
        new ResearchGridBonusBase(131, <ResearchGridBonusModel>{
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
            "square": 131,
            "name": new GameText("Legendary_Red_Fever"),
            "maxLevel": 3,
            "bonusPerLevel": 5,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Raises_the_Max_LV_of_certain_Red_Legend_Talents_by_+|._@_Also,_}x_Class_EXP_gain!")
        }),
        new ResearchGridBonusBase(132, <ResearchGridBonusModel>{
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
            "square": 132,
            "name": new GameText("Legendary_Brown_Fever"),
            "maxLevel": 3,
            "bonusPerLevel": 5,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Raises_the_Max_LV_of_certain_Brown_Legend_Talents_by_+|._Also,_}x_Class_EXP_gain!")
        }),
        new ResearchGridBonusBase(133, <ResearchGridBonusModel>{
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
            "square": 133,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(134, <ResearchGridBonusModel>{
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
            "square": 134,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(135, <ResearchGridBonusModel>{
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
            "square": 135,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(136, <ResearchGridBonusModel>{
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
            "square": 136,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(137, <ResearchGridBonusModel>{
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
            "square": 137,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(138, <ResearchGridBonusModel>{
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
            "square": 138,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(139, <ResearchGridBonusModel>{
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
            "square": 139,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(140, <ResearchGridBonusModel>{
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
            "square": 140,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(141, <ResearchGridBonusModel>{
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
            "square": 141,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(142, <ResearchGridBonusModel>{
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
            "square": 142,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(143, <ResearchGridBonusModel>{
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
            "square": 143,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(144, <ResearchGridBonusModel>{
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
            "square": 144,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(145, <ResearchGridBonusModel>{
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
            "square": 145,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(146, <ResearchGridBonusModel>{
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
            "square": 146,
            "name": new GameText("Risky_Strategy"),
            "maxLevel": 2,
            "bonusPerLevel": 10,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Your_Minehead_Damage_is_boosted_by_+{%_for_every_tile_revealed_in_a_single_turn._This_resets_at_the_start_of_every_turn.")
        }),
        new ResearchGridBonusBase(147, <ResearchGridBonusModel>{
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
            "square": 147,
            "name": new GameText("Depth_Charge_Rematch!"),
            "maxLevel": 4,
            "bonusPerLevel": 25,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Gives_you_+|_more_tries_every_day_at_Mr_Minehead's_Depth_Charge!_Also,_+{%_Minehead_Currency/hr")
        }),
        new ResearchGridBonusBase(148, <ResearchGridBonusModel>{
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
            "square": 148,
            "name": new GameText("More_of_that_Minehead_Money_Pls"),
            "maxLevel": 4,
            "bonusPerLevel": 25,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Multiplies_Minehead_Currency/hr_by_}x")
        }),
        new ResearchGridBonusBase(149, <ResearchGridBonusModel>{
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
            "square": 149,
            "name": new GameText("Glimbo_Linguistics"),
            "maxLevel": 1,
            "bonusPerLevel": 15,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("You_can_now_speak_to_Glimbo,_and_make_trades_with_him!_Also_boosts_coins_dropped_by_monsters_by_}x!")
        }),
        new ResearchGridBonusBase(150, <ResearchGridBonusModel>{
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
            "square": 150,
            "name": new GameText("Masterclass_Research"),
            "maxLevel": 2,
            "bonusPerLevel": 10,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Reduces_the_cost_of_all_OG_Masterclass_upgrades_(DB,_WW,_AC)_by_{%_every_day,_FOREVER!_Total_Reduction:-&%")
        }),
        new ResearchGridBonusBase(151, <ResearchGridBonusModel>{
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
            "square": 151,
            "name": new GameText("Spelunking_Research"),
            "maxLevel": 2,
            "bonusPerLevel": 25,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Boosts_Spelunking_POW_by_+{%_every_day,_FOREVER!_@_Total_Boost:^x_POW")
        }),
        new ResearchGridBonusBase(152, <ResearchGridBonusModel>{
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
            "square": 152,
            "name": new GameText("Legendary_Green_Fever"),
            "maxLevel": 3,
            "bonusPerLevel": 5,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Raises_the_Max_LV_of_certain_Green_Legend_Talents_by_+|._Also,_}x_Class_EXP_gain!")
        }),
        new ResearchGridBonusBase(153, <ResearchGridBonusModel>{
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
            "square": 153,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(154, <ResearchGridBonusModel>{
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
            "square": 154,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(155, <ResearchGridBonusModel>{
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
            "square": 155,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(156, <ResearchGridBonusModel>{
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
            "square": 156,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(157, <ResearchGridBonusModel>{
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
            "square": 157,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(158, <ResearchGridBonusModel>{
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
            "square": 158,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(159, <ResearchGridBonusModel>{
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
            "square": 159,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(160, <ResearchGridBonusModel>{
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
            "square": 160,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(161, <ResearchGridBonusModel>{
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
            "square": 161,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(162, <ResearchGridBonusModel>{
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
            "square": 162,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(163, <ResearchGridBonusModel>{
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
            "square": 163,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(164, <ResearchGridBonusModel>{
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
            "square": 164,
            "name": new GameText("Menagerie_Missionary"),
            "maxLevel": 4,
            "bonusPerLevel": 8,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Unlocks_+|_more_Missions_for_the_Luminous_Menagerie,_so_you_can_claim_more_shells_and_rank_up!_@_Also,_+{%_hourly_Lumi_Gains")
        }),
        new ResearchGridBonusBase(165, <ResearchGridBonusModel>{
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
            "square": 165,
            "name": new GameText("Lil'_Baby_Menagerie"),
            "maxLevel": 4,
            "bonusPerLevel": 5,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Adds_a_baby_menagerie_jellyfish_here_in_town_for_quick_access_to_the_Luminous_Menagerie!_@_Also_boosts_hourly_Lumi_Gains_by_}x")
        }),
        new ResearchGridBonusBase(166, <ResearchGridBonusModel>{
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
            "square": 166,
            "name": new GameText("Minehead_Copium"),
            "maxLevel": 4,
            "bonusPerLevel": 15,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("If_your_1st_click_is_on_a_depth_charge,_50%_chance_it_wiggles_and_doesn't_count!_Happens_up_to_|_times_per_game._@_Also,_+{%_Minehead_Currency_gain!")
        }),
        new ResearchGridBonusBase(167, <ResearchGridBonusModel>{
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
            "square": 167,
            "name": new GameText("Minehead_Damagio"),
            "maxLevel": 3,
            "bonusPerLevel": 15,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Multiplies_all_damage_you_deal_in_Mr_Minehead's_Depth_Charge_by_}x")
        }),
        new ResearchGridBonusBase(168, <ResearchGridBonusModel>{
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
            "square": 168,
            "name": new GameText("Glimbo_Insider_Trading_Secrets"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("+{%_Drop_Rate_TRUE_Multi_per_100_Glimbo_Trades!_@_Total_Bonus:^x_DR")
        }),
        new ResearchGridBonusBase(169, <ResearchGridBonusModel>{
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
            "square": 169,
            "name": new GameText("Glimbo_BOGO_Offer"),
            "maxLevel": 2,
            "bonusPerLevel": 10,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Some_of_Glimbo's_trades_give_+|_additional_LVs!_This_works_retroactively._Also,_}x_Coin_gain")
        }),
        new ResearchGridBonusBase(170, <ResearchGridBonusModel>{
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
            "square": 170,
            "name": new GameText("All_Quick_All_Done"),
            "maxLevel": 3,
            "bonusPerLevel": 50,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Every_day,_the_first_'All_Quick'_use_at_the_MSA_in_World_3_gives_}x_more_Souls_and_EXP!")
        }),
        new ResearchGridBonusBase(171, <ResearchGridBonusModel>{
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
            "square": 171,
            "name": new GameText("Day_'N'_Nite"),
            "maxLevel": 4,
            "bonusPerLevel": 50,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Increases_the_Max_LV_of_all_Day_and_Night_Market_upgrades_by_+{")
        }),
        new ResearchGridBonusBase(172, <ResearchGridBonusModel>{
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
            "square": 172,
            "name": new GameText("Well_Dressed"),
            "maxLevel": 2,
            "bonusPerLevel": 25,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("The_first_MISC_Bonus_on_your_Attire_Equipment_(i.e._Clothing)_gives_}x_more_bonus!")
        }),
        new ResearchGridBonusBase(173, <ResearchGridBonusModel>{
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
            "square": 173,
            "name": new GameText("Divine_Design"),
            "maxLevel": 1,
            "bonusPerLevel": 25,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("<._Also,_+{%_Drop_Rate.")
        }),
        new ResearchGridBonusBase(174, <ResearchGridBonusModel>{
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
            "square": 174,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(175, <ResearchGridBonusModel>{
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
            "square": 175,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(176, <ResearchGridBonusModel>{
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
            "square": 176,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(177, <ResearchGridBonusModel>{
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
            "square": 177,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(178, <ResearchGridBonusModel>{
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
            "square": 178,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(179, <ResearchGridBonusModel>{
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
            "square": 179,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(180, <ResearchGridBonusModel>{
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
            "square": 180,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(181, <ResearchGridBonusModel>{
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
            "square": 181,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(182, <ResearchGridBonusModel>{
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
            "square": 182,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(183, <ResearchGridBonusModel>{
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
            "square": 183,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(184, <ResearchGridBonusModel>{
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
            "square": 184,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(185, <ResearchGridBonusModel>{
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
            "square": 185,
            "name": new GameText("Cellular_Warfare"),
            "maxLevel": 4,
            "bonusPerLevel": 5,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Multiplies_all_damage_dealt_by_your_cells_during_operations_by_}x_@_A_true_operator_must_consider_the_indirect_bloodcell_gain...")
        }),
        new ResearchGridBonusBase(186, <ResearchGridBonusModel>{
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
            "square": 186,
            "name": new GameText("Daily_Operating_Procedure"),
            "maxLevel": 4,
            "bonusPerLevel": 2,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Gives_you_+|_more_operations_to_start_every_day_at_the_Jelly_Operator_game!")
        }),
        new ResearchGridBonusBase(187, <ResearchGridBonusModel>{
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
            "square": 187,
            "name": new GameText("Jelly_Operator_Linguistics"),
            "maxLevel": 4,
            "bonusPerLevel": 10,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("You_can_now_speak_to_the_Jelly_found_in_the_Jellofish_map_to_play_the_Jelly_Operator_game!_@_Also,_}x_more_Bloodcells_gained_from_operations!")
        }),
        new ResearchGridBonusBase(188, <ResearchGridBonusModel>{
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
            "square": 188,
            "name": new GameText("Shakin'_It"),
            "maxLevel": 2,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Every_day,_you_get_another_+|_extra_uses_for_ALL_your_shakers_at_the_Sushi_Station!_@_And_+{%_chance_for_free_use_when_using_Shakers!")
        }),
        new ResearchGridBonusBase(189, <ResearchGridBonusModel>{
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
            "square": 189,
            "name": new GameText("Sushi_Station_Linguistics"),
            "maxLevel": 4,
            "bonusPerLevel": 25,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("You_can_now_speak_to_the_knife_found_in_the_map_past_Glimbo_to_play_the_Sushi_Station_game!_@_Also,_}x_more_Bucks_gained_from_your_Sushi!")
        }),
        new ResearchGridBonusBase(190, <ResearchGridBonusModel>{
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
            "square": 190,
            "name": new GameText("Masterius_Cookerius"),
            "maxLevel": 4,
            "bonusPerLevel": 75,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Multiplies_your_EXP_gain_for_Cooking_Mastery,_a_feature_unlocked_at_Rift_61,_by_a_massive_}x_@_Also_gives_+|_Yellow_PTS_to_spend_on_Meals!")
        }),
        new ResearchGridBonusBase(191, <ResearchGridBonusModel>{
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
            "square": 191,
            "name": new GameText("Royal_Rewards"),
            "maxLevel": 4,
            "bonusPerLevel": 10,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("Regal_Mobs_now_have_a_{%_chance_to_give_+3_kills_for_your_Royal_Guardian's_Orb_of_Virisimilitude_instead_of_simply_+2_kills")
        }),
        new ResearchGridBonusBase(192, <ResearchGridBonusModel>{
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
            "square": 192,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(193, <ResearchGridBonusModel>{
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
            "square": 193,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(194, <ResearchGridBonusModel>{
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
            "square": 194,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(195, <ResearchGridBonusModel>{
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
            "square": 195,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(196, <ResearchGridBonusModel>{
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
            "square": 196,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(197, <ResearchGridBonusModel>{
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
            "square": 197,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(198, <ResearchGridBonusModel>{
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
            "square": 198,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(199, <ResearchGridBonusModel>{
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
            "square": 199,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(200, <ResearchGridBonusModel>{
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
            "square": 200,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(201, <ResearchGridBonusModel>{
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
            "square": 201,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(202, <ResearchGridBonusModel>{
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
            "square": 202,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(203, <ResearchGridBonusModel>{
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
            "square": 203,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(204, <ResearchGridBonusModel>{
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
            "square": 204,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(205, <ResearchGridBonusModel>{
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
            "square": 205,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(206, <ResearchGridBonusModel>{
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
            "square": 206,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(207, <ResearchGridBonusModel>{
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
            "square": 207,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(208, <ResearchGridBonusModel>{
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
            "square": 208,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(209, <ResearchGridBonusModel>{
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
            "square": 209,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(210, <ResearchGridBonusModel>{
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
            "square": 210,
            "name": new GameText("Oresome_Munchers"),
            "maxLevel": 4,
            "bonusPerLevel": 25,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("All_of_Mining's_Ore_Munchers_now_earn_}x_more_EXP_for_Rank_up!_More_ranks,_lower_costs,_bigger_bonuses,_better_pizza_papa_jon")
        }),
        new ResearchGridBonusBase(211, <ResearchGridBonusModel>{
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
            "square": 211,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(212, <ResearchGridBonusModel>{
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
            "square": 212,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(213, <ResearchGridBonusModel>{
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
            "square": 213,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(214, <ResearchGridBonusModel>{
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
            "square": 214,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(215, <ResearchGridBonusModel>{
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
            "square": 215,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(216, <ResearchGridBonusModel>{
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
            "square": 216,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(217, <ResearchGridBonusModel>{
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
            "square": 217,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(218, <ResearchGridBonusModel>{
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
            "square": 218,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(219, <ResearchGridBonusModel>{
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
            "square": 219,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(220, <ResearchGridBonusModel>{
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
            "square": 220,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(221, <ResearchGridBonusModel>{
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
            "square": 221,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(222, <ResearchGridBonusModel>{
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
            "square": 222,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(223, <ResearchGridBonusModel>{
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
            "square": 223,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(224, <ResearchGridBonusModel>{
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
            "square": 224,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(225, <ResearchGridBonusModel>{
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
            "square": 225,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(226, <ResearchGridBonusModel>{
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
            "square": 226,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(227, <ResearchGridBonusModel>{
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
            "square": 227,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(228, <ResearchGridBonusModel>{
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
            "square": 228,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(229, <ResearchGridBonusModel>{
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
            "square": 229,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(230, <ResearchGridBonusModel>{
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
            "square": 230,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(231, <ResearchGridBonusModel>{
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
            "square": 231,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(232, <ResearchGridBonusModel>{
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
            "square": 232,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(233, <ResearchGridBonusModel>{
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
            "square": 233,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(234, <ResearchGridBonusModel>{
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
            "square": 234,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(235, <ResearchGridBonusModel>{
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
            "square": 235,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(236, <ResearchGridBonusModel>{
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
            "square": 236,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(237, <ResearchGridBonusModel>{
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
            "square": 237,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(238, <ResearchGridBonusModel>{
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
            "square": 238,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        }),
        new ResearchGridBonusBase(239, <ResearchGridBonusModel>{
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
            "square": 239,
            "name": new GameText("Name"),
            "maxLevel": 1,
            "bonusPerLevel": 1,
            "unreadColumn3": 0,
            "unreadColumn4": 0,
            "bonus": new GameText("desc")
        })    
]
}
