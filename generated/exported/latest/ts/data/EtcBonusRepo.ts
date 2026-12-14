import { BonusMapModel } from '../model/bonusMapModel';
import { GameText } from '../model/gameText';

export class BonusMapBase { constructor(public index: number, public data: BonusMapModel) { } }



export const initEtcBonusRepo = () => {
    return [    
        new BonusMapBase(0, <BonusMapModel>{
            "id": 1,
            "bonus": new GameText("%_MOVEMENT_SPEED")
        }),
        new BonusMapBase(1, <BonusMapModel>{
            "id": 2,
            "bonus": new GameText("%_DROP_RATE")
        }),
        new BonusMapBase(2, <BonusMapModel>{
            "id": 3,
            "bonus": new GameText("%_MONEY")
        }),
        new BonusMapBase(3, <BonusMapModel>{
            "id": 4,
            "bonus": new GameText("%_XP_FROM_MONSTERS")
        }),
        new BonusMapBase(4, <BonusMapModel>{
            "id": 5,
            "bonus": new GameText("%_BOSS_DAMAGE")
        }),
        new BonusMapBase(5, <BonusMapModel>{
            "id": 6,
            "bonus": new GameText("%_MULTI-LOG_CHANCE")
        }),
        new BonusMapBase(6, <BonusMapModel>{
            "id": 7,
            "bonus": new GameText("%_DEFENCE")
        }),
        new BonusMapBase(7, <BonusMapModel>{
            "id": 8,
            "bonus": new GameText("%_GOLD_FOOD_EFFECT")
        }),
        new BonusMapBase(8, <BonusMapModel>{
            "id": 9,
            "bonus": new GameText("%_FOOD_EFFECT")
        }),
        new BonusMapBase(9, <BonusMapModel>{
            "id": 10,
            "bonus": new GameText("%_MINING_EFFICINCY")
        }),
        new BonusMapBase(10, <BonusMapModel>{
            "id": 11,
            "bonus": new GameText("%_CHOP_EFFICIENCY")
        }),
        new BonusMapBase(11, <BonusMapModel>{
            "id": 12,
            "bonus": new GameText("_YELLOW_DEPTH")
        }),
        new BonusMapBase(12, <BonusMapModel>{
            "id": 13,
            "bonus": new GameText("_RED_DEPTH")
        }),
        new BonusMapBase(13, <BonusMapModel>{
            "id": 14,
            "bonus": new GameText("_PURPLE_DEPTH")
        }),
        new BonusMapBase(14, <BonusMapModel>{
            "id": 15,
            "bonus": new GameText("%_MAX_HP")
        }),
        new BonusMapBase(15, <BonusMapModel>{
            "id": 16,
            "bonus": new GameText("_BASE_DAMAGE")
        }),
        new BonusMapBase(16, <BonusMapModel>{
            "id": 17,
            "bonus": new GameText("%_LUK")
        }),
        new BonusMapBase(17, <BonusMapModel>{
            "id": 18,
            "bonus": new GameText("%_CATCH_EFFICINCY")
        }),
        new BonusMapBase(18, <BonusMapModel>{
            "id": 19,
            "bonus": new GameText("%_FISHIN_EFFICINCY")
        }),
        new BonusMapBase(19, <BonusMapModel>{
            "id": 20,
            "bonus": new GameText("%_FIGHT_AFK_GAIN")
        }),
        new BonusMapBase(20, <BonusMapModel>{
            "id": 21,
            "bonus": new GameText("%_MASTERY")
        }),
        new BonusMapBase(21, <BonusMapModel>{
            "id": 22,
            "bonus": new GameText("%_CRIT_DAMAGE")
        }),
        new BonusMapBase(22, <BonusMapModel>{
            "id": 23,
            "bonus": new GameText("%_CRIT_CHANCE")
        }),
        new BonusMapBase(23, <BonusMapModel>{
            "id": 24,
            "bonus": new GameText("%_SKILL_AFK_GAIN")
        }),
        new BonusMapBase(24, <BonusMapModel>{
            "id": 25,
            "bonus": new GameText("%_AGI")
        }),
        new BonusMapBase(25, <BonusMapModel>{
            "id": 26,
            "bonus": new GameText("%_CARD_DROP_CHANCE")
        }),
        new BonusMapBase(26, <BonusMapModel>{
            "id": 27,
            "bonus": new GameText("%_SKILL_EXP")
        }),
        new BonusMapBase(27, <BonusMapModel>{
            "id": 28,
            "bonus": new GameText("_ACCURACY")
        }),
        new BonusMapBase(28, <BonusMapModel>{
            "id": 29,
            "bonus": new GameText("%_MULTIKILL")
        }),
        new BonusMapBase(29, <BonusMapModel>{
            "id": 30,
            "bonus": new GameText("%_BUILD_SPD")
        }),
        new BonusMapBase(30, <BonusMapModel>{
            "id": 31,
            "bonus": new GameText("%_CRIT_CHANCE_")
        }),
        new BonusMapBase(31, <BonusMapModel>{
            "id": 32,
            "bonus": new GameText("%_TOTAL_DAMAGE_")
        }),
        new BonusMapBase(32, <BonusMapModel>{
            "id": 33,
            "bonus": new GameText("%_BOSS_DAMAGE_")
        }),
        new BonusMapBase(33, <BonusMapModel>{
            "id": 34,
            "bonus": new GameText("%_MASTERY_")
        }),
        new BonusMapBase(34, <BonusMapModel>{
            "id": 35,
            "bonus": new GameText("%_CRIT_DMG_")
        }),
        new BonusMapBase(35, <BonusMapModel>{
            "id": 36,
            "bonus": new GameText("%_MOVE_SPEED_")
        }),
        new BonusMapBase(36, <BonusMapModel>{
            "id": 37,
            "bonus": new GameText("%_TOTAL_HP_")
        }),
        new BonusMapBase(37, <BonusMapModel>{
            "id": 38,
            "bonus": new GameText("%_TOTAL_MP_")
        }),
        new BonusMapBase(38, <BonusMapModel>{
            "id": 39,
            "bonus": new GameText("%_BLOCK_CHANCE")
        }),
        new BonusMapBase(39, <BonusMapModel>{
            "id": 40,
            "bonus": new GameText("%_CASH_FROM_MOBS")
        }),
        new BonusMapBase(40, <BonusMapModel>{
            "id": 41,
            "bonus": new GameText("%_DROP_CHANCE")
        }),
        new BonusMapBase(41, <BonusMapModel>{
            "id": 42,
            "bonus": new GameText("%_RNG_ITEM_LUCK")
        }),
        new BonusMapBase(42, <BonusMapModel>{
            "id": 43,
            "bonus": new GameText("%_NOT_USED")
        }),
        new BonusMapBase(43, <BonusMapModel>{
            "id": 44,
            "bonus": new GameText("%_NOT_USED2")
        }),
        new BonusMapBase(44, <BonusMapModel>{
            "id": 45,
            "bonus": new GameText("%_TOTAL_DAMAGE")
        }),
        new BonusMapBase(45, <BonusMapModel>{
            "id": 46,
            "bonus": new GameText("%_ALL_STATS")
        }),
        new BonusMapBase(46, <BonusMapModel>{
            "id": 47,
            "bonus": new GameText("%_MOB_RESPAWN")
        }),
        new BonusMapBase(47, <BonusMapModel>{
            "id": 48,
            "bonus": new GameText("%_SKILL_EFFICIENCY")
        }),
        new BonusMapBase(48, <BonusMapModel>{
            "id": 49,
            "bonus": new GameText("%_FISHING_XP_GAIN")
        }),
        new BonusMapBase(49, <BonusMapModel>{
            "id": 50,
            "bonus": new GameText("_BASE_DEFENCE")
        }),
        new BonusMapBase(50, <BonusMapModel>{
            "id": 51,
            "bonus": new GameText("_STR")
        }),
        new BonusMapBase(51, <BonusMapModel>{
            "id": 52,
            "bonus": new GameText("_AGI")
        }),
        new BonusMapBase(52, <BonusMapModel>{
            "id": 53,
            "bonus": new GameText("_WIS")
        }),
        new BonusMapBase(53, <BonusMapModel>{
            "id": 54,
            "bonus": new GameText("_LUK")
        }),
        new BonusMapBase(54, <BonusMapModel>{
            "id": 55,
            "bonus": new GameText("%_MINING_XP_GAIN")
        }),
        new BonusMapBase(55, <BonusMapModel>{
            "id": 56,
            "bonus": new GameText("%_BASIC_ATK_SPEED")
        }),
        new BonusMapBase(56, <BonusMapModel>{
            "id": 57,
            "bonus": new GameText("%_STR")
        }),
        new BonusMapBase(57, <BonusMapModel>{
            "id": 58,
            "bonus": new GameText("%_WIS")
        }),
        new BonusMapBase(58, <BonusMapModel>{
            "id": 59,
            "bonus": new GameText("%_ALL_AFK_GAIN")
        }),
        new BonusMapBase(59, <BonusMapModel>{
            "id": 60,
            "bonus": new GameText("%_SAMPLE_SIZE")
        }),
        new BonusMapBase(60, <BonusMapModel>{
            "id": 61,
            "bonus": new GameText("%_ALL_SKILL_SPEED")
        }),
        new BonusMapBase(61, <BonusMapModel>{
            "id": 62,
            "bonus": new GameText("_COOKING_EFFICNCY")
        }),
        new BonusMapBase(62, <BonusMapModel>{
            "id": 63,
            "bonus": new GameText("_LAB_EFFICIENCY")
        }),
        new BonusMapBase(63, <BonusMapModel>{
            "id": 64,
            "bonus": new GameText("%_FISH_AFK_GAIN")
        }),
        new BonusMapBase(64, <BonusMapModel>{
            "id": 65,
            "bonus": new GameText("%_LAB_EXP")
        }),
        new BonusMapBase(65, <BonusMapModel>{
            "id": 66,
            "bonus": new GameText("%_LAB_EFFICIENCY")
        }),
        new BonusMapBase(66, <BonusMapModel>{
            "id": 67,
            "bonus": new GameText("%_COOKING_EFFICNCY")
        }),
        new BonusMapBase(67, <BonusMapModel>{
            "id": 68,
            "bonus": new GameText("%_KILLS_IN_WORLD_3")
        }),
        new BonusMapBase(68, <BonusMapModel>{
            "id": 69,
            "bonus": new GameText("%_KILLS_IN_WORLD_4")
        }),
        new BonusMapBase(69, <BonusMapModel>{
            "id": 70,
            "bonus": new GameText("%_KILLS_IN_WORLD_2")
        }),
        new BonusMapBase(70, <BonusMapModel>{
            "id": 71,
            "bonus": new GameText("%_MULTIKILL_PER_TIER")
        }),
        new BonusMapBase(71, <BonusMapModel>{
            "id": 72,
            "bonus": new GameText("%_DAMAGE_MULTI")
        }),
        new BonusMapBase(72, <BonusMapModel>{
            "id": 73,
            "bonus": new GameText("%_KILLS_IN_WORLD_5")
        }),
        new BonusMapBase(73, <BonusMapModel>{
            "id": 74,
            "bonus": new GameText("%_DIVINITY_EXP")
        }),
        new BonusMapBase(74, <BonusMapModel>{
            "id": 75,
            "bonus": new GameText("%_DAMAGE_BONUS")
        }),
        new BonusMapBase(75, <BonusMapModel>{
            "id": 76,
            "bonus": new GameText("%_EXTRA_BONES")
        }),
        new BonusMapBase(76, <BonusMapModel>{
            "id": 77,
            "bonus": new GameText("%_BONUS_MONEY")
        }),
        new BonusMapBase(77, <BonusMapModel>{
            "id": 78,
            "bonus": new GameText("%_CLASS_EXP_MULTI")
        }),
        new BonusMapBase(78, <BonusMapModel>{
            "id": 79,
            "bonus": new GameText("%_EXTRA_DUST")
        }),
        new BonusMapBase(79, <BonusMapModel>{
            "id": 80,
            "bonus": new GameText("%_FIRE_ELEMENT_DMG")
        }),
        new BonusMapBase(80, <BonusMapModel>{
            "id": 81,
            "bonus": new GameText("%_WIND_ELEMENT_DMG")
        }),
        new BonusMapBase(81, <BonusMapModel>{
            "id": 82,
            "bonus": new GameText("%_GRASS_ELEMENT_DMG")
        }),
        new BonusMapBase(82, <BonusMapModel>{
            "id": 83,
            "bonus": new GameText("%_ICE_ELEMENT_DMG")
        }),
        new BonusMapBase(83, <BonusMapModel>{
            "id": 84,
            "bonus": new GameText("%_BONUS_CLASS_EXP")
        }),
        new BonusMapBase(84, <BonusMapModel>{
            "id": 85,
            "bonus": new GameText("%_DUST_MULTI")
        }),
        new BonusMapBase(85, <BonusMapModel>{
            "id": 86,
            "bonus": new GameText("%_TEMPEST_DAMAGE")
        }),
        new BonusMapBase(86, <BonusMapModel>{
            "id": 87,
            "bonus": new GameText("%_TEMPEST_DEFENCE")
        }),
        new BonusMapBase(87, <BonusMapModel>{
            "id": 88,
            "bonus": new GameText("%_TEMPEST_CRIT_DMG")
        }),
        new BonusMapBase(88, <BonusMapModel>{
            "id": 89,
            "bonus": new GameText("%_TEMPEST_ATK_SPD")
        }),
        new BonusMapBase(89, <BonusMapModel>{
            "id": 90,
            "bonus": new GameText("%_KILLS_IN_WORLD_6")
        }),
        new BonusMapBase(90, <BonusMapModel>{
            "id": 91,
            "bonus": new GameText("%_DROP_RATE_MULTI")
        }),
        new BonusMapBase(91, <BonusMapModel>{
            "id": 92,
            "bonus": new GameText("%_AFK_GAINS_MULTI")
        }),
        new BonusMapBase(92, <BonusMapModel>{
            "id": 93,
            "bonus": new GameText("%_ARCANIST_DMG")
        }),
        new BonusMapBase(93, <BonusMapModel>{
            "id": 94,
            "bonus": new GameText("%_ARCANIST_ACC")
        }),
        new BonusMapBase(94, <BonusMapModel>{
            "id": 95,
            "bonus": new GameText("%_EXTRA_TACHYONS")
        }),
        new BonusMapBase(95, <BonusMapModel>{
            "id": 96,
            "bonus": new GameText("%_BONUS_KILLS")
        }),
        new BonusMapBase(96, <BonusMapModel>{
            "id": 97,
            "bonus": new GameText("%_CATCH_AFK_GAIN")
        }),
        new BonusMapBase(97, <BonusMapModel>{
            "id": 98,
            "bonus": new GameText("%_ALCHEMY_EXP")
        }),
        new BonusMapBase(98, <BonusMapModel>{
            "id": 99,
            "bonus": new GameText("%_BONUS_DROP_RATE")
        }),
        new BonusMapBase(99, <BonusMapModel>{
            "id": 100,
            "bonus": new GameText("%_EXTRA_MONEY")
        }),
        new BonusMapBase(100, <BonusMapModel>{
            "id": 101,
            "bonus": new GameText("%_MASTERCLASS_DROPS")
        }),
        new BonusMapBase(101, <BonusMapModel>{
            "id": 102,
            "bonus": new GameText("%_DROP_CHANCE")
        }),
        new BonusMapBase(102, <BonusMapModel>{
            "id": 103,
            "bonus": new GameText("%_MORE_KILLS")
        }),
        new BonusMapBase(103, <BonusMapModel>{
            "id": 104,
            "bonus": new GameText("%_BIGGER_DAMAGE")
        }),
        new BonusMapBase(104, <BonusMapModel>{
            "id": 105,
            "bonus": new GameText("%_KILLS_IN_WORLD_7")
        }),
        new BonusMapBase(105, <BonusMapModel>{
            "id": 106,
            "bonus": new GameText("%_BONUS_MC_DROPS")
        }),
        new BonusMapBase(106, <BonusMapModel>{
            "id": 107,
            "bonus": new GameText("%_MARBLE_DROP")
        }),
        new BonusMapBase(107, <BonusMapModel>{
            "id": 108,
            "bonus": new GameText("%_RESEARCH_EXP")
        }),
        new BonusMapBase(108, <BonusMapModel>{
            "id": 109,
            "bonus": new GameText("%_MINING_XP_MULTI")
        }),
        new BonusMapBase(109, <BonusMapModel>{
            "id": 110,
            "bonus": new GameText("%_MINING_EFF_MULTI")
        }),
        new BonusMapBase(110, <BonusMapModel>{
            "id": 111,
            "bonus": new GameText("%_MINING_AFK_GAIN")
        }),
        new BonusMapBase(111, <BonusMapModel>{
            "id": 112,
            "bonus": new GameText("%_EXTRA_MINING_EFF")
        })    
]
}
