import { BonusMapModel } from '../model/bonusMapModel';

export class BonusMapBase { constructor(public index: number, public data: BonusMapModel) { } }



export const initEtcBonusRepo = () => {
    return [    
        new BonusMapBase(0, <BonusMapModel>{
            "id": 1,
            "bonus": "% MOVEMENT SPEED"
        }),
        new BonusMapBase(1, <BonusMapModel>{
            "id": 2,
            "bonus": "% DROP RATE"
        }),
        new BonusMapBase(2, <BonusMapModel>{
            "id": 3,
            "bonus": "% MONEY"
        }),
        new BonusMapBase(3, <BonusMapModel>{
            "id": 4,
            "bonus": "% XP FROM MONSTERS"
        }),
        new BonusMapBase(4, <BonusMapModel>{
            "id": 5,
            "bonus": "% BOSS DAMAGE"
        }),
        new BonusMapBase(5, <BonusMapModel>{
            "id": 6,
            "bonus": "% MULTI-LOG CHANCE"
        }),
        new BonusMapBase(6, <BonusMapModel>{
            "id": 7,
            "bonus": "% DEFENCE"
        }),
        new BonusMapBase(7, <BonusMapModel>{
            "id": 8,
            "bonus": "% GOLD FOOD EFFECT"
        }),
        new BonusMapBase(8, <BonusMapModel>{
            "id": 9,
            "bonus": "% FOOD EFFECT"
        }),
        new BonusMapBase(9, <BonusMapModel>{
            "id": 10,
            "bonus": "% MINING EFFICINCY"
        }),
        new BonusMapBase(10, <BonusMapModel>{
            "id": 11,
            "bonus": "% CHOP EFFICIENCY"
        }),
        new BonusMapBase(11, <BonusMapModel>{
            "id": 12,
            "bonus": "YELLOW DEPTH"
        }),
        new BonusMapBase(12, <BonusMapModel>{
            "id": 13,
            "bonus": "RED DEPTH"
        }),
        new BonusMapBase(13, <BonusMapModel>{
            "id": 14,
            "bonus": "PURPLE DEPTH"
        }),
        new BonusMapBase(14, <BonusMapModel>{
            "id": 15,
            "bonus": "% MAX HP"
        }),
        new BonusMapBase(15, <BonusMapModel>{
            "id": 16,
            "bonus": "BASE DAMAGE"
        }),
        new BonusMapBase(16, <BonusMapModel>{
            "id": 17,
            "bonus": "% LUK"
        }),
        new BonusMapBase(17, <BonusMapModel>{
            "id": 18,
            "bonus": "% CATCH EFFICINCY"
        }),
        new BonusMapBase(18, <BonusMapModel>{
            "id": 19,
            "bonus": "% FISHIN EFFICINCY"
        }),
        new BonusMapBase(19, <BonusMapModel>{
            "id": 20,
            "bonus": "% FIGHT AFK GAIN"
        }),
        new BonusMapBase(20, <BonusMapModel>{
            "id": 21,
            "bonus": "% MASTERY"
        }),
        new BonusMapBase(21, <BonusMapModel>{
            "id": 22,
            "bonus": "% CRIT DAMAGE"
        }),
        new BonusMapBase(22, <BonusMapModel>{
            "id": 23,
            "bonus": "% CRIT CHANCE"
        }),
        new BonusMapBase(23, <BonusMapModel>{
            "id": 24,
            "bonus": "% SKILL AFK GAIN"
        }),
        new BonusMapBase(24, <BonusMapModel>{
            "id": 25,
            "bonus": "% AGI"
        }),
        new BonusMapBase(25, <BonusMapModel>{
            "id": 26,
            "bonus": "% CARD DROP CHANCE"
        }),
        new BonusMapBase(26, <BonusMapModel>{
            "id": 27,
            "bonus": "% SKILL EXP"
        }),
        new BonusMapBase(27, <BonusMapModel>{
            "id": 28,
            "bonus": "ACCURACY"
        }),
        new BonusMapBase(28, <BonusMapModel>{
            "id": 29,
            "bonus": "% MULTIKILL"
        }),
        new BonusMapBase(29, <BonusMapModel>{
            "id": 30,
            "bonus": "% BUILD SPD"
        }),
        new BonusMapBase(30, <BonusMapModel>{
            "id": 31,
            "bonus": "% CRIT CHANCE"
        }),
        new BonusMapBase(31, <BonusMapModel>{
            "id": 32,
            "bonus": "% TOTAL DAMAGE"
        }),
        new BonusMapBase(32, <BonusMapModel>{
            "id": 33,
            "bonus": "% BOSS DAMAGE"
        }),
        new BonusMapBase(33, <BonusMapModel>{
            "id": 34,
            "bonus": "% MASTERY"
        }),
        new BonusMapBase(34, <BonusMapModel>{
            "id": 35,
            "bonus": "% CRIT DMG"
        }),
        new BonusMapBase(35, <BonusMapModel>{
            "id": 36,
            "bonus": "% MOVE SPEED"
        }),
        new BonusMapBase(36, <BonusMapModel>{
            "id": 37,
            "bonus": "% TOTAL HP"
        }),
        new BonusMapBase(37, <BonusMapModel>{
            "id": 38,
            "bonus": "% TOTAL MP"
        }),
        new BonusMapBase(38, <BonusMapModel>{
            "id": 39,
            "bonus": "% BLOCK CHANCE"
        }),
        new BonusMapBase(39, <BonusMapModel>{
            "id": 40,
            "bonus": "% CASH FROM MOBS"
        }),
        new BonusMapBase(40, <BonusMapModel>{
            "id": 41,
            "bonus": "% DROP CHANCE"
        }),
        new BonusMapBase(41, <BonusMapModel>{
            "id": 42,
            "bonus": "% RNG ITEM LUCK"
        }),
        new BonusMapBase(42, <BonusMapModel>{
            "id": 43,
            "bonus": "% NOT USED"
        }),
        new BonusMapBase(43, <BonusMapModel>{
            "id": 44,
            "bonus": "% NOT USED2"
        }),
        new BonusMapBase(44, <BonusMapModel>{
            "id": 45,
            "bonus": "% TOTAL DAMAGE"
        }),
        new BonusMapBase(45, <BonusMapModel>{
            "id": 46,
            "bonus": "% ALL STATS"
        }),
        new BonusMapBase(46, <BonusMapModel>{
            "id": 47,
            "bonus": "% MOB RESPAWN"
        }),
        new BonusMapBase(47, <BonusMapModel>{
            "id": 48,
            "bonus": "% SKILL EFFICIENCY"
        }),
        new BonusMapBase(48, <BonusMapModel>{
            "id": 49,
            "bonus": "% FISHING XP GAIN"
        }),
        new BonusMapBase(49, <BonusMapModel>{
            "id": 50,
            "bonus": "BASE DEFENCE"
        }),
        new BonusMapBase(50, <BonusMapModel>{
            "id": 51,
            "bonus": "STR"
        }),
        new BonusMapBase(51, <BonusMapModel>{
            "id": 52,
            "bonus": "AGI"
        }),
        new BonusMapBase(52, <BonusMapModel>{
            "id": 53,
            "bonus": "WIS"
        }),
        new BonusMapBase(53, <BonusMapModel>{
            "id": 54,
            "bonus": "LUK"
        }),
        new BonusMapBase(54, <BonusMapModel>{
            "id": 55,
            "bonus": "% MINING XP GAIN"
        }),
        new BonusMapBase(55, <BonusMapModel>{
            "id": 56,
            "bonus": "% BASIC ATK SPEED"
        }),
        new BonusMapBase(56, <BonusMapModel>{
            "id": 57,
            "bonus": "% STR"
        }),
        new BonusMapBase(57, <BonusMapModel>{
            "id": 58,
            "bonus": "% WIS"
        }),
        new BonusMapBase(58, <BonusMapModel>{
            "id": 59,
            "bonus": "% ALL AFK GAIN"
        }),
        new BonusMapBase(59, <BonusMapModel>{
            "id": 60,
            "bonus": "% SAMPLE SIZE"
        }),
        new BonusMapBase(60, <BonusMapModel>{
            "id": 61,
            "bonus": "% ALL SKILL SPEED"
        }),
        new BonusMapBase(61, <BonusMapModel>{
            "id": 62,
            "bonus": "COOKING EFFICNCY"
        }),
        new BonusMapBase(62, <BonusMapModel>{
            "id": 63,
            "bonus": "LAB EFFICIENCY"
        }),
        new BonusMapBase(63, <BonusMapModel>{
            "id": 64,
            "bonus": "% FISH AFK GAIN"
        }),
        new BonusMapBase(64, <BonusMapModel>{
            "id": 65,
            "bonus": "% LAB EXP"
        }),
        new BonusMapBase(65, <BonusMapModel>{
            "id": 66,
            "bonus": "% LAB EFFICIENCY"
        }),
        new BonusMapBase(66, <BonusMapModel>{
            "id": 67,
            "bonus": "% COOKING EFFICNCY"
        }),
        new BonusMapBase(67, <BonusMapModel>{
            "id": 68,
            "bonus": "% KILLS IN WORLD 3"
        }),
        new BonusMapBase(68, <BonusMapModel>{
            "id": 69,
            "bonus": "% KILLS IN WORLD 4"
        }),
        new BonusMapBase(69, <BonusMapModel>{
            "id": 70,
            "bonus": "% KILLS IN WORLD 2"
        }),
        new BonusMapBase(70, <BonusMapModel>{
            "id": 71,
            "bonus": "% MULTIKILL PER TIER"
        }),
        new BonusMapBase(71, <BonusMapModel>{
            "id": 72,
            "bonus": "% DAMAGE MULTI"
        }),
        new BonusMapBase(72, <BonusMapModel>{
            "id": 73,
            "bonus": "% KILLS IN WORLD 5"
        }),
        new BonusMapBase(73, <BonusMapModel>{
            "id": 74,
            "bonus": "% DIVINITY EXP"
        }),
        new BonusMapBase(74, <BonusMapModel>{
            "id": 75,
            "bonus": "% DAMAGE BONUS"
        }),
        new BonusMapBase(75, <BonusMapModel>{
            "id": 76,
            "bonus": "% EXTRA BONES"
        }),
        new BonusMapBase(76, <BonusMapModel>{
            "id": 77,
            "bonus": "% BONUS MONEY"
        }),
        new BonusMapBase(77, <BonusMapModel>{
            "id": 78,
            "bonus": "% CLASS EXP MULTI"
        }),
        new BonusMapBase(78, <BonusMapModel>{
            "id": 79,
            "bonus": "% EXTRA DUST"
        }),
        new BonusMapBase(79, <BonusMapModel>{
            "id": 80,
            "bonus": "% FIRE ELEMENT DMG"
        }),
        new BonusMapBase(80, <BonusMapModel>{
            "id": 81,
            "bonus": "% WIND ELEMENT DMG"
        }),
        new BonusMapBase(81, <BonusMapModel>{
            "id": 82,
            "bonus": "% GRASS ELEMENT DMG"
        }),
        new BonusMapBase(82, <BonusMapModel>{
            "id": 83,
            "bonus": "% ICE ELEMENT DMG"
        }),
        new BonusMapBase(83, <BonusMapModel>{
            "id": 84,
            "bonus": "% BONUS CLASS EXP"
        }),
        new BonusMapBase(84, <BonusMapModel>{
            "id": 85,
            "bonus": "% DUST MULTI"
        }),
        new BonusMapBase(85, <BonusMapModel>{
            "id": 86,
            "bonus": "% TEMPEST DAMAGE"
        }),
        new BonusMapBase(86, <BonusMapModel>{
            "id": 87,
            "bonus": "% TEMPEST DEFENCE"
        }),
        new BonusMapBase(87, <BonusMapModel>{
            "id": 88,
            "bonus": "% TEMPEST CRIT DMG"
        }),
        new BonusMapBase(88, <BonusMapModel>{
            "id": 89,
            "bonus": "% TEMPEST ATK SPD"
        }),
        new BonusMapBase(89, <BonusMapModel>{
            "id": 90,
            "bonus": "% KILLS IN WORLD 6"
        }),
        new BonusMapBase(90, <BonusMapModel>{
            "id": 91,
            "bonus": "% DROP RATE MULTI"
        }),
        new BonusMapBase(91, <BonusMapModel>{
            "id": 92,
            "bonus": "% AFK GAINS MULTI"
        }),
        new BonusMapBase(92, <BonusMapModel>{
            "id": 93,
            "bonus": "% ARCANIST DMG"
        }),
        new BonusMapBase(93, <BonusMapModel>{
            "id": 94,
            "bonus": "% ARCANIST ACC"
        }),
        new BonusMapBase(94, <BonusMapModel>{
            "id": 95,
            "bonus": "% EXTRA TACHYONS"
        }),
        new BonusMapBase(95, <BonusMapModel>{
            "id": 96,
            "bonus": "% BONUS KILLS"
        }),
        new BonusMapBase(96, <BonusMapModel>{
            "id": 97,
            "bonus": "% CATCH AFK GAIN"
        }),
        new BonusMapBase(97, <BonusMapModel>{
            "id": 98,
            "bonus": "% ALCHEMY EXP"
        }),
        new BonusMapBase(98, <BonusMapModel>{
            "id": 99,
            "bonus": "% BONUS DROP RATE"
        }),
        new BonusMapBase(99, <BonusMapModel>{
            "id": 100,
            "bonus": "% EXTRA MONEY"
        }),
        new BonusMapBase(100, <BonusMapModel>{
            "id": 101,
            "bonus": "% MASTERCLASS DROPS"
        }),
        new BonusMapBase(101, <BonusMapModel>{
            "id": 102,
            "bonus": "% DROP CHANCE"
        }),
        new BonusMapBase(102, <BonusMapModel>{
            "id": 103,
            "bonus": "% MORE KILLS"
        }),
        new BonusMapBase(103, <BonusMapModel>{
            "id": 104,
            "bonus": "% BIGGER DAMAGE"
        }),
        new BonusMapBase(104, <BonusMapModel>{
            "id": 105,
            "bonus": "% KILLS IN WORLD 7"
        }),
        new BonusMapBase(105, <BonusMapModel>{
            "id": 106,
            "bonus": "% BONUS MC DROPS"
        }),
        new BonusMapBase(106, <BonusMapModel>{
            "id": 107,
            "bonus": "% MARBLE DROP"
        })    
]
}
