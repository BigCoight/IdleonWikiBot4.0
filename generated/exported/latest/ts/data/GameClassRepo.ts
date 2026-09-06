import { GameClassModel } from '../model/gameClassModel';
import { GameText } from '../model/gameText';

export class GameClassBase { constructor(public index: number, public data: GameClassModel) { } }



export const initGameClassRepo = () => {
    return [    
        new GameClassBase(0, <GameClassModel>{
            "index": 0,
            "name": new GameText("BEGINNER"),
            "familyBonus": new GameText("NO_FAMILY_BONUS"),
            "x1": undefined,
            "x2": undefined,
            "familyScaling": new GameText("txt"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("Z"),
            "accountBonusLevel": 0,
            "promotions": []
        }),
        new GameClassBase(1, <GameClassModel>{
            "index": 1,
            "name": new GameText("JOURNEYMAN"),
            "familyBonus": new GameText("NO_FAMILY_BONUS"),
            "x1": 0,
            "x2": 0,
            "familyScaling": new GameText("add"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("_Base_Damage"),
            "accountBonusLevel": 0,
            "promotions": [
                7,
                19,
                31
            ]
        }),
        new GameClassBase(2, <GameClassModel>{
            "index": 2,
            "name": new GameText("MAESTRO"),
            "familyBonus": new GameText("+{_TOTAL_LUK"),
            "x1": 1,
            "x2": 5,
            "familyScaling": new GameText("intervalAdd"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("%_Rare_Drop_Chance"),
            "accountBonusLevel": 9,
            "promotions": [
                3
            ]
        }),
        new GameClassBase(3, <GameClassModel>{
            "index": 3,
            "name": new GameText("VOIDWALKER"),
            "familyBonus": new GameText("+{%_PRINTER|SAMPLE_SIZE"),
            "x1": 6,
            "x2": 100,
            "familyScaling": new GameText("decay"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("%_Exp_Gained|Instantly_After_Leveling_Up_a_skill"),
            "accountBonusLevel": 29,
            "promotions": [
                4
            ]
        }),
        new GameClassBase(4, <GameClassModel>{
            "index": 4,
            "name": new GameText("INFINILYTE"),
            "familyBonus": new GameText("+{%_FIGHTING|AFK_GAINS"),
            "x1": 5,
            "x2": 250,
            "familyScaling": new GameText("decay"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("%_bonus_exp|gain_for_all_skills"),
            "accountBonusLevel": 69,
            "promotions": [
                5
            ]
        }),
        new GameClassBase(5, <GameClassModel>{
            "index": 5,
            "name": new GameText("RAGE_BASICS"),
            "familyBonus": new GameText("INFINILYTE"),
            "x1": 1,
            "x2": 0,
            "familyScaling": new GameText("add"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("%_bonus_exp|gain_for_Class_level"),
            "accountBonusLevel": 129,
            "promotions": []
        }),
        new GameClassBase(6, <GameClassModel>{
            "index": 6,
            "name": new GameText("WARRIOR"),
            "familyBonus": new GameText("NO_FAMILY_BONUS"),
            "x1": 5,
            "x2": 250,
            "familyScaling": new GameText("decay"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("RAGE_BASICS"),
            "accountBonusLevel": 0,
            "promotions": []
        }),
        new GameClassBase(7, <GameClassModel>{
            "index": 7,
            "name": new GameText("BARBARIAN"),
            "familyBonus": new GameText("+{_TOTAL_STR"),
            "x1": 1,
            "x2": 5,
            "familyScaling": new GameText("intervalAdd"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("WARRIOR"),
            "accountBonusLevel": 9,
            "promotions": [
                8,
                9
            ]
        }),
        new GameClassBase(8, <GameClassModel>{
            "index": 8,
            "name": new GameText("SQUIRE"),
            "familyBonus": new GameText("+{_WEAPON_POWER"),
            "x1": 25,
            "x2": 100,
            "familyScaling": new GameText("decay"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("BARBARIAN"),
            "accountBonusLevel": 29,
            "promotions": [
                10
            ]
        }),
        new GameClassBase(9, <GameClassModel>{
            "index": 9,
            "name": new GameText("BLOOD_BERSERKER"),
            "familyBonus": new GameText("+{%_TOTAL_HP"),
            "x1": 40,
            "x2": 100,
            "familyScaling": new GameText("decay"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("SQUIRE"),
            "accountBonusLevel": 29,
            "promotions": [
                12
            ]
        }),
        new GameClassBase(10, <GameClassModel>{
            "index": 10,
            "name": new GameText("NOPE"),
            "familyBonus": new GameText("+{%_TOTAL_DAMAGE"),
            "x1": 20,
            "x2": 180,
            "familyScaling": new GameText("decay"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("BLOOD_BERSERKER"),
            "accountBonusLevel": 69,
            "promotions": [
                14
            ]
        }),
        new GameClassBase(11, <GameClassModel>{
            "index": 11,
            "name": new GameText("DIVINE_KNIGHT"),
            "familyBonus": new GameText("NOPE"),
            "x1": undefined,
            "x2": undefined,
            "familyScaling": new GameText("txt"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("DEATH_BRINGER"),
            "accountBonusLevel": 69,
            "promotions": [
                13
            ]
        }),
        new GameClassBase(12, <GameClassModel>{
            "index": 12,
            "name": new GameText("NOPE"),
            "familyBonus": new GameText("+{%_Refinery_Speed"),
            "x1": 50,
            "x2": 150,
            "familyScaling": new GameText("decay"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("DIVINE_KNIGHT"),
            "accountBonusLevel": 69,
            "promotions": [
                16
            ]
        }),
        new GameClassBase(13, <GameClassModel>{
            "index": 13,
            "name": new GameText("DEATH_BRINGER"),
            "familyBonus": new GameText("NOPE"),
            "x1": undefined,
            "x2": undefined,
            "familyScaling": new GameText("txt"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("ROYAL_GUARDIAN"),
            "accountBonusLevel": 69,
            "promotions": [
                17
            ]
        }),
        new GameClassBase(14, <GameClassModel>{
            "index": 14,
            "name": new GameText("FILLER"),
            "familyBonus": new GameText("+{%_KILL_PER_KILL"),
            "x1": 60,
            "x2": 800,
            "familyScaling": new GameText("decay"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 129,
            "promotions": []
        }),
        new GameClassBase(15, <GameClassModel>{
            "index": 15,
            "name": new GameText("ROYAL_GUARDIAN"),
            "familyBonus": new GameText("FILLER"),
            "x1": undefined,
            "x2": undefined,
            "familyScaling": new GameText("txt"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 129,
            "promotions": []
        }),
        new GameClassBase(16, <GameClassModel>{
            "index": 16,
            "name": new GameText("FILLER"),
            "familyBonus": new GameText("+{%_DROP_RATE|MULTIPLIER"),
            "x1": 10,
            "x2": 800,
            "familyScaling": new GameText("decay"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 129,
            "promotions": []
        }),
        new GameClassBase(17, <GameClassModel>{
            "index": 17,
            "name": new GameText("CALM_BASICS"),
            "familyBonus": new GameText("FILLER"),
            "x1": undefined,
            "x2": undefined,
            "familyScaling": new GameText("txt"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 129,
            "promotions": []
        }),
        new GameClassBase(18, <GameClassModel>{
            "index": 18,
            "name": new GameText("ARCHER"),
            "familyBonus": new GameText("NO_FAMILY_BONUS"),
            "x1": 0,
            "x2": 0,
            "familyScaling": new GameText("add"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("CALM_BASICS"),
            "accountBonusLevel": 0,
            "promotions": []
        }),
        new GameClassBase(19, <GameClassModel>{
            "index": 19,
            "name": new GameText("BOWMAN"),
            "familyBonus": new GameText("+{_TOTAL_AGI"),
            "x1": 1,
            "x2": 5,
            "familyScaling": new GameText("intervalAdd"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("ARCHER"),
            "accountBonusLevel": 9,
            "promotions": [
                20,
                21
            ]
        }),
        new GameClassBase(20, <GameClassModel>{
            "index": 20,
            "name": new GameText("HUNTER"),
            "familyBonus": new GameText("+{%_EXP_WHEN_FIGHT|MONSTERS_ACTIVELY"),
            "x1": 38,
            "x2": 100,
            "familyScaling": new GameText("decay"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("BOWMAN"),
            "accountBonusLevel": 29,
            "promotions": [
                22
            ]
        }),
        new GameClassBase(21, <GameClassModel>{
            "index": 21,
            "name": new GameText("SIEGE_BREAKER"),
            "familyBonus": new GameText("+{%_EFFICIENCY|FOR_ALL_SKILLS"),
            "x1": 30,
            "x2": 100,
            "familyScaling": new GameText("decay"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("HUNTER"),
            "accountBonusLevel": 29,
            "promotions": [
                25
            ]
        }),
        new GameClassBase(22, <GameClassModel>{
            "index": 22,
            "name": new GameText("NOPE"),
            "familyBonus": new GameText("+{%_FASTER_MINIMUM|BOAT_TRAVEL_TIME"),
            "x1": 20,
            "x2": 170,
            "familyScaling": new GameText("decay"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("SIEGE_BREAKER"),
            "accountBonusLevel": 69,
            "promotions": [
                23
            ]
        }),
        new GameClassBase(23, <GameClassModel>{
            "index": 23,
            "name": new GameText("NOPE"),
            "familyBonus": new GameText("MAYHEIM"),
            "x1": 25,
            "x2": 100,
            "familyScaling": new GameText("decay"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("MAYHEIM"),
            "accountBonusLevel": 69,
            "promotions": [
                24
            ]
        }),
        new GameClassBase(24, <GameClassModel>{
            "index": 24,
            "name": new GameText("BEAST_MASTER"),
            "familyBonus": new GameText("WIND_WALKER"),
            "x1": 25,
            "x2": 100,
            "familyScaling": new GameText("decay"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("WIND_WALKER"),
            "accountBonusLevel": 69,
            "promotions": [
                28
            ]
        }),
        new GameClassBase(25, <GameClassModel>{
            "index": 25,
            "name": new GameText("FILLER"),
            "familyBonus": new GameText("+{%_ALL_SKILL|AFK_GAINS"),
            "x1": 5,
            "x2": 180,
            "familyScaling": new GameText("decay"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("BEAST_MASTER"),
            "accountBonusLevel": 69,
            "promotions": [
                29
            ]
        }),
        new GameClassBase(26, <GameClassModel>{
            "index": 26,
            "name": new GameText("FILLER"),
            "familyBonus": new GameText("FILLER"),
            "x1": undefined,
            "x2": undefined,
            "familyScaling": new GameText("txt"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 129,
            "promotions": []
        }),
        new GameClassBase(27, <GameClassModel>{
            "index": 27,
            "name": new GameText("FILLER"),
            "familyBonus": new GameText("FILLER"),
            "x1": undefined,
            "x2": undefined,
            "familyScaling": new GameText("txt"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 129,
            "promotions": []
        }),
        new GameClassBase(28, <GameClassModel>{
            "index": 28,
            "name": new GameText("WIND_WALKER"),
            "familyBonus": new GameText("FILLER"),
            "x1": undefined,
            "x2": undefined,
            "familyScaling": new GameText("txt"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 129,
            "promotions": []
        }),
        new GameClassBase(29, <GameClassModel>{
            "index": 29,
            "name": new GameText("SAVVY_BASICS"),
            "familyBonus": new GameText("{千_COINS|FROM_MOBS"),
            "x1": 1.4,
            "x2": 800,
            "familyScaling": new GameText("decayMulti"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 129,
            "promotions": []
        }),
        new GameClassBase(30, <GameClassModel>{
            "index": 30,
            "name": new GameText("MAGE"),
            "familyBonus": new GameText("NO_FAMILY_BONUS"),
            "x1": 0,
            "x2": 0,
            "familyScaling": new GameText("add"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("SAVVY_BASICS"),
            "accountBonusLevel": 0,
            "promotions": []
        }),
        new GameClassBase(31, <GameClassModel>{
            "index": 31,
            "name": new GameText("WIZARD"),
            "familyBonus": new GameText("+{_TOTAL_WIS"),
            "x1": 1,
            "x2": 5,
            "familyScaling": new GameText("intervalAdd"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("WIZARD"),
            "accountBonusLevel": 9,
            "promotions": [
                32,
                33
            ]
        }),
        new GameClassBase(32, <GameClassModel>{
            "index": 32,
            "name": new GameText("SHAMAN"),
            "familyBonus": new GameText("+{_STAR_TAB|TALENT_POINTS"),
            "x1": 1,
            "x2": 6,
            "familyScaling": new GameText("intervalAdd"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 29,
            "promotions": [
                34
            ]
        }),
        new GameClassBase(33, <GameClassModel>{
            "index": 33,
            "name": new GameText("ELEMENTAL_SORCERER"),
            "familyBonus": new GameText("{千@HIGHER_BONUSES|FROM_GOLDEN_FOODS"),
            "x1": 0.4,
            "x2": 100,
            "familyScaling": new GameText("decayMulti"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 29,
            "promotions": [
                36
            ]
        }),
        new GameClassBase(34, <GameClassModel>{
            "index": 34,
            "name": new GameText("SPIRITUAL_MONK"),
            "familyBonus": new GameText("+{_LV_FOR_ALL|TALENTS_ABOVE_LV_1"),
            "x1": 20,
            "x2": 350,
            "familyScaling": new GameText("decay"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 69,
            "promotions": [
                35
            ]
        }),
        new GameClassBase(35, <GameClassModel>{
            "index": 35,
            "name": new GameText("BUBONIC_CONJUROR"),
            "familyBonus": new GameText("SPIRITUAL_MONK"),
            "x1": 25,
            "x2": 100,
            "familyScaling": new GameText("decay"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 69,
            "promotions": [
                37
            ]
        }),
        new GameClassBase(36, <GameClassModel>{
            "index": 36,
            "name": new GameText("NOPE"),
            "familyBonus": new GameText("+{%_ALL_STAT.|STR,_AGI,_WIS,_LUK."),
            "x1": 5,
            "x2": 180,
            "familyScaling": new GameText("decay"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 69,
            "promotions": [
                40
            ]
        }),
        new GameClassBase(37, <GameClassModel>{
            "index": 37,
            "name": new GameText("FILLER"),
            "familyBonus": new GameText("FILLER"),
            "x1": 25,
            "x2": 100,
            "familyScaling": new GameText("decay"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 69,
            "promotions": [
                41
            ]
        }),
        new GameClassBase(38, <GameClassModel>{
            "index": 38,
            "name": new GameText("FILLER"),
            "familyBonus": new GameText("FILLER"),
            "x1": undefined,
            "x2": undefined,
            "familyScaling": new GameText("txt"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 129,
            "promotions": []
        }),
        new GameClassBase(39, <GameClassModel>{
            "index": 39,
            "name": new GameText("ARCANE_CULTIST"),
            "familyBonus": new GameText("FILLER"),
            "x1": undefined,
            "x2": undefined,
            "familyScaling": new GameText("txt"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 129,
            "promotions": []
        }),
        new GameClassBase(40, <GameClassModel>{
            "index": 40,
            "name": new GameText("FILLER"),
            "familyBonus": new GameText("+{%_TOTAL_DMG|MULTIPLIER"),
            "x1": 12,
            "x2": 800,
            "familyScaling": new GameText("decay"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 129,
            "promotions": []
        }),
        new GameClassBase(41, <GameClassModel>{
            "index": 41,
            "name": new GameText("MINING"),
            "familyBonus": new GameText("FILLER"),
            "x1": undefined,
            "x2": undefined,
            "familyScaling": new GameText("txt"),
            "x3": new GameText("_"),
            "x4": new GameText("_"),
            "x5": new GameText("txt"),
            "accountBonus": new GameText("FILLER"),
            "accountBonusLevel": 129,
            "promotions": []
        })    
]
}
