import { GameClassModel } from '../model/gameClassModel';

export class GameClassBase { constructor(public index: number, public data: GameClassModel) { } }



export const initGameClassRepo = () => {
    return [    
        new GameClassBase(0, <GameClassModel>{
            "index": 0,
            "name": "BEGINNER",
            "familyBonus": "NO FAMILY BONUS",
            "x1": undefined,
            "x2": undefined,
            "familyScaling": "txt",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "Z",
            "accountBonusLevel": 0,
            "promotions": []
        }),
        new GameClassBase(1, <GameClassModel>{
            "index": 1,
            "name": "JOURNEYMAN",
            "familyBonus": "NO FAMILY BONUS",
            "x1": 0,
            "x2": 0,
            "familyScaling": "add",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "Base Damage",
            "accountBonusLevel": 0,
            "promotions": [
                7,
                19,
                31
            ]
        }),
        new GameClassBase(2, <GameClassModel>{
            "index": 2,
            "name": "MAESTRO",
            "familyBonus": "+{ TOTAL LUK",
            "x1": 1,
            "x2": 5,
            "familyScaling": "intervalAdd",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "% Rare Drop Chance",
            "accountBonusLevel": 9,
            "promotions": [
                3
            ]
        }),
        new GameClassBase(3, <GameClassModel>{
            "index": 3,
            "name": "VOIDWALKER",
            "familyBonus": "+{% PRINTER SAMPLE SIZE",
            "x1": 6,
            "x2": 100,
            "familyScaling": "decay",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "% Exp Gained Instantly After Leveling Up a skill",
            "accountBonusLevel": 29,
            "promotions": [
                4
            ]
        }),
        new GameClassBase(4, <GameClassModel>{
            "index": 4,
            "name": "INFINILYTE",
            "familyBonus": "+{% FIGHTING AFK GAINS",
            "x1": 5,
            "x2": 250,
            "familyScaling": "decay",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "% bonus exp gain for all skills",
            "accountBonusLevel": 69,
            "promotions": [
                5
            ]
        }),
        new GameClassBase(5, <GameClassModel>{
            "index": 5,
            "name": "RAGE BASICS",
            "familyBonus": "INFINILYTE",
            "x1": 1,
            "x2": 0,
            "familyScaling": "add",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "% bonus exp gain for Class level",
            "accountBonusLevel": 129,
            "promotions": []
        }),
        new GameClassBase(6, <GameClassModel>{
            "index": 6,
            "name": "WARRIOR",
            "familyBonus": "NO FAMILY BONUS",
            "x1": 5,
            "x2": 250,
            "familyScaling": "decay",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "RAGE BASICS",
            "accountBonusLevel": 0,
            "promotions": []
        }),
        new GameClassBase(7, <GameClassModel>{
            "index": 7,
            "name": "BARBARIAN",
            "familyBonus": "+{ TOTAL STR",
            "x1": 1,
            "x2": 5,
            "familyScaling": "intervalAdd",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "WARRIOR",
            "accountBonusLevel": 9,
            "promotions": [
                8,
                9
            ]
        }),
        new GameClassBase(8, <GameClassModel>{
            "index": 8,
            "name": "SQUIRE",
            "familyBonus": "+{ WEAPON POWER",
            "x1": 25,
            "x2": 100,
            "familyScaling": "decay",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "BARBARIAN",
            "accountBonusLevel": 29,
            "promotions": [
                10
            ]
        }),
        new GameClassBase(9, <GameClassModel>{
            "index": 9,
            "name": "BLOOD BERSERKER",
            "familyBonus": "+{% TOTAL HP",
            "x1": 40,
            "x2": 100,
            "familyScaling": "decay",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "SQUIRE",
            "accountBonusLevel": 29,
            "promotions": [
                12
            ]
        }),
        new GameClassBase(10, <GameClassModel>{
            "index": 10,
            "name": "NOPE",
            "familyBonus": "+{% TOTAL DAMAGE",
            "x1": 20,
            "x2": 180,
            "familyScaling": "decay",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "BLOOD BERSERKER",
            "accountBonusLevel": 69,
            "promotions": [
                14
            ]
        }),
        new GameClassBase(11, <GameClassModel>{
            "index": 11,
            "name": "DIVINE KNIGHT",
            "familyBonus": "NOPE",
            "x1": undefined,
            "x2": undefined,
            "familyScaling": "txt",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "DEATH BRINGER",
            "accountBonusLevel": 69,
            "promotions": [
                13
            ]
        }),
        new GameClassBase(12, <GameClassModel>{
            "index": 12,
            "name": "NOPE",
            "familyBonus": "+{% Refinery Speed",
            "x1": 50,
            "x2": 150,
            "familyScaling": "decay",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "DIVINE KNIGHT",
            "accountBonusLevel": 69,
            "promotions": [
                16
            ]
        }),
        new GameClassBase(13, <GameClassModel>{
            "index": 13,
            "name": "DEATH BRINGER",
            "familyBonus": "NOPE",
            "x1": undefined,
            "x2": undefined,
            "familyScaling": "txt",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "ROYAL GUARDIAN",
            "accountBonusLevel": 69,
            "promotions": [
                17
            ]
        }),
        new GameClassBase(14, <GameClassModel>{
            "index": 14,
            "name": "FILLER",
            "familyBonus": "+{% KILL PER KILL",
            "x1": 60,
            "x2": 800,
            "familyScaling": "decay",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "FILLER",
            "accountBonusLevel": 129,
            "promotions": []
        }),
        new GameClassBase(15, <GameClassModel>{
            "index": 15,
            "name": "ROYAL GUARDIAN",
            "familyBonus": "FILLER",
            "x1": undefined,
            "x2": undefined,
            "familyScaling": "txt",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "FILLER",
            "accountBonusLevel": 129,
            "promotions": []
        }),
        new GameClassBase(16, <GameClassModel>{
            "index": 16,
            "name": "FILLER",
            "familyBonus": "+{% DROP RATE MULTIPLIER",
            "x1": 10,
            "x2": 800,
            "familyScaling": "decay",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "FILLER",
            "accountBonusLevel": 129,
            "promotions": []
        }),
        new GameClassBase(17, <GameClassModel>{
            "index": 17,
            "name": "CALM BASICS",
            "familyBonus": "FILLER",
            "x1": undefined,
            "x2": undefined,
            "familyScaling": "txt",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "FILLER",
            "accountBonusLevel": 129,
            "promotions": []
        }),
        new GameClassBase(18, <GameClassModel>{
            "index": 18,
            "name": "ARCHER",
            "familyBonus": "NO FAMILY BONUS",
            "x1": 0,
            "x2": 0,
            "familyScaling": "add",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "CALM BASICS",
            "accountBonusLevel": 0,
            "promotions": []
        }),
        new GameClassBase(19, <GameClassModel>{
            "index": 19,
            "name": "BOWMAN",
            "familyBonus": "+{ TOTAL AGI",
            "x1": 1,
            "x2": 5,
            "familyScaling": "intervalAdd",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "ARCHER",
            "accountBonusLevel": 9,
            "promotions": [
                20,
                21
            ]
        }),
        new GameClassBase(20, <GameClassModel>{
            "index": 20,
            "name": "HUNTER",
            "familyBonus": "+{% EXP WHEN FIGHT MONSTERS ACTIVELY",
            "x1": 38,
            "x2": 100,
            "familyScaling": "decay",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "BOWMAN",
            "accountBonusLevel": 29,
            "promotions": [
                22
            ]
        }),
        new GameClassBase(21, <GameClassModel>{
            "index": 21,
            "name": "SIEGE BREAKER",
            "familyBonus": "+{% EFFICIENCY FOR ALL SKILLS",
            "x1": 30,
            "x2": 100,
            "familyScaling": "decay",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "HUNTER",
            "accountBonusLevel": 29,
            "promotions": [
                25
            ]
        }),
        new GameClassBase(22, <GameClassModel>{
            "index": 22,
            "name": "NOPE",
            "familyBonus": "+{% FASTER MINIMUM BOAT TRAVEL TIME",
            "x1": 20,
            "x2": 170,
            "familyScaling": "decay",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "SIEGE BREAKER",
            "accountBonusLevel": 69,
            "promotions": [
                23
            ]
        }),
        new GameClassBase(23, <GameClassModel>{
            "index": 23,
            "name": "NOPE",
            "familyBonus": "MAYHEIM",
            "x1": 25,
            "x2": 100,
            "familyScaling": "decay",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "MAYHEIM",
            "accountBonusLevel": 69,
            "promotions": [
                24
            ]
        }),
        new GameClassBase(24, <GameClassModel>{
            "index": 24,
            "name": "BEAST MASTER",
            "familyBonus": "WIND WALKER",
            "x1": 25,
            "x2": 100,
            "familyScaling": "decay",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "WIND WALKER",
            "accountBonusLevel": 69,
            "promotions": [
                28
            ]
        }),
        new GameClassBase(25, <GameClassModel>{
            "index": 25,
            "name": "FILLER",
            "familyBonus": "+{% ALL SKILL AFK GAINS",
            "x1": 5,
            "x2": 180,
            "familyScaling": "decay",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "BEAST MASTER",
            "accountBonusLevel": 69,
            "promotions": [
                29
            ]
        }),
        new GameClassBase(26, <GameClassModel>{
            "index": 26,
            "name": "FILLER",
            "familyBonus": "FILLER",
            "x1": undefined,
            "x2": undefined,
            "familyScaling": "txt",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "FILLER",
            "accountBonusLevel": 129,
            "promotions": []
        }),
        new GameClassBase(27, <GameClassModel>{
            "index": 27,
            "name": "FILLER",
            "familyBonus": "FILLER",
            "x1": undefined,
            "x2": undefined,
            "familyScaling": "txt",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "FILLER",
            "accountBonusLevel": 129,
            "promotions": []
        }),
        new GameClassBase(28, <GameClassModel>{
            "index": 28,
            "name": "WIND WALKER",
            "familyBonus": "FILLER",
            "x1": undefined,
            "x2": undefined,
            "familyScaling": "txt",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "FILLER",
            "accountBonusLevel": 129,
            "promotions": []
        }),
        new GameClassBase(29, <GameClassModel>{
            "index": 29,
            "name": "SAVVY BASICS",
            "familyBonus": "{千 COINS FROM MOBS",
            "x1": 1.4,
            "x2": 800,
            "familyScaling": "decayMulti",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "FILLER",
            "accountBonusLevel": 129,
            "promotions": []
        }),
        new GameClassBase(30, <GameClassModel>{
            "index": 30,
            "name": "MAGE",
            "familyBonus": "NO FAMILY BONUS",
            "x1": 0,
            "x2": 0,
            "familyScaling": "add",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "SAVVY BASICS",
            "accountBonusLevel": 0,
            "promotions": []
        }),
        new GameClassBase(31, <GameClassModel>{
            "index": 31,
            "name": "WIZARD",
            "familyBonus": "+{ TOTAL WIS",
            "x1": 1,
            "x2": 5,
            "familyScaling": "intervalAdd",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "WIZARD",
            "accountBonusLevel": 9,
            "promotions": [
                32,
                33
            ]
        }),
        new GameClassBase(32, <GameClassModel>{
            "index": 32,
            "name": "SHAMAN",
            "familyBonus": "+{ STAR TAB TALENT POINTS",
            "x1": 1,
            "x2": 6,
            "familyScaling": "intervalAdd",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "FILLER",
            "accountBonusLevel": 29,
            "promotions": [
                34
            ]
        }),
        new GameClassBase(33, <GameClassModel>{
            "index": 33,
            "name": "ELEMENTAL SORCERER",
            "familyBonus": "{千@HIGHER BONUSES FROM GOLDEN FOODS",
            "x1": 0.4,
            "x2": 100,
            "familyScaling": "decayMulti",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "FILLER",
            "accountBonusLevel": 29,
            "promotions": [
                36
            ]
        }),
        new GameClassBase(34, <GameClassModel>{
            "index": 34,
            "name": "SPIRITUAL MONK",
            "familyBonus": "+{ LV FOR ALL TALENTS ABOVE LV 1",
            "x1": 20,
            "x2": 350,
            "familyScaling": "decay",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "FILLER",
            "accountBonusLevel": 69,
            "promotions": [
                35
            ]
        }),
        new GameClassBase(35, <GameClassModel>{
            "index": 35,
            "name": "BUBONIC CONJUROR",
            "familyBonus": "SPIRITUAL MONK",
            "x1": 25,
            "x2": 100,
            "familyScaling": "decay",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "FILLER",
            "accountBonusLevel": 69,
            "promotions": [
                37
            ]
        }),
        new GameClassBase(36, <GameClassModel>{
            "index": 36,
            "name": "NOPE",
            "familyBonus": "+{% ALL STAT. STR, AGI, WIS, LUK.",
            "x1": 5,
            "x2": 180,
            "familyScaling": "decay",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "FILLER",
            "accountBonusLevel": 69,
            "promotions": [
                40
            ]
        }),
        new GameClassBase(37, <GameClassModel>{
            "index": 37,
            "name": "FILLER",
            "familyBonus": "FILLER",
            "x1": 25,
            "x2": 100,
            "familyScaling": "decay",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "FILLER",
            "accountBonusLevel": 69,
            "promotions": [
                41
            ]
        }),
        new GameClassBase(38, <GameClassModel>{
            "index": 38,
            "name": "FILLER",
            "familyBonus": "FILLER",
            "x1": undefined,
            "x2": undefined,
            "familyScaling": "txt",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "FILLER",
            "accountBonusLevel": 129,
            "promotions": []
        }),
        new GameClassBase(39, <GameClassModel>{
            "index": 39,
            "name": "ARCANE CULTIST",
            "familyBonus": "FILLER",
            "x1": undefined,
            "x2": undefined,
            "familyScaling": "txt",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "FILLER",
            "accountBonusLevel": 129,
            "promotions": []
        }),
        new GameClassBase(40, <GameClassModel>{
            "index": 40,
            "name": "FILLER",
            "familyBonus": "+{% TOTAL DMG MULTIPLIER",
            "x1": 12,
            "x2": 800,
            "familyScaling": "decay",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "FILLER",
            "accountBonusLevel": 129,
            "promotions": []
        }),
        new GameClassBase(41, <GameClassModel>{
            "index": 41,
            "name": "MINING",
            "familyBonus": "FILLER",
            "x1": undefined,
            "x2": undefined,
            "familyScaling": "txt",
            "x3": "",
            "x4": "",
            "x5": "txt",
            "accountBonus": "FILLER",
            "accountBonusLevel": 129,
            "promotions": []
        })    
]
}
