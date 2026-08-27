import { BonusMapModel } from '../model/bonusMapModel';

export class BonusMapBase { constructor(public index: number, public data: BonusMapModel) { } }



export const initCardBonusRepo = () => {
    return [    
        new BonusMapBase(0, <BonusMapModel>{
            "id": 1,
            "bonus": "+{ Base HP"
        }),
        new BonusMapBase(1, <BonusMapModel>{
            "id": 2,
            "bonus": "+{ Base LUK"
        }),
        new BonusMapBase(2, <BonusMapModel>{
            "id": 3,
            "bonus": "+{ Base MP"
        }),
        new BonusMapBase(3, <BonusMapModel>{
            "id": 4,
            "bonus": "+{ Base Damage"
        }),
        new BonusMapBase(4, <BonusMapModel>{
            "id": 5,
            "bonus": "+{ Base WIS"
        }),
        new BonusMapBase(5, <BonusMapModel>{
            "id": 6,
            "bonus": "+{ Move Spd"
        }),
        new BonusMapBase(6, <BonusMapModel>{
            "id": 7,
            "bonus": "+{ Base AGI"
        }),
        new BonusMapBase(7, <BonusMapModel>{
            "id": 8,
            "bonus": "+{% Total HP"
        }),
        new BonusMapBase(8, <BonusMapModel>{
            "id": 9,
            "bonus": "+{ Base STR"
        }),
        new BonusMapBase(9, <BonusMapModel>{
            "id": 10,
            "bonus": "+{% Total Drop Rate"
        }),
        new BonusMapBase(10, <BonusMapModel>{
            "id": 11,
            "bonus": "+{% Money from Monsters"
        }),
        new BonusMapBase(11, <BonusMapModel>{
            "id": 12,
            "bonus": "+{% Card Drop Chance"
        }),
        new BonusMapBase(12, <BonusMapModel>{
            "id": 13,
            "bonus": "+{% Critical Chance"
        }),
        new BonusMapBase(13, <BonusMapModel>{
            "id": 14,
            "bonus": "+{% Crystal Mob Spawn Chance"
        }),
        new BonusMapBase(14, <BonusMapModel>{
            "id": 15,
            "bonus": "+{% Defence from Equipment"
        }),
        new BonusMapBase(15, <BonusMapModel>{
            "id": 16,
            "bonus": "+{% To not consume Food"
        }),
        new BonusMapBase(16, <BonusMapModel>{
            "id": 17,
            "bonus": "+{% Total Accuracy"
        }),
        new BonusMapBase(17, <BonusMapModel>{
            "id": 18,
            "bonus": "+{ Weapon Power"
        }),
        new BonusMapBase(18, <BonusMapModel>{
            "id": 19,
            "bonus": "+{% Critical Damage"
        }),
        new BonusMapBase(19, <BonusMapModel>{
            "id": 20,
            "bonus": "+{% Monster EXP While Active"
        }),
        new BonusMapBase(20, <BonusMapModel>{
            "id": 21,
            "bonus": "+{% Minimum Damage"
        }),
        new BonusMapBase(21, <BonusMapModel>{
            "id": 22,
            "bonus": "+{% EXP Conversion from Talent"
        }),
        new BonusMapBase(22, <BonusMapModel>{
            "id": 23,
            "bonus": "+{ Base accuracy"
        }),
        new BonusMapBase(23, <BonusMapModel>{
            "id": 24,
            "bonus": "+{% Total Mining Efficiency"
        }),
        new BonusMapBase(24, <BonusMapModel>{
            "id": 25,
            "bonus": "+{% Mining EXP"
        }),
        new BonusMapBase(25, <BonusMapModel>{
            "id": 26,
            "bonus": "+{ Base Defence"
        }),
        new BonusMapBase(26, <BonusMapModel>{
            "id": 27,
            "bonus": "+{% Total Choppin Efficiency"
        }),
        new BonusMapBase(27, <BonusMapModel>{
            "id": 28,
            "bonus": "+{% Choppin EXP"
        }),
        new BonusMapBase(28, <BonusMapModel>{
            "id": 29,
            "bonus": "+{% Total MP"
        }),
        new BonusMapBase(29, <BonusMapModel>{
            "id": 30,
            "bonus": "+{% Total Fishing Efficiency"
        }),
        new BonusMapBase(30, <BonusMapModel>{
            "id": 31,
            "bonus": "+{% Fishing EXP"
        }),
        new BonusMapBase(31, <BonusMapModel>{
            "id": 32,
            "bonus": "+{% Total Catching Efficiency"
        }),
        new BonusMapBase(32, <BonusMapModel>{
            "id": 33,
            "bonus": "+{% Mining Away Gains"
        }),
        new BonusMapBase(33, <BonusMapModel>{
            "id": 34,
            "bonus": "+{% Mining Speed"
        }),
        new BonusMapBase(34, <BonusMapModel>{
            "id": 35,
            "bonus": "+{% NOTHING"
        }),
        new BonusMapBase(35, <BonusMapModel>{
            "id": 36,
            "bonus": "+{% Choppin Away Gains"
        }),
        new BonusMapBase(36, <BonusMapModel>{
            "id": 37,
            "bonus": "+{% Choppin Speed"
        }),
        new BonusMapBase(37, <BonusMapModel>{
            "id": 38,
            "bonus": "+Blank"
        }),
        new BonusMapBase(38, <BonusMapModel>{
            "id": 39,
            "bonus": "+{% Fishing Away Gains"
        }),
        new BonusMapBase(39, <BonusMapModel>{
            "id": 40,
            "bonus": "+{% Catching EXP"
        }),
        new BonusMapBase(40, <BonusMapModel>{
            "id": 41,
            "bonus": "+{% Catching Away Gains"
        }),
        new BonusMapBase(41, <BonusMapModel>{
            "id": 42,
            "bonus": "+{% Total Damage"
        }),
        new BonusMapBase(42, <BonusMapModel>{
            "id": 43,
            "bonus": "+{% Fighting AFK gain rate"
        }),
        new BonusMapBase(43, <BonusMapModel>{
            "id": 44,
            "bonus": "+{% EXP from monsters"
        }),
        new BonusMapBase(44, <BonusMapModel>{
            "id": 45,
            "bonus": "+{% Fishing Speed"
        }),
        new BonusMapBase(45, <BonusMapModel>{
            "id": 46,
            "bonus": "+{% Skill AFK gain rate"
        }),
        new BonusMapBase(46, <BonusMapModel>{
            "id": 47,
            "bonus": "+{% Double AFK claim chance"
        }),
        new BonusMapBase(47, <BonusMapModel>{
            "id": 48,
            "bonus": "+{% Boost Food Effect"
        }),
        new BonusMapBase(48, <BonusMapModel>{
            "id": 49,
            "bonus": "+{% Smithing EXP (Passive)"
        }),
        new BonusMapBase(49, <BonusMapModel>{
            "id": 50,
            "bonus": "+{% Skill EXP"
        }),
        new BonusMapBase(50, <BonusMapModel>{
            "id": 51,
            "bonus": "+{% MP regen rate"
        }),
        new BonusMapBase(51, <BonusMapModel>{
            "id": 52,
            "bonus": "+{% Max Charge"
        }),
        new BonusMapBase(52, <BonusMapModel>{
            "id": 53,
            "bonus": "+{% Shiny Critter Chance"
        }),
        new BonusMapBase(53, <BonusMapModel>{
            "id": 54,
            "bonus": "+{% Charge Rate"
        }),
        new BonusMapBase(54, <BonusMapModel>{
            "id": 55,
            "bonus": "+{ Starting Pts in Worship"
        }),
        new BonusMapBase(55, <BonusMapModel>{
            "id": 56,
            "bonus": "+{% Base HP"
        }),
        new BonusMapBase(56, <BonusMapModel>{
            "id": 57,
            "bonus": "+{% Trapping Efficiency"
        }),
        new BonusMapBase(57, <BonusMapModel>{
            "id": 58,
            "bonus": "+{% Trapping EXP"
        }),
        new BonusMapBase(58, <BonusMapModel>{
            "id": 59,
            "bonus": "+{% Shrine Effects (Passive)"
        }),
        new BonusMapBase(59, <BonusMapModel>{
            "id": 60,
            "bonus": "+{% Cog Build Spd (Passive)"
        }),
        new BonusMapBase(60, <BonusMapModel>{
            "id": 61,
            "bonus": "+{ Base Dungeon MP"
        }),
        new BonusMapBase(61, <BonusMapModel>{
            "id": 62,
            "bonus": "+{% Block Chance"
        }),
        new BonusMapBase(62, <BonusMapModel>{
            "id": 63,
            "bonus": "+{ Base Dungeon Damage"
        }),
        new BonusMapBase(63, <BonusMapModel>{
            "id": 64,
            "bonus": "+{% Dungeon Card Chance"
        }),
        new BonusMapBase(64, <BonusMapModel>{
            "id": 65,
            "bonus": "+{% Dungeon Credits"
        }),
        new BonusMapBase(65, <BonusMapModel>{
            "id": 66,
            "bonus": "{% to start with RNG orb (Passive)"
        }),
        new BonusMapBase(66, <BonusMapModel>{
            "id": 67,
            "bonus": "+{% Dungeon Flurbos"
        }),
        new BonusMapBase(67, <BonusMapModel>{
            "id": 68,
            "bonus": "+{ Base Dungeon HP"
        }),
        new BonusMapBase(68, <BonusMapModel>{
            "id": 69,
            "bonus": "+{% Dungeon Money"
        }),
        new BonusMapBase(69, <BonusMapModel>{
            "id": 70,
            "bonus": "+{% RNG item rarity"
        }),
        new BonusMapBase(70, <BonusMapModel>{
            "id": 71,
            "bonus": "+{% Dungeon Boss Dmg"
        }),
        new BonusMapBase(71, <BonusMapModel>{
            "id": 72,
            "bonus": "+{% Total Dungeon Dmg"
        }),
        new BonusMapBase(72, <BonusMapModel>{
            "id": 73,
            "bonus": "+{% Dungeon MP regen"
        }),
        new BonusMapBase(73, <BonusMapModel>{
            "id": 74,
            "bonus": "+{% Dungeon Drop Rate"
        }),
        new BonusMapBase(74, <BonusMapModel>{
            "id": 75,
            "bonus": "+{% Catching Speed"
        }),
        new BonusMapBase(75, <BonusMapModel>{
            "id": 76,
            "bonus": "+{% Breeding EXP (Passive)"
        }),
        new BonusMapBase(76, <BonusMapModel>{
            "id": 77,
            "bonus": "+{% Kitchen Speed (Passive)"
        }),
        new BonusMapBase(77, <BonusMapModel>{
            "id": 78,
            "bonus": "+{ Star Talent Pts (Passive)"
        }),
        new BonusMapBase(78, <BonusMapModel>{
            "id": 79,
            "bonus": "+{% Lab EXP gain"
        }),
        new BonusMapBase(79, <BonusMapModel>{
            "id": 80,
            "bonus": "+{% Multikill per tier"
        }),
        new BonusMapBase(80, <BonusMapModel>{
            "id": 81,
            "bonus": "+{% Critical Chance (Passive)"
        }),
        new BonusMapBase(81, <BonusMapModel>{
            "id": 82,
            "bonus": "+{% All Stat"
        }),
        new BonusMapBase(82, <BonusMapModel>{
            "id": 83,
            "bonus": "+{px Line Width (Passive)"
        }),
        new BonusMapBase(83, <BonusMapModel>{
            "id": 84,
            "bonus": "+{% All Skill Efficiency"
        }),
        new BonusMapBase(84, <BonusMapModel>{
            "id": 85,
            "bonus": "+{% Cooking EXP gain"
        }),
        new BonusMapBase(85, <BonusMapModel>{
            "id": 86,
            "bonus": "+{% Dungeon Move Speed"
        }),
        new BonusMapBase(86, <BonusMapModel>{
            "id": 87,
            "bonus": "+{% Sailing Speed (Passive)"
        }),
        new BonusMapBase(87, <BonusMapModel>{
            "id": 88,
            "bonus": "+{% Skill EXP (Passive)"
        }),
        new BonusMapBase(88, <BonusMapModel>{
            "id": 89,
            "bonus": "+{% Divinity EXP (Passive)"
        }),
        new BonusMapBase(89, <BonusMapModel>{
            "id": 90,
            "bonus": "+{% Money from mobs (Passive)"
        }),
        new BonusMapBase(90, <BonusMapModel>{
            "id": 91,
            "bonus": "+{ Weapon Power (Passive)"
        }),
        new BonusMapBase(91, <BonusMapModel>{
            "id": 92,
            "bonus": "+{% Sailing Speed (Passive)"
        }),
        new BonusMapBase(92, <BonusMapModel>{
            "id": 93,
            "bonus": "+{% Skill Efficncy (Passive)"
        }),
        new BonusMapBase(93, <BonusMapModel>{
            "id": 94,
            "bonus": "+{% Class EXP (Passive)"
        }),
        new BonusMapBase(94, <BonusMapModel>{
            "id": 95,
            "bonus": "+{% All Skill EXP (Passive)"
        }),
        new BonusMapBase(95, <BonusMapModel>{
            "id": 96,
            "bonus": "+{% Total Damage Multi"
        }),
        new BonusMapBase(96, <BonusMapModel>{
            "id": 97,
            "bonus": "+{% Spelunking EXP"
        }),
        new BonusMapBase(97, <BonusMapModel>{
            "id": 98,
            "bonus": "+{% Spelunking Efficiency"
        }),
        new BonusMapBase(98, <BonusMapModel>{
            "id": 99,
            "bonus": "+{% Spelunking AFK Gain"
        }),
        new BonusMapBase(99, <BonusMapModel>{
            "id": 100,
            "bonus": "+{% Class EXP Multi"
        }),
        new BonusMapBase(100, <BonusMapModel>{
            "id": 101,
            "bonus": "+{% Drop Rate Multi"
        })    
]
}
