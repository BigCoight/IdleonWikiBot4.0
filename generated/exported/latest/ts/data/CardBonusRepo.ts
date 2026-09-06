import { BonusMapModel } from '../model/bonusMapModel';
import { GameText } from '../model/gameText';

export class BonusMapBase { constructor(public index: number, public data: BonusMapModel) { } }



export const initCardBonusRepo = () => {
    return [    
        new BonusMapBase(0, <BonusMapModel>{
            "id": 1,
            "bonus": new GameText("+{_Base_HP")
        }),
        new BonusMapBase(1, <BonusMapModel>{
            "id": 2,
            "bonus": new GameText("+{_Base_LUK")
        }),
        new BonusMapBase(2, <BonusMapModel>{
            "id": 3,
            "bonus": new GameText("+{_Base_MP")
        }),
        new BonusMapBase(3, <BonusMapModel>{
            "id": 4,
            "bonus": new GameText("+{_Base_Damage")
        }),
        new BonusMapBase(4, <BonusMapModel>{
            "id": 5,
            "bonus": new GameText("+{_Base_WIS")
        }),
        new BonusMapBase(5, <BonusMapModel>{
            "id": 6,
            "bonus": new GameText("+{_Move_Spd")
        }),
        new BonusMapBase(6, <BonusMapModel>{
            "id": 7,
            "bonus": new GameText("+{_Base_AGI")
        }),
        new BonusMapBase(7, <BonusMapModel>{
            "id": 8,
            "bonus": new GameText("+{%_Total_HP")
        }),
        new BonusMapBase(8, <BonusMapModel>{
            "id": 9,
            "bonus": new GameText("+{_Base_STR")
        }),
        new BonusMapBase(9, <BonusMapModel>{
            "id": 10,
            "bonus": new GameText("+{%_Total_Drop_Rate")
        }),
        new BonusMapBase(10, <BonusMapModel>{
            "id": 11,
            "bonus": new GameText("+{%_Money_from_Monsters")
        }),
        new BonusMapBase(11, <BonusMapModel>{
            "id": 12,
            "bonus": new GameText("+{%_Card_Drop_Chance")
        }),
        new BonusMapBase(12, <BonusMapModel>{
            "id": 13,
            "bonus": new GameText("+{%_Critical_Chance")
        }),
        new BonusMapBase(13, <BonusMapModel>{
            "id": 14,
            "bonus": new GameText("+{%_Crystal_Mob_Spawn_Chance")
        }),
        new BonusMapBase(14, <BonusMapModel>{
            "id": 15,
            "bonus": new GameText("+{%_Defence_from_Equipment")
        }),
        new BonusMapBase(15, <BonusMapModel>{
            "id": 16,
            "bonus": new GameText("+{%_To_not_consume_Food")
        }),
        new BonusMapBase(16, <BonusMapModel>{
            "id": 17,
            "bonus": new GameText("+{%_Total_Accuracy")
        }),
        new BonusMapBase(17, <BonusMapModel>{
            "id": 18,
            "bonus": new GameText("+{_Weapon_Power")
        }),
        new BonusMapBase(18, <BonusMapModel>{
            "id": 19,
            "bonus": new GameText("+{%_Critical_Damage")
        }),
        new BonusMapBase(19, <BonusMapModel>{
            "id": 20,
            "bonus": new GameText("+{%_Monster_EXP_While_Active")
        }),
        new BonusMapBase(20, <BonusMapModel>{
            "id": 21,
            "bonus": new GameText("+{%_Minimum_Damage")
        }),
        new BonusMapBase(21, <BonusMapModel>{
            "id": 22,
            "bonus": new GameText("+{%_EXP_Conversion_from_Talent")
        }),
        new BonusMapBase(22, <BonusMapModel>{
            "id": 23,
            "bonus": new GameText("+{_Base_accuracy")
        }),
        new BonusMapBase(23, <BonusMapModel>{
            "id": 24,
            "bonus": new GameText("+{%_Total_Mining_Efficiency")
        }),
        new BonusMapBase(24, <BonusMapModel>{
            "id": 25,
            "bonus": new GameText("+{%_Mining_EXP")
        }),
        new BonusMapBase(25, <BonusMapModel>{
            "id": 26,
            "bonus": new GameText("+{_Base_Defence")
        }),
        new BonusMapBase(26, <BonusMapModel>{
            "id": 27,
            "bonus": new GameText("+{%_Total_Choppin_Efficiency")
        }),
        new BonusMapBase(27, <BonusMapModel>{
            "id": 28,
            "bonus": new GameText("+{%_Choppin_EXP")
        }),
        new BonusMapBase(28, <BonusMapModel>{
            "id": 29,
            "bonus": new GameText("+{%_Total_MP")
        }),
        new BonusMapBase(29, <BonusMapModel>{
            "id": 30,
            "bonus": new GameText("+{%_Total_Fishing_Efficiency")
        }),
        new BonusMapBase(30, <BonusMapModel>{
            "id": 31,
            "bonus": new GameText("+{%_Fishing_EXP")
        }),
        new BonusMapBase(31, <BonusMapModel>{
            "id": 32,
            "bonus": new GameText("+{%_Total_Catching_Efficiency")
        }),
        new BonusMapBase(32, <BonusMapModel>{
            "id": 33,
            "bonus": new GameText("+{%_Mining_Away_Gains")
        }),
        new BonusMapBase(33, <BonusMapModel>{
            "id": 34,
            "bonus": new GameText("+{%_Mining_Speed")
        }),
        new BonusMapBase(34, <BonusMapModel>{
            "id": 35,
            "bonus": new GameText("+{%_NOTHING")
        }),
        new BonusMapBase(35, <BonusMapModel>{
            "id": 36,
            "bonus": new GameText("+{%_Choppin_Away_Gains")
        }),
        new BonusMapBase(36, <BonusMapModel>{
            "id": 37,
            "bonus": new GameText("+{%_Choppin_Speed")
        }),
        new BonusMapBase(37, <BonusMapModel>{
            "id": 38,
            "bonus": new GameText("+Blank")
        }),
        new BonusMapBase(38, <BonusMapModel>{
            "id": 39,
            "bonus": new GameText("+{%_Fishing_Away_Gains")
        }),
        new BonusMapBase(39, <BonusMapModel>{
            "id": 40,
            "bonus": new GameText("+{%_Catching_EXP")
        }),
        new BonusMapBase(40, <BonusMapModel>{
            "id": 41,
            "bonus": new GameText("+{%_Catching_Away_Gains")
        }),
        new BonusMapBase(41, <BonusMapModel>{
            "id": 42,
            "bonus": new GameText("+{%_Total_Damage")
        }),
        new BonusMapBase(42, <BonusMapModel>{
            "id": 43,
            "bonus": new GameText("+{%_Fighting_AFK_gain_rate")
        }),
        new BonusMapBase(43, <BonusMapModel>{
            "id": 44,
            "bonus": new GameText("+{%_EXP_from_monsters")
        }),
        new BonusMapBase(44, <BonusMapModel>{
            "id": 45,
            "bonus": new GameText("+{%_Fishing_Speed")
        }),
        new BonusMapBase(45, <BonusMapModel>{
            "id": 46,
            "bonus": new GameText("+{%_Skill_AFK_gain_rate")
        }),
        new BonusMapBase(46, <BonusMapModel>{
            "id": 47,
            "bonus": new GameText("+{%_Double_AFK_claim_chance")
        }),
        new BonusMapBase(47, <BonusMapModel>{
            "id": 48,
            "bonus": new GameText("+{%_Boost_Food_Effect")
        }),
        new BonusMapBase(48, <BonusMapModel>{
            "id": 49,
            "bonus": new GameText("+{%_Smithing_EXP_(Passive)")
        }),
        new BonusMapBase(49, <BonusMapModel>{
            "id": 50,
            "bonus": new GameText("+{%_Skill_EXP")
        }),
        new BonusMapBase(50, <BonusMapModel>{
            "id": 51,
            "bonus": new GameText("+{%_MP_regen_rate")
        }),
        new BonusMapBase(51, <BonusMapModel>{
            "id": 52,
            "bonus": new GameText("+{%_Max_Charge")
        }),
        new BonusMapBase(52, <BonusMapModel>{
            "id": 53,
            "bonus": new GameText("+{%_Shiny_Critter_Chance")
        }),
        new BonusMapBase(53, <BonusMapModel>{
            "id": 54,
            "bonus": new GameText("+{%_Charge_Rate")
        }),
        new BonusMapBase(54, <BonusMapModel>{
            "id": 55,
            "bonus": new GameText("+{_Starting_Pts_in_Worship")
        }),
        new BonusMapBase(55, <BonusMapModel>{
            "id": 56,
            "bonus": new GameText("+{%_Base_HP")
        }),
        new BonusMapBase(56, <BonusMapModel>{
            "id": 57,
            "bonus": new GameText("+{%_Trapping_Efficiency")
        }),
        new BonusMapBase(57, <BonusMapModel>{
            "id": 58,
            "bonus": new GameText("+{%_Trapping_EXP")
        }),
        new BonusMapBase(58, <BonusMapModel>{
            "id": 59,
            "bonus": new GameText("+{%_Shrine_Effects_(Passive)")
        }),
        new BonusMapBase(59, <BonusMapModel>{
            "id": 60,
            "bonus": new GameText("+{%_Cog_Build_Spd_(Passive)")
        }),
        new BonusMapBase(60, <BonusMapModel>{
            "id": 61,
            "bonus": new GameText("+{_Base_Dungeon_MP")
        }),
        new BonusMapBase(61, <BonusMapModel>{
            "id": 62,
            "bonus": new GameText("+{%_Block_Chance")
        }),
        new BonusMapBase(62, <BonusMapModel>{
            "id": 63,
            "bonus": new GameText("+{_Base_Dungeon_Damage")
        }),
        new BonusMapBase(63, <BonusMapModel>{
            "id": 64,
            "bonus": new GameText("+{%_Dungeon_Card_Chance")
        }),
        new BonusMapBase(64, <BonusMapModel>{
            "id": 65,
            "bonus": new GameText("+{%_Dungeon_Credits")
        }),
        new BonusMapBase(65, <BonusMapModel>{
            "id": 66,
            "bonus": new GameText("{%_to_start_with_RNG_orb_(Passive)")
        }),
        new BonusMapBase(66, <BonusMapModel>{
            "id": 67,
            "bonus": new GameText("+{%_Dungeon_Flurbos")
        }),
        new BonusMapBase(67, <BonusMapModel>{
            "id": 68,
            "bonus": new GameText("+{_Base_Dungeon_HP")
        }),
        new BonusMapBase(68, <BonusMapModel>{
            "id": 69,
            "bonus": new GameText("+{%_Dungeon_Money")
        }),
        new BonusMapBase(69, <BonusMapModel>{
            "id": 70,
            "bonus": new GameText("+{%_RNG_item_rarity")
        }),
        new BonusMapBase(70, <BonusMapModel>{
            "id": 71,
            "bonus": new GameText("+{%_Dungeon_Boss_Dmg")
        }),
        new BonusMapBase(71, <BonusMapModel>{
            "id": 72,
            "bonus": new GameText("+{%_Total_Dungeon_Dmg")
        }),
        new BonusMapBase(72, <BonusMapModel>{
            "id": 73,
            "bonus": new GameText("+{%_Dungeon_MP_regen")
        }),
        new BonusMapBase(73, <BonusMapModel>{
            "id": 74,
            "bonus": new GameText("+{%_Dungeon_Drop_Rate")
        }),
        new BonusMapBase(74, <BonusMapModel>{
            "id": 75,
            "bonus": new GameText("+{%_Catching_Speed")
        }),
        new BonusMapBase(75, <BonusMapModel>{
            "id": 76,
            "bonus": new GameText("+{%_Breeding_EXP_(Passive)")
        }),
        new BonusMapBase(76, <BonusMapModel>{
            "id": 77,
            "bonus": new GameText("+{%_Kitchen_Speed_(Passive)")
        }),
        new BonusMapBase(77, <BonusMapModel>{
            "id": 78,
            "bonus": new GameText("+{_Star_Talent_Pts_(Passive)")
        }),
        new BonusMapBase(78, <BonusMapModel>{
            "id": 79,
            "bonus": new GameText("+{%_Lab_EXP_gain")
        }),
        new BonusMapBase(79, <BonusMapModel>{
            "id": 80,
            "bonus": new GameText("+{%_Multikill_per_tier")
        }),
        new BonusMapBase(80, <BonusMapModel>{
            "id": 81,
            "bonus": new GameText("+{%_Critical_Chance_(Passive)")
        }),
        new BonusMapBase(81, <BonusMapModel>{
            "id": 82,
            "bonus": new GameText("+{%_All_Stat")
        }),
        new BonusMapBase(82, <BonusMapModel>{
            "id": 83,
            "bonus": new GameText("+{px_Line_Width_(Passive)")
        }),
        new BonusMapBase(83, <BonusMapModel>{
            "id": 84,
            "bonus": new GameText("+{%_All_Skill_Efficiency")
        }),
        new BonusMapBase(84, <BonusMapModel>{
            "id": 85,
            "bonus": new GameText("+{%_Cooking_EXP_gain")
        }),
        new BonusMapBase(85, <BonusMapModel>{
            "id": 86,
            "bonus": new GameText("+{%_Dungeon_Move_Speed")
        }),
        new BonusMapBase(86, <BonusMapModel>{
            "id": 87,
            "bonus": new GameText("+{%_Sailing_Speed_(Passive)")
        }),
        new BonusMapBase(87, <BonusMapModel>{
            "id": 88,
            "bonus": new GameText("+{%_Skill_EXP_(Passive)")
        }),
        new BonusMapBase(88, <BonusMapModel>{
            "id": 89,
            "bonus": new GameText("+{%_Divinity_EXP_(Passive)")
        }),
        new BonusMapBase(89, <BonusMapModel>{
            "id": 90,
            "bonus": new GameText("+{%_Money_from_mobs_(Passive)")
        }),
        new BonusMapBase(90, <BonusMapModel>{
            "id": 91,
            "bonus": new GameText("+{_Weapon_Power_(Passive)")
        }),
        new BonusMapBase(91, <BonusMapModel>{
            "id": 92,
            "bonus": new GameText("+{%_Sailing_Speed_(Passive)")
        }),
        new BonusMapBase(92, <BonusMapModel>{
            "id": 93,
            "bonus": new GameText("+{%_Skill_Efficncy_(Passive)")
        }),
        new BonusMapBase(93, <BonusMapModel>{
            "id": 94,
            "bonus": new GameText("+{%_Class_EXP_(Passive)")
        }),
        new BonusMapBase(94, <BonusMapModel>{
            "id": 95,
            "bonus": new GameText("+{%_All_Skill_EXP_(Passive)")
        }),
        new BonusMapBase(95, <BonusMapModel>{
            "id": 96,
            "bonus": new GameText("+{%_Total_Damage_Multi")
        }),
        new BonusMapBase(96, <BonusMapModel>{
            "id": 97,
            "bonus": new GameText("+{%_Spelunking_EXP")
        }),
        new BonusMapBase(97, <BonusMapModel>{
            "id": 98,
            "bonus": new GameText("+{%_Spelunking_Efficiency")
        }),
        new BonusMapBase(98, <BonusMapModel>{
            "id": 99,
            "bonus": new GameText("+{%_Spelunking_AFK_Gain")
        }),
        new BonusMapBase(99, <BonusMapModel>{
            "id": 100,
            "bonus": new GameText("+{%_Class_EXP_Multi")
        }),
        new BonusMapBase(100, <BonusMapModel>{
            "id": 101,
            "bonus": new GameText("+{%_Drop_Rate_Multi")
        })    
]
}
