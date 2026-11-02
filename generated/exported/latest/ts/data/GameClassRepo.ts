import { GameClassModel } from '../model/gameClassModel';
import { GameText } from '../model/gameText';
import { LevelCurveModel } from '../model/levelCurveModel';
import { ScalingModel } from '../model/scalingModel';

export class GameClassBase { constructor(public index: number, public data: GameClassModel) { } }



export const initGameClassRepo = () => {
    return [    
        new GameClassBase(0, <GameClassModel>{
            "bonusCurve": undefined,
            "index": 0,
            "name": new GameText("0"),
            "familyBonus": new GameText("NO_FAMILY_BONUS"),
            "familyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("Z"),
            "accountBonusLevel": 0,
            "promotions": [],
            "familyBonusOrder": undefined,
            "secondCurve": undefined
        }),
        new GameClassBase(1, <GameClassModel>{
            "bonusCurve": undefined,
            "index": 1,
            "name": new GameText("BEGINNER"),
            "familyBonus": new GameText("NO_FAMILY_BONUS"),
            "familyScaling": {
                "func": "add",
                "x1": 0,
                "x2": 0
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("_Base_Damage"),
            "accountBonusLevel": 0,
            "promotions": [
                7,
                19,
                31
            ],
            "familyBonusOrder": undefined,
            "secondCurve": undefined
        }),
        new GameClassBase(2, <GameClassModel>{
            "bonusCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1,
                "x2": 5,
                "round": "",
                "formula": ""
            },
            "index": 2,
            "name": new GameText("JOURNEYMAN"),
            "familyBonus": new GameText("+{_TOTAL_LUK"),
            "familyScaling": {
                "func": "intervalAdd",
                "x1": 1,
                "x2": 5
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("%_Rare_Drop_Chance"),
            "accountBonusLevel": 9,
            "promotions": [
                3
            ],
            "familyBonusOrder": 3,
            "secondCurve": undefined
        }),
        new GameClassBase(3, <GameClassModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 6,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "index": 3,
            "name": new GameText("MAESTRO"),
            "familyBonus": new GameText("+{%_PRINTER|SAMPLE_SIZE"),
            "familyScaling": {
                "func": "decay",
                "x1": 6,
                "x2": 100
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("%_Exp_Gained|Instantly_After_Leveling_Up_a_skill"),
            "accountBonusLevel": 29,
            "promotions": [
                4
            ],
            "familyBonusOrder": 10,
            "secondCurve": undefined
        }),
        new GameClassBase(4, <GameClassModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 5,
                "x2": 250,
                "round": "",
                "formula": ""
            },
            "index": 4,
            "name": new GameText("VOIDWALKER"),
            "familyBonus": new GameText("+{%_FIGHTING|AFK_GAINS"),
            "familyScaling": {
                "func": "decay",
                "x1": 5,
                "x2": 250
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("%_bonus_exp|gain_for_all_skills"),
            "accountBonusLevel": 69,
            "promotions": [
                5
            ],
            "familyBonusOrder": 17,
            "secondCurve": undefined
        }),
        new GameClassBase(5, <GameClassModel>{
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
            "name": new GameText("INFINILYTE"),
            "familyBonus": new GameText("INFINILYTE"),
            "familyScaling": {
                "func": "add",
                "x1": 1,
                "x2": 0
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("%_bonus_exp|gain_for_Class_level"),
            "accountBonusLevel": 129,
            "promotions": [],
            "familyBonusOrder": 24,
            "secondCurve": undefined
        }),
        new GameClassBase(6, <GameClassModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 5,
                "x2": 250,
                "round": "",
                "formula": ""
            },
            "index": 6,
            "name": new GameText("RAGE_BASICS"),
            "familyBonus": new GameText("NO_FAMILY_BONUS"),
            "familyScaling": {
                "func": "decay",
                "x1": 5,
                "x2": 250
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("RAGE_BASICS"),
            "accountBonusLevel": 0,
            "promotions": [],
            "familyBonusOrder": undefined,
            "secondCurve": undefined
        }),
        new GameClassBase(7, <GameClassModel>{
            "bonusCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1,
                "x2": 5,
                "round": "",
                "formula": ""
            },
            "index": 7,
            "name": new GameText("WARRIOR"),
            "familyBonus": new GameText("+{_TOTAL_STR"),
            "familyScaling": {
                "func": "intervalAdd",
                "x1": 1,
                "x2": 5
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("WARRIOR"),
            "accountBonusLevel": 9,
            "promotions": [
                8,
                9
            ],
            "familyBonusOrder": 0,
            "secondCurve": undefined
        }),
        new GameClassBase(8, <GameClassModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "index": 8,
            "name": new GameText("BARBARIAN"),
            "familyBonus": new GameText("+{_WEAPON_POWER"),
            "familyScaling": {
                "func": "decay",
                "x1": 25,
                "x2": 100
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("BARBARIAN"),
            "accountBonusLevel": 29,
            "promotions": [
                10
            ],
            "familyBonusOrder": 4,
            "secondCurve": undefined
        }),
        new GameClassBase(9, <GameClassModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 40,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "index": 9,
            "name": new GameText("SQUIRE"),
            "familyBonus": new GameText("+{%_TOTAL_HP"),
            "familyScaling": {
                "func": "decay",
                "x1": 40,
                "x2": 100
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("SQUIRE"),
            "accountBonusLevel": 29,
            "promotions": [
                12
            ],
            "familyBonusOrder": 5,
            "secondCurve": undefined
        }),
        new GameClassBase(10, <GameClassModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 180,
                "round": "",
                "formula": ""
            },
            "index": 10,
            "name": new GameText("BLOOD_BERSERKER"),
            "familyBonus": new GameText("+{%_TOTAL_DAMAGE"),
            "familyScaling": {
                "func": "decay",
                "x1": 20,
                "x2": 180
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("BLOOD_BERSERKER"),
            "accountBonusLevel": 69,
            "promotions": [
                14
            ],
            "familyBonusOrder": 11,
            "secondCurve": undefined
        }),
        new GameClassBase(11, <GameClassModel>{
            "bonusCurve": undefined,
            "index": 11,
            "name": new GameText("NOPE"),
            "familyBonus": new GameText("NOPE"),
            "familyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("DEATH_BRINGER"),
            "accountBonusLevel": 69,
            "promotions": [
                13
            ],
            "familyBonusOrder": undefined,
            "secondCurve": undefined
        }),
        new GameClassBase(12, <GameClassModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 50,
                "x2": 150,
                "round": "",
                "formula": ""
            },
            "index": 12,
            "name": new GameText("DIVINE_KNIGHT"),
            "familyBonus": new GameText("+{%_Refinery_Speed"),
            "familyScaling": {
                "func": "decay",
                "x1": 50,
                "x2": 150
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("DIVINE_KNIGHT"),
            "accountBonusLevel": 69,
            "promotions": [
                16
            ],
            "familyBonusOrder": 12,
            "secondCurve": undefined
        }),
        new GameClassBase(13, <GameClassModel>{
            "bonusCurve": undefined,
            "index": 13,
            "name": new GameText("NOPE"),
            "familyBonus": new GameText("NOPE"),
            "familyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("ROYAL_GUARDIAN"),
            "accountBonusLevel": 69,
            "promotions": [
                17
            ],
            "familyBonusOrder": undefined,
            "secondCurve": undefined
        }),
        new GameClassBase(14, <GameClassModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 60,
                "x2": 800,
                "round": "",
                "formula": ""
            },
            "index": 14,
            "name": new GameText("DEATH_BRINGER"),
            "familyBonus": new GameText("+{%_KILL_PER_KILL"),
            "familyScaling": {
                "func": "decay",
                "x1": 60,
                "x2": 800
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 129,
            "promotions": [],
            "familyBonusOrder": 18,
            "secondCurve": undefined
        }),
        new GameClassBase(15, <GameClassModel>{
            "bonusCurve": undefined,
            "index": 15,
            "name": new GameText("FILLER"),
            "familyBonus": new GameText("FILLER"),
            "familyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 129,
            "promotions": [],
            "familyBonusOrder": undefined,
            "secondCurve": undefined
        }),
        new GameClassBase(16, <GameClassModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 10,
                "x2": 800,
                "round": "",
                "formula": ""
            },
            "index": 16,
            "name": new GameText("ROYAL_GUARDIAN"),
            "familyBonus": new GameText("+{%_DROP_RATE|MULTIPLIER"),
            "familyScaling": {
                "func": "decay",
                "x1": 10,
                "x2": 800
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 129,
            "promotions": [],
            "familyBonusOrder": 19,
            "secondCurve": undefined
        }),
        new GameClassBase(17, <GameClassModel>{
            "bonusCurve": undefined,
            "index": 17,
            "name": new GameText("FILLER"),
            "familyBonus": new GameText("FILLER"),
            "familyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 129,
            "promotions": [],
            "familyBonusOrder": undefined,
            "secondCurve": undefined
        }),
        new GameClassBase(18, <GameClassModel>{
            "bonusCurve": undefined,
            "index": 18,
            "name": new GameText("CALM_BASICS"),
            "familyBonus": new GameText("NO_FAMILY_BONUS"),
            "familyScaling": {
                "func": "add",
                "x1": 0,
                "x2": 0
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("CALM_BASICS"),
            "accountBonusLevel": 0,
            "promotions": [],
            "familyBonusOrder": undefined,
            "secondCurve": undefined
        }),
        new GameClassBase(19, <GameClassModel>{
            "bonusCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1,
                "x2": 5,
                "round": "",
                "formula": ""
            },
            "index": 19,
            "name": new GameText("ARCHER"),
            "familyBonus": new GameText("+{_TOTAL_AGI"),
            "familyScaling": {
                "func": "intervalAdd",
                "x1": 1,
                "x2": 5
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("ARCHER"),
            "accountBonusLevel": 9,
            "promotions": [
                20,
                21
            ],
            "familyBonusOrder": 1,
            "secondCurve": undefined
        }),
        new GameClassBase(20, <GameClassModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 38,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "index": 20,
            "name": new GameText("BOWMAN"),
            "familyBonus": new GameText("+{%_EXP_WHEN_FIGHT|MONSTERS_ACTIVELY"),
            "familyScaling": {
                "func": "decay",
                "x1": 38,
                "x2": 100
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("BOWMAN"),
            "accountBonusLevel": 29,
            "promotions": [
                22
            ],
            "familyBonusOrder": 6,
            "secondCurve": undefined
        }),
        new GameClassBase(21, <GameClassModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 30,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "index": 21,
            "name": new GameText("HUNTER"),
            "familyBonus": new GameText("+{%_EFFICIENCY|FOR_ALL_SKILLS"),
            "familyScaling": {
                "func": "decay",
                "x1": 30,
                "x2": 100
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("HUNTER"),
            "accountBonusLevel": 29,
            "promotions": [
                25
            ],
            "familyBonusOrder": 7,
            "secondCurve": undefined
        }),
        new GameClassBase(22, <GameClassModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 170,
                "round": "",
                "formula": ""
            },
            "index": 22,
            "name": new GameText("SIEGE_BREAKER"),
            "familyBonus": new GameText("+{%_FASTER_MINIMUM|BOAT_TRAVEL_TIME"),
            "familyScaling": {
                "func": "decay",
                "x1": 20,
                "x2": 170
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("SIEGE_BREAKER"),
            "accountBonusLevel": 69,
            "promotions": [
                23
            ],
            "familyBonusOrder": 13,
            "secondCurve": undefined
        }),
        new GameClassBase(23, <GameClassModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "index": 23,
            "name": new GameText("NOPE"),
            "familyBonus": new GameText("MAYHEIM"),
            "familyScaling": {
                "func": "decay",
                "x1": 25,
                "x2": 100
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("MAYHEIM"),
            "accountBonusLevel": 69,
            "promotions": [
                24
            ],
            "familyBonusOrder": undefined,
            "secondCurve": undefined
        }),
        new GameClassBase(24, <GameClassModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "index": 24,
            "name": new GameText("NOPE"),
            "familyBonus": new GameText("WIND_WALKER"),
            "familyScaling": {
                "func": "decay",
                "x1": 25,
                "x2": 100
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("WIND_WALKER"),
            "accountBonusLevel": 69,
            "promotions": [
                28
            ],
            "familyBonusOrder": undefined,
            "secondCurve": undefined
        }),
        new GameClassBase(25, <GameClassModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 5,
                "x2": 180,
                "round": "",
                "formula": ""
            },
            "index": 25,
            "name": new GameText("BEAST_MASTER"),
            "familyBonus": new GameText("+{%_ALL_SKILL|AFK_GAINS"),
            "familyScaling": {
                "func": "decay",
                "x1": 5,
                "x2": 180
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("BEAST_MASTER"),
            "accountBonusLevel": 69,
            "promotions": [
                29
            ],
            "familyBonusOrder": 14,
            "secondCurve": undefined
        }),
        new GameClassBase(26, <GameClassModel>{
            "bonusCurve": undefined,
            "index": 26,
            "name": new GameText("FILLER"),
            "familyBonus": new GameText("FILLER"),
            "familyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 129,
            "promotions": [],
            "familyBonusOrder": 20,
            "secondCurve": undefined
        }),
        new GameClassBase(27, <GameClassModel>{
            "bonusCurve": undefined,
            "index": 27,
            "name": new GameText("FILLER"),
            "familyBonus": new GameText("FILLER"),
            "familyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 129,
            "promotions": [],
            "familyBonusOrder": undefined,
            "secondCurve": undefined
        }),
        new GameClassBase(28, <GameClassModel>{
            "bonusCurve": undefined,
            "index": 28,
            "name": new GameText("FILLER"),
            "familyBonus": new GameText("FILLER"),
            "familyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 129,
            "promotions": [],
            "familyBonusOrder": undefined,
            "secondCurve": undefined
        }),
        new GameClassBase(29, <GameClassModel>{
            "bonusCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1.4,
                "x2": 800,
                "round": "",
                "formula": ""
            },
            "index": 29,
            "name": new GameText("WIND_WALKER"),
            "familyBonus": new GameText("{千_COINS|FROM_MOBS"),
            "familyScaling": {
                "func": "decayMulti",
                "x1": 1.4,
                "x2": 800
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 129,
            "promotions": [],
            "familyBonusOrder": 21,
            "secondCurve": undefined
        }),
        new GameClassBase(30, <GameClassModel>{
            "bonusCurve": undefined,
            "index": 30,
            "name": new GameText("SAVVY_BASICS"),
            "familyBonus": new GameText("NO_FAMILY_BONUS"),
            "familyScaling": {
                "func": "add",
                "x1": 0,
                "x2": 0
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("SAVVY_BASICS"),
            "accountBonusLevel": 0,
            "promotions": [],
            "familyBonusOrder": undefined,
            "secondCurve": undefined
        }),
        new GameClassBase(31, <GameClassModel>{
            "bonusCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1,
                "x2": 5,
                "round": "",
                "formula": ""
            },
            "index": 31,
            "name": new GameText("MAGE"),
            "familyBonus": new GameText("+{_TOTAL_WIS"),
            "familyScaling": {
                "func": "intervalAdd",
                "x1": 1,
                "x2": 5
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("WIZARD"),
            "accountBonusLevel": 9,
            "promotions": [
                32,
                33
            ],
            "familyBonusOrder": 2,
            "secondCurve": undefined
        }),
        new GameClassBase(32, <GameClassModel>{
            "bonusCurve": {
                "kind": "intervalAdd",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 1,
                "x2": 6,
                "round": "",
                "formula": ""
            },
            "index": 32,
            "name": new GameText("WIZARD"),
            "familyBonus": new GameText("+{_STAR_TAB|TALENT_POINTS"),
            "familyScaling": {
                "func": "intervalAdd",
                "x1": 1,
                "x2": 6
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 29,
            "promotions": [
                34
            ],
            "familyBonusOrder": 8,
            "secondCurve": undefined
        }),
        new GameClassBase(33, <GameClassModel>{
            "bonusCurve": {
                "kind": "decayMulti",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0.4,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "index": 33,
            "name": new GameText("SHAMAN"),
            "familyBonus": new GameText("{千@HIGHER_BONUSES|FROM_GOLDEN_FOODS"),
            "familyScaling": {
                "func": "decayMulti",
                "x1": 0.4,
                "x2": 100
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 29,
            "promotions": [
                36
            ],
            "familyBonusOrder": 9,
            "secondCurve": undefined
        }),
        new GameClassBase(34, <GameClassModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 20,
                "x2": 350,
                "round": "",
                "formula": ""
            },
            "index": 34,
            "name": new GameText("ELEMENTAL_SORCERER"),
            "familyBonus": new GameText("+{_LV_FOR_ALL|TALENTS_ABOVE_LV_1"),
            "familyScaling": {
                "func": "decay",
                "x1": 20,
                "x2": 350
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 69,
            "promotions": [
                35
            ],
            "familyBonusOrder": 15,
            "secondCurve": undefined
        }),
        new GameClassBase(35, <GameClassModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "index": 35,
            "name": new GameText("SPIRITUAL_MONK"),
            "familyBonus": new GameText("SPIRITUAL_MONK"),
            "familyScaling": {
                "func": "decay",
                "x1": 25,
                "x2": 100
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 69,
            "promotions": [
                37
            ],
            "familyBonusOrder": undefined,
            "secondCurve": undefined
        }),
        new GameClassBase(36, <GameClassModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 5,
                "x2": 180,
                "round": "",
                "formula": ""
            },
            "index": 36,
            "name": new GameText("BUBONIC_CONJUROR"),
            "familyBonus": new GameText("+{%_ALL_STAT.|STR,_AGI,_WIS,_LUK."),
            "familyScaling": {
                "func": "decay",
                "x1": 5,
                "x2": 180
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 69,
            "promotions": [
                40
            ],
            "familyBonusOrder": 16,
            "secondCurve": undefined
        }),
        new GameClassBase(37, <GameClassModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 25,
                "x2": 100,
                "round": "",
                "formula": ""
            },
            "index": 37,
            "name": new GameText("NOPE"),
            "familyBonus": new GameText("FILLER"),
            "familyScaling": {
                "func": "decay",
                "x1": 25,
                "x2": 100
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 69,
            "promotions": [
                41
            ],
            "familyBonusOrder": undefined,
            "secondCurve": undefined
        }),
        new GameClassBase(38, <GameClassModel>{
            "bonusCurve": undefined,
            "index": 38,
            "name": new GameText("FILLER"),
            "familyBonus": new GameText("FILLER"),
            "familyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 129,
            "promotions": [],
            "familyBonusOrder": 22,
            "secondCurve": undefined
        }),
        new GameClassBase(39, <GameClassModel>{
            "bonusCurve": undefined,
            "index": 39,
            "name": new GameText("FILLER"),
            "familyBonus": new GameText("FILLER"),
            "familyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 129,
            "promotions": [],
            "familyBonusOrder": undefined,
            "secondCurve": undefined
        }),
        new GameClassBase(40, <GameClassModel>{
            "bonusCurve": {
                "kind": "decay",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 12,
                "x2": 800,
                "round": "",
                "formula": ""
            },
            "index": 40,
            "name": new GameText("ARCANE_CULTIST"),
            "familyBonus": new GameText("+{%_TOTAL_DMG|MULTIPLIER"),
            "familyScaling": {
                "func": "decay",
                "x1": 12,
                "x2": 800
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 129,
            "promotions": [],
            "familyBonusOrder": 23,
            "secondCurve": undefined
        }),
        new GameClassBase(41, <GameClassModel>{
            "bonusCurve": undefined,
            "index": 41,
            "name": new GameText("FILLER"),
            "familyBonus": new GameText("FILLER"),
            "familyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "secondFamilyScaling": {
                "func": "txt",
                "x1": undefined,
                "x2": undefined
            },
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 129,
            "promotions": [],
            "familyBonusOrder": undefined,
            "secondCurve": undefined
        })    
]
}
