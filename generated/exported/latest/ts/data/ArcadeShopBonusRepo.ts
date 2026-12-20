import { UnitEnum } from '../enum/unitEnum';
import { ArcadeRewordingModel } from '../model/arcadeRewordingModel';
import { ArcadeShopBonusModel } from '../model/arcadeShopBonusModel';
import { LevelCurveModel } from '../model/levelCurveModel';

export class ArcadeShopBonusBase { constructor(public index: number, public data: ArcadeShopBonusModel) { } }



export const initArcadeShopBonusRepo = () => {
    return [    
        new ArcadeShopBonusBase(0, <ArcadeShopBonusModel>{
            "index": 0,
            "order": 1,
            "effect": "+{ Base Damage",
            "bonus": "Base Damage",
            "unit": UnitEnum.FLAT,
            "curve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(1, <ArcadeShopBonusModel>{
            "index": 1,
            "order": 2,
            "effect": "+{ Base Defence",
            "bonus": "Base Defence",
            "unit": UnitEnum.FLAT,
            "curve": {
                "kind": "add",
                "per": 0.2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(2, <ArcadeShopBonusModel>{
            "index": 2,
            "order": 3,
            "effect": "+{% Total Accuracy",
            "bonus": "Total Accuracy",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 60,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(3, <ArcadeShopBonusModel>{
            "index": 3,
            "order": 4,
            "effect": "+{% Mining EXP gain",
            "bonus": "Mining EXP gain",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 60,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(4, <ArcadeShopBonusModel>{
            "index": 4,
            "order": 5,
            "effect": "+{% Fishing EXP gain",
            "bonus": "Fishing EXP gain",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 60,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(5, <ArcadeShopBonusModel>{
            "index": 5,
            "order": 6,
            "effect": "+{% Sample Size",
            "bonus": "Sample Size",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 4,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(6, <ArcadeShopBonusModel>{
            "index": 6,
            "order": 7,
            "effect": "+{% AFK Gains Rate",
            "bonus": "AFK Gains Rate",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 4,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(7, <ArcadeShopBonusModel>{
            "index": 7,
            "order": 8,
            "effect": "+{ Cap for all Liquids",
            "bonus": "Cap for all Liquids",
            "unit": UnitEnum.FLAT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(8, <ArcadeShopBonusModel>{
            "index": 8,
            "order": 9,
            "effect": "+{% Multikill per Tier",
            "bonus": "Multikill per Tier",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(9, <ArcadeShopBonusModel>{
            "index": 9,
            "order": 10,
            "effect": "+{% Catching EXP gain",
            "bonus": "Catching EXP gain",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(10, <ArcadeShopBonusModel>{
            "index": 10,
            "order": 11,
            "effect": "+{% Cash from Mobs",
            "bonus": "Cash from Mobs",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(11, <ArcadeShopBonusModel>{
            "index": 11,
            "order": 12,
            "effect": "+{% Cash from Mobs",
            "bonus": "Cash from Mobs",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(12, <ArcadeShopBonusModel>{
            "index": 12,
            "order": 13,
            "effect": "+{% Class EXP gain",
            "bonus": "Class EXP gain",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(13, <ArcadeShopBonusModel>{
            "index": 13,
            "order": 14,
            "effect": "+{% Shiny Chance",
            "bonus": "Shiny Chance",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(14, <ArcadeShopBonusModel>{
            "index": 14,
            "order": 15,
            "effect": "+{% Trapping EXP",
            "bonus": "Trapping EXP",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(15, <ArcadeShopBonusModel>{
            "index": 15,
            "order": 16,
            "effect": "+{ Starting TD Pts",
            "bonus": "Starting TD Pts",
            "unit": UnitEnum.FLAT,
            "curve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(16, <ArcadeShopBonusModel>{
            "index": 16,
            "order": 17,
            "effect": "+{ Tab 1 Talent Pt",
            "bonus": "Tab 1 Talent Pt",
            "unit": UnitEnum.FLAT,
            "curve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1,
                "x2": 10,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(17, <ArcadeShopBonusModel>{
            "index": 17,
            "order": 18,
            "effect": "+{ Weapon Power",
            "bonus": "Weapon Power",
            "unit": UnitEnum.FLAT,
            "curve": {
                "kind": "add",
                "per": 0.07,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(18, <ArcadeShopBonusModel>{
            "index": 18,
            "order": 19,
            "effect": "+{% Skill EXP gain",
            "bonus": "Skill EXP gain",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(19, <ArcadeShopBonusModel>{
            "index": 19,
            "order": 20,
            "effect": "+{ Base STR",
            "bonus": "Base STR",
            "unit": UnitEnum.FLAT,
            "curve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(20, <ArcadeShopBonusModel>{
            "index": 20,
            "order": 21,
            "effect": "+{ Base AGI",
            "bonus": "Base AGI",
            "unit": UnitEnum.FLAT,
            "curve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(21, <ArcadeShopBonusModel>{
            "index": 21,
            "order": 22,
            "effect": "+{ Base WIS",
            "bonus": "Base WIS",
            "unit": UnitEnum.FLAT,
            "curve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(22, <ArcadeShopBonusModel>{
            "index": 22,
            "order": 23,
            "effect": "+{ Base LUK",
            "bonus": "Base LUK",
            "unit": UnitEnum.FLAT,
            "curve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(23, <ArcadeShopBonusModel>{
            "index": 23,
            "order": 24,
            "effect": "}x Trapping Critters",
            "bonus": "Trapping Critters",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [
                {
                    "build": "1.23",
                    "effect": "+{% Trapping Critters",
                    "bonus": undefined,
                    "unit": UnitEnum.PERCENT
                }
            ]
        }),
        new ArcadeShopBonusBase(24, <ArcadeShopBonusModel>{
            "index": 24,
            "order": 25,
            "effect": "}x Worship Souls",
            "bonus": "Worship Souls",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [
                {
                    "build": "1.23",
                    "effect": "+{% Worship Souls",
                    "bonus": undefined,
                    "unit": UnitEnum.PERCENT
                }
            ]
        }),
        new ArcadeShopBonusBase(25, <ArcadeShopBonusModel>{
            "index": 25,
            "order": 26,
            "effect": "+{% Refinery Speed",
            "bonus": "Refinery Speed",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(26, <ArcadeShopBonusModel>{
            "index": 26,
            "order": 27,
            "effect": "+{% Forge Capacity",
            "bonus": "Forge Capacity",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(27, <ArcadeShopBonusModel>{
            "index": 27,
            "order": 28,
            "effect": "+{% Drop Rate",
            "bonus": "Drop Rate",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(28, <ArcadeShopBonusModel>{
            "index": 28,
            "order": 29,
            "effect": "}x Cooking Speed",
            "bonus": "Cooking Speed",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [
                {
                    "build": "1.23",
                    "effect": "+{% Cook SPD multi",
                    "bonus": "Cook SPD multi",
                    "unit": UnitEnum.PERCENT
                }
            ]
        }),
        new ArcadeShopBonusBase(29, <ArcadeShopBonusModel>{
            "index": 29,
            "order": 30,
            "effect": "+{% Lab EXP gain",
            "bonus": "Lab EXP gain",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(30, <ArcadeShopBonusModel>{
            "index": 30,
            "order": 31,
            "effect": "+{% Breed Mob DMG",
            "bonus": "Breed Mob DMG",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [
                {
                    "build": "1.05",
                    "effect": "+{% Breed Pet DMG",
                    "bonus": "Breed Pet DMG",
                    "unit": undefined
                }
            ]
        }),
        new ArcadeShopBonusBase(31, <ArcadeShopBonusModel>{
            "index": 31,
            "order": 32,
            "effect": "+{% Nugget Regen",
            "bonus": "Nugget Regen",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(32, <ArcadeShopBonusModel>{
            "index": 32,
            "order": 33,
            "effect": "+{% Artifact Find",
            "bonus": "Artifact Find",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [
                {
                    "build": "1.00",
                    "effect": "+{% Arti Find",
                    "bonus": "Arti Find",
                    "unit": undefined
                }
            ]
        }),
        new ArcadeShopBonusBase(33, <ArcadeShopBonusModel>{
            "index": 33,
            "order": 34,
            "effect": "+{% Sailing Loot",
            "bonus": "Sailing Loot",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(34, <ArcadeShopBonusModel>{
            "index": 34,
            "order": 35,
            "effect": "+{% W Ess gain",
            "bonus": "W Ess gain",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(35, <ArcadeShopBonusModel>{
            "index": 35,
            "order": 36,
            "effect": "+{% Jade gain",
            "bonus": "Jade gain",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(36, <ArcadeShopBonusModel>{
            "index": 36,
            "order": 37,
            "effect": "+{% Farming EXP",
            "bonus": "Farming EXP",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(37, <ArcadeShopBonusModel>{
            "index": 37,
            "order": 38,
            "effect": "+{% Divinity EXP",
            "bonus": "Divinity EXP",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(38, <ArcadeShopBonusModel>{
            "index": 38,
            "order": 39,
            "effect": "}x Villager XP multi",
            "bonus": "Villager XP multi",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [
                {
                    "build": "1.23",
                    "effect": "+{% Villager XP multi",
                    "bonus": undefined,
                    "unit": UnitEnum.PERCENT
                }
            ]
        }),
        new ArcadeShopBonusBase(39, <ArcadeShopBonusModel>{
            "index": 39,
            "order": 40,
            "effect": "+{% Gold Ball Gain",
            "bonus": "Gold Ball Gain",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(40, <ArcadeShopBonusModel>{
            "index": 40,
            "order": 41,
            "effect": "+{% Deathbringer Bones",
            "bonus": "Deathbringer Bones",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(41, <ArcadeShopBonusModel>{
            "index": 41,
            "order": 42,
            "effect": "+{% Equinox Fill Rate",
            "bonus": "Equinox Fill Rate",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "add",
                "per": 0.75,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(42, <ArcadeShopBonusModel>{
            "index": 42,
            "order": 43,
            "effect": "+{% Monument AFK",
            "bonus": "Monument AFK",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "add",
                "per": 0.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(43, <ArcadeShopBonusModel>{
            "index": 43,
            "order": 44,
            "effect": "}x Sigil EXP gains",
            "bonus": "Sigil EXP gains",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [
                {
                    "build": "1.23",
                    "effect": "+{% Sigil Speed",
                    "bonus": "Sigil Speed",
                    "unit": UnitEnum.PERCENT
                }
            ]
        }),
        new ArcadeShopBonusBase(44, <ArcadeShopBonusModel>{
            "index": 44,
            "order": 45,
            "effect": "+{% Construction Build",
            "bonus": "Construction Build",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(45, <ArcadeShopBonusModel>{
            "index": 45,
            "order": 46,
            "effect": "+{% Burger",
            "bonus": "Burger",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(46, <ArcadeShopBonusModel>{
            "index": 46,
            "order": 47,
            "effect": "+{% Total Damage",
            "bonus": "Total Damage",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "add",
                "per": 2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(47, <ArcadeShopBonusModel>{
            "index": 47,
            "order": 48,
            "effect": "+{% Windwalker Dust",
            "bonus": "Windwalker Dust",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(48, <ArcadeShopBonusModel>{
            "index": 48,
            "order": 49,
            "effect": "}x Medallion Chance",
            "bonus": "Medallion Chance",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "add",
                "per": 0.5,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [
                {
                    "build": "1.23",
                    "effect": "+{% Medallion Chance",
                    "bonus": undefined,
                    "unit": UnitEnum.PERCENT
                }
            ]
        }),
        new ArcadeShopBonusBase(49, <ArcadeShopBonusModel>{
            "index": 49,
            "order": 50,
            "effect": "}x Breedability Rate",
            "bonus": "Breedability Rate",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [
                {
                    "build": "1.23",
                    "effect": "+{% Breedability Rate",
                    "bonus": undefined,
                    "unit": UnitEnum.PERCENT
                }
            ]
        }),
        new ArcadeShopBonusBase(50, <ArcadeShopBonusModel>{
            "index": 50,
            "order": 51,
            "effect": "+{% Arcane Tachyons",
            "bonus": "Arcane Tachyons",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "add",
                "per": 1,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(51, <ArcadeShopBonusModel>{
            "index": 51,
            "order": 52,
            "effect": "+{% Emperor Bonuses",
            "bonus": "Emperor Bonuses",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "add",
                "per": 0.2,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(52, <ArcadeShopBonusModel>{
            "index": 52,
            "order": 53,
            "effect": "+{% Sneaking XP multi",
            "bonus": "Sneaking XP multi",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(53, <ArcadeShopBonusModel>{
            "index": 53,
            "order": 54,
            "effect": "}x Summon XP multi",
            "bonus": "Summon XP multi",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [
                {
                    "build": "1.23",
                    "effect": "+{% Summon XP multi",
                    "bonus": undefined,
                    "unit": UnitEnum.PERCENT
                }
            ]
        }),
        new ArcadeShopBonusBase(54, <ArcadeShopBonusModel>{
            "index": 54,
            "order": 55,
            "effect": "+{% Prisma Bonuses",
            "bonus": "Prisma Bonuses",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(55, <ArcadeShopBonusModel>{
            "index": 55,
            "order": 56,
            "effect": "}x Spelunking Amber",
            "bonus": "Spelunking Amber",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [
                {
                    "build": "1.23",
                    "effect": "+{% Spelunking Amber",
                    "bonus": undefined,
                    "unit": UnitEnum.PERCENT
                }
            ]
        }),
        new ArcadeShopBonusBase(56, <ArcadeShopBonusModel>{
            "index": 56,
            "order": 57,
            "effect": "+{% Spelunk XP multi",
            "bonus": "Spelunk XP multi",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(57, <ArcadeShopBonusModel>{
            "index": 57,
            "order": 58,
            "effect": "+{% Daily Coral",
            "bonus": "Daily Coral",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(58, <ArcadeShopBonusModel>{
            "index": 58,
            "order": 59,
            "effect": "+{% Palette Luck",
            "bonus": "Palette Luck",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(59, <ArcadeShopBonusModel>{
            "index": 59,
            "order": 60,
            "effect": "+{% Meritocracy Bonus",
            "bonus": "Meritocracy Bonus",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(60, <ArcadeShopBonusModel>{
            "index": 60,
            "order": 61,
            "effect": "+{% Class XP multi",
            "bonus": "Class XP multi",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(61, <ArcadeShopBonusModel>{
            "index": 61,
            "order": 62,
            "effect": "+{% Kruk Bubble LVs",
            "bonus": "Kruk Bubble LVs",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(62, <ArcadeShopBonusModel>{
            "index": 62,
            "order": 63,
            "effect": "}x Minehead Currency",
            "bonus": "Minehead Currency",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [
                {
                    "build": "1.23",
                    "effect": "+{% Minehead Currency",
                    "bonus": undefined,
                    "unit": UnitEnum.PERCENT
                }
            ]
        }),
        new ArcadeShopBonusBase(63, <ArcadeShopBonusModel>{
            "index": 63,
            "order": 64,
            "effect": "}x Research XP",
            "bonus": "Research XP",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [
                {
                    "build": "1.23",
                    "effect": "+{% Research XP",
                    "bonus": undefined,
                    "unit": UnitEnum.PERCENT
                }
            ]
        }),
        new ArcadeShopBonusBase(64, <ArcadeShopBonusModel>{
            "index": 64,
            "order": 65,
            "effect": "+{% Megacrop Chance",
            "bonus": "Megacrop Chance",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(65, <ArcadeShopBonusModel>{
            "index": 65,
            "order": 66,
            "effect": "+{% New Crown Chance",
            "bonus": "New Crown Chance",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 15,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(66, <ArcadeShopBonusModel>{
            "index": 66,
            "order": 67,
            "effect": "+{% Artifact Find",
            "bonus": "Artifact Find",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 60,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(67, <ArcadeShopBonusModel>{
            "index": 67,
            "order": 68,
            "effect": "}x Sushi Bucks",
            "bonus": "Sushi Bucks",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [
                {
                    "build": "1.23",
                    "effect": "+{% Sushi Bucks",
                    "bonus": undefined,
                    "unit": UnitEnum.PERCENT
                }
            ]
        }),
        new ArcadeShopBonusBase(68, <ArcadeShopBonusModel>{
            "index": 68,
            "order": 69,
            "effect": "}x Fountain Speed",
            "bonus": "Fountain Speed",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [
                {
                    "build": "1.23",
                    "effect": "+{% Fountain Speed",
                    "bonus": undefined,
                    "unit": UnitEnum.PERCENT
                }
            ]
        }),
        new ArcadeShopBonusBase(69, <ArcadeShopBonusModel>{
            "index": 69,
            "order": 70,
            "effect": "+{% Cook Mastery EXP",
            "bonus": "Cook Mastery EXP",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(70, <ArcadeShopBonusModel>{
            "index": 70,
            "order": 71,
            "effect": "+{% Kingdom Resources",
            "bonus": "Kingdom Resources",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 6,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(71, <ArcadeShopBonusModel>{
            "index": 71,
            "order": 72,
            "effect": "+{% Marble Drop Rate",
            "bonus": "Marble Drop Rate",
            "unit": UnitEnum.PERCENT,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 3,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(72, <ArcadeShopBonusModel>{
            "index": 72,
            "order": 73,
            "effect": "}x Jelly Bloodcells",
            "bonus": "Jelly Bloodcells",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": [
                {
                    "build": "1.23",
                    "effect": "+{% Jelly Bloodcells",
                    "bonus": undefined,
                    "unit": UnitEnum.PERCENT
                }
            ]
        }),
        new ArcadeShopBonusBase(73, <ArcadeShopBonusModel>{
            "index": 73,
            "order": 74,
            "effect": "}x hourly Lumi Gain",
            "bonus": "hourly Lumi Gain",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(74, <ArcadeShopBonusModel>{
            "index": 74,
            "order": 75,
            "effect": "}x Mining EXP Gain",
            "bonus": "Mining EXP Gain",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(75, <ArcadeShopBonusModel>{
            "index": 75,
            "order": 76,
            "effect": "}x Mining Efficiency",
            "bonus": "Mining Efficiency",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 100,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        }),
        new ArcadeShopBonusBase(76, <ArcadeShopBonusModel>{
            "index": 76,
            "order": 77,
            "effect": "}x Ore Muncher EXP",
            "bonus": "Ore Muncher EXP",
            "unit": UnitEnum.MULTIPLIER,
            "curve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "maxLevel": 100,
            "topLevel": 102,
            "history": []
        })    
]
}
