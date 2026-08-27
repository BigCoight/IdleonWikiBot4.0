import { StarSignModel } from '../model/starSignModel';

export class StarSignBase { constructor(public index: number, public data: StarSignModel) { } }



export const initStarSignRepo = () => {
    return [    
        new StarSignBase(0, <StarSignModel>{
            "index": 0,
            "name": "The Buff Guy",
            "bonuses": [
                "+1% Total Damage",
                "+3 STR"
            ],
            "x": 48,
            "y": 82,
            "previousRequired": 0,
            "cost": 0
        }),
        new StarSignBase(1, <StarSignModel>{
            "index": 1,
            "name": "Flexo Bendo",
            "bonuses": [
                "+2% Movement Speed",
                "+3 AGI"
            ],
            "x": 177,
            "y": 114,
            "previousRequired": 0,
            "cost": 0
        }),
        new StarSignBase(2, <StarSignModel>{
            "index": 2,
            "name": "The Book Worm",
            "bonuses": [
                "+1% Class EXP Gain",
                "+3 WIS"
            ],
            "x": 56,
            "y": 162,
            "previousRequired": 0,
            "cost": 0
        }),
        new StarSignBase(3, <StarSignModel>{
            "index": 3,
            "name": "The Fuzzy Dice",
            "bonuses": [
                "+3 Talent Points",
                "+3 LUK"
            ],
            "x": 135,
            "y": 161,
            "previousRequired": 0,
            "cost": 0
        }),
        new StarSignBase(4, <StarSignModel>{
            "index": 4,
            "name": "Dwarfo Beardus",
            "bonuses": [
                "+5% Mining Efficency",
                "+20% Multi-Ore Chance"
            ],
            "x": 289,
            "y": 155,
            "previousRequired": 0,
            "cost": 2
        }),
        new StarSignBase(5, <StarSignModel>{
            "index": 5,
            "name": "Hipster Logger",
            "bonuses": [
                "+5% Chop Efficiency",
                "+20% Multi-Log Chance"
            ],
            "x": 413,
            "y": 104,
            "previousRequired": 4,
            "cost": 2
        }),
        new StarSignBase(6, <StarSignModel>{
            "index": 6,
            "name": "Pie Seas",
            "bonuses": [
                "+5% Fishin Efficency",
                "+20% Multi-Fish Odds"
            ],
            "x": 386,
            "y": 185,
            "previousRequired": 5,
            "cost": 2
        }),
        new StarSignBase(7, <StarSignModel>{
            "index": 7,
            "name": "Shoe Fly",
            "bonuses": [
                "+5% Catch Efficiency",
                "+20% Multi-Bug Chance"
            ],
            "x": 465,
            "y": 160,
            "previousRequired": 5,
            "cost": 2
        }),
        new StarSignBase(8, <StarSignModel>{
            "index": 8,
            "name": "Blue Hedgehog",
            "bonuses": [
                "+4% Movement Speed",
                "+0.0001% Ring Drop"
            ],
            "x": 749,
            "y": 302,
            "previousRequired": 17,
            "cost": 3
        }),
        new StarSignBase(9, <StarSignModel>{
            "index": 9,
            "name": "Gum Drop",
            "bonuses": [
                "+15% to get a Time",
                "Candy when claiming",
                "8+ Hour AFK gains"
            ],
            "x": 556,
            "y": 379,
            "previousRequired": 22,
            "cost": 2
        }),
        new StarSignBase(10, <StarSignModel>{
            "index": 10,
            "name": "Activelius",
            "bonuses": [
                "+15% Class EXP when",
                "fighting actively"
            ],
            "x": 642,
            "y": 276,
            "previousRequired": 21,
            "cost": 2
        }),
        new StarSignBase(11, <StarSignModel>{
            "index": 11,
            "name": "Pack Mule",
            "bonuses": [
                "+10% Carry Cap"
            ],
            "x": 539,
            "y": 132,
            "previousRequired": 5,
            "cost": 2
        }),
        new StarSignBase(12, <StarSignModel>{
            "index": 12,
            "name": "Ned Kelly",
            "bonuses": [
                "+6% Defence",
                "+2 Weapon Power"
            ],
            "x": 873,
            "y": 376,
            "previousRequired": 17,
            "cost": 2
        }),
        new StarSignBase(13, <StarSignModel>{
            "index": 13,
            "name": "Robinhood",
            "bonuses": [
                "+4% Accuracy",
                "+2% Movement Speed",
                "+1 Cant Trade GME"
            ],
            "x": 867,
            "y": 266,
            "previousRequired": 16,
            "cost": 2
        }),
        new StarSignBase(14, <StarSignModel>{
            "index": 14,
            "name": "Pirate Booty",
            "bonuses": [
                "+5% Drop Rate"
            ],
            "x": 655,
            "y": 190,
            "previousRequired": 9,
            "cost": 2
        }),
        new StarSignBase(15, <StarSignModel>{
            "index": 15,
            "name": "Muscle Man",
            "bonuses": [
                "+8 STR"
            ],
            "x": 652,
            "y": 72,
            "previousRequired": 11,
            "cost": 1
        }),
        new StarSignBase(16, <StarSignModel>{
            "index": 16,
            "name": "Fast Frog",
            "bonuses": [
                "+8 AGI"
            ],
            "x": 746,
            "y": 104,
            "previousRequired": 11,
            "cost": 1
        }),
        new StarSignBase(17, <StarSignModel>{
            "index": 17,
            "name": "Smart Stooge",
            "bonuses": [
                "+8 WIS"
            ],
            "x": 835,
            "y": 69,
            "previousRequired": 11,
            "cost": 1
        }),
        new StarSignBase(18, <StarSignModel>{
            "index": 18,
            "name": "Lucky Larry",
            "bonuses": [
                "+8 LUK"
            ],
            "x": 877,
            "y": 143,
            "previousRequired": 11,
            "cost": 1
        }),
        new StarSignBase(19, <StarSignModel>{
            "index": 19,
            "name": "Silly Snoozer",
            "bonuses": [
                "+2% Fight AFK Gain"
            ],
            "x": 371,
            "y": 362,
            "previousRequired": 26,
            "cost": 3
        }),
        new StarSignBase(20, <StarSignModel>{
            "index": 20,
            "name": "The Big Comatose",
            "bonuses": [
                "+2% Skill AFK Gain"
            ],
            "x": 375,
            "y": 243,
            "previousRequired": 25,
            "cost": 3
        }),
        new StarSignBase(21, <StarSignModel>{
            "index": 21,
            "name": "Miniature Game",
            "bonuses": [
                "+30% minigame reward"
            ],
            "x": 322,
            "y": 76,
            "previousRequired": 7,
            "cost": 2
        }),
        new StarSignBase(22, <StarSignModel>{
            "index": 22,
            "name": "Mount Eaterest",
            "bonuses": [
                "+10% chance to not",
                "consume food",
                "+15% All Food Effect"
            ],
            "x": 498,
            "y": 288,
            "previousRequired": 22,
            "cost": 2
        }),
        new StarSignBase(23, <StarSignModel>{
            "index": 23,
            "name": "Bob Build Guy",
            "bonuses": [
                "+10% Speed in Town",
                "Skills"
            ],
            "x": 563,
            "y": 200,
            "previousRequired": 24,
            "cost": 3
        }),
        new StarSignBase(24, <StarSignModel>{
            "index": 24,
            "name": "The Big Brain",
            "bonuses": [
                "+3% Class EXP gain"
            ],
            "x": 146,
            "y": 374,
            "previousRequired": 28,
            "cost": 3
        }),
        new StarSignBase(25, <StarSignModel>{
            "index": 25,
            "name": "The OG Skiller",
            "bonuses": [
                "+5% Carry Cap",
                "+1% Skill AFK gain",
                "+2% All Skill Prowess"
            ],
            "x": 163,
            "y": 326,
            "previousRequired": 30,
            "cost": 4
        }),
        new StarSignBase(26, <StarSignModel>{
            "index": 26,
            "name": "Grim Reaper",
            "bonuses": [
                "+2% Mob Respawn rate"
            ],
            "x": 261,
            "y": 276,
            "previousRequired": 28,
            "cost": 4
        }),
        new StarSignBase(27, <StarSignModel>{
            "index": 27,
            "name": "The Fallen Titan",
            "bonuses": [
                "+3% Boss Damage",
                "+4% Crit Chance"
            ],
            "x": 780,
            "y": 248,
            "previousRequired": 19,
            "cost": 2
        }),
        new StarSignBase(28, <StarSignModel>{
            "index": 28,
            "name": "The Forsaken",
            "bonuses": [
                "-80% Total HP",
                "-50% Defence",
                "+6% Fight AFK Gain"
            ],
            "x": 223,
            "y": 200,
            "previousRequired": 30,
            "cost": 4
        }),
        new StarSignBase(29, <StarSignModel>{
            "index": 29,
            "name": "Mr No Sleep",
            "bonuses": [
                "-6% AFK Gain",
                "+30% Carry Cap"
            ],
            "x": 67,
            "y": 266,
            "previousRequired": 32,
            "cost": 4
        }),
        new StarSignBase(30, <StarSignModel>{
            "index": 30,
            "name": "Sir Savvy",
            "bonuses": [
                "+3% Skill EXP gain"
            ],
            "x": 441,
            "y": 342,
            "previousRequired": 26,
            "cost": 3
        }),
        new StarSignBase(31, <StarSignModel>{
            "index": 31,
            "name": "All Rounder",
            "bonuses": [
                "+4 All Stats"
            ],
            "x": 738,
            "y": 178,
            "previousRequired": 10,
            "cost": 2
        }),
        new StarSignBase(32, <StarSignModel>{
            "index": 32,
            "name": "Fatty Doodoo",
            "bonuses": [
                "-3% Movement Speed",
                "+5% Defence",
                "+2% Total Damage"
            ],
            "x": 818,
            "y": 206,
            "previousRequired": 11,
            "cost": 2
        }),
        new StarSignBase(33, <StarSignModel>{
            "index": 33,
            "name": "Chronus Cosmos",
            "bonuses": [
                "All characters can",
                "now align with 2",
                "Star Signs at once"
            ],
            "x": 707,
            "y": 356,
            "previousRequired": 19,
            "cost": 3
        }),
        new StarSignBase(34, <StarSignModel>{
            "index": 34,
            "name": "All Rounderi",
            "bonuses": [
                "+1% All Stat",
                "i.e. STR/AGI/WIS/LUK"
            ],
            "x": 445,
            "y": 384,
            "previousRequired": 0,
            "cost": 1
        }),
        new StarSignBase(35, <StarSignModel>{
            "index": 35,
            "name": "Centaurii",
            "bonuses": [
                "+10% Accuracy"
            ],
            "x": 258,
            "y": 374,
            "previousRequired": 34,
            "cost": 1
        }),
        new StarSignBase(36, <StarSignModel>{
            "index": 36,
            "name": "Murmollio",
            "bonuses": [
                "+10% Defence"
            ],
            "x": 129,
            "y": 307,
            "previousRequired": 35,
            "cost": 2
        }),
        new StarSignBase(37, <StarSignModel>{
            "index": 37,
            "name": "Strandissi",
            "bonuses": [
                "+3% STR"
            ],
            "x": 71,
            "y": 220,
            "previousRequired": 36,
            "cost": 2
        }),
        new StarSignBase(38, <StarSignModel>{
            "index": 38,
            "name": "Agitagi",
            "bonuses": [
                "+3% AGI"
            ],
            "x": 50,
            "y": 93,
            "previousRequired": 37,
            "cost": 2
        }),
        new StarSignBase(39, <StarSignModel>{
            "index": 39,
            "name": "Wispommo",
            "bonuses": [
                "+3% WIS"
            ],
            "x": 97,
            "y": 136,
            "previousRequired": 37,
            "cost": 2
        }),
        new StarSignBase(40, <StarSignModel>{
            "index": 40,
            "name": "Lukiris",
            "bonuses": [
                "+3% LUK"
            ],
            "x": 121,
            "y": 89,
            "previousRequired": 39,
            "cost": 2
        }),
        new StarSignBase(41, <StarSignModel>{
            "index": 41,
            "name": "Pokaminni",
            "bonuses": [
                "+15% Card Drop",
                "(Outside of Dungeons)"
            ],
            "x": 213,
            "y": 82,
            "previousRequired": 39,
            "cost": 2
        }),
        new StarSignBase(42, <StarSignModel>{
            "index": 42,
            "name": "Gor Bowzor",
            "bonuses": [
                "+12% Boss Damage"
            ],
            "x": 582,
            "y": 58,
            "previousRequired": 41,
            "cost": 2
        }),
        new StarSignBase(43, <StarSignModel>{
            "index": 43,
            "name": "Hydron Cosmos",
            "bonuses": [
                "All characters can",
                "now align with 3",
                "Star Signs at once"
            ],
            "x": 748,
            "y": 70,
            "previousRequired": 42,
            "cost": 2
        }),
        new StarSignBase(44, <StarSignModel>{
            "index": 44,
            "name": "Trapezoidburg",
            "bonuses": [
                "+20% Critters/Trap",
                "+10% Trap Efficiency"
            ],
            "x": 868,
            "y": 94,
            "previousRequired": 43,
            "cost": 3
        }),
        new StarSignBase(45, <StarSignModel>{
            "index": 45,
            "name": "Sawsaw Salala",
            "bonuses": [
                "+25% Construct Exp"
            ],
            "x": 818,
            "y": 140,
            "previousRequired": 43,
            "cost": 3
        }),
        new StarSignBase(46, <StarSignModel>{
            "index": 46,
            "name": "Preys Bea",
            "bonuses": [
                "+15% Worship Efficiency",
                "+15% Worship EXP"
            ],
            "x": 879,
            "y": 190,
            "previousRequired": 45,
            "cost": 3
        }),
        new StarSignBase(47, <StarSignModel>{
            "index": 47,
            "name": "Cullingo",
            "bonuses": [
                "+15% Total Multikill"
            ],
            "x": 835,
            "y": 231,
            "previousRequired": 45,
            "cost": 3
        }),
        new StarSignBase(48, <StarSignModel>{
            "index": 48,
            "name": "Gum Drop Major",
            "bonuses": [
                "+40% to get a Time",
                "Candy when claiming",
                "40+ Hour AFK gains"
            ],
            "x": 834,
            "y": 367,
            "previousRequired": 47,
            "cost": 3
        }),
        new StarSignBase(49, <StarSignModel>{
            "index": 49,
            "name": "Grim Reaper Major",
            "bonuses": [
                "+4% Mob Respawn rate",
                "(If Lv&60)"
            ],
            "x": 805,
            "y": 322,
            "previousRequired": 47,
            "cost": 3
        }),
        new StarSignBase(50, <StarSignModel>{
            "index": 50,
            "name": "Sir Savvy Major",
            "bonuses": [
                "+6% Skill EXP gain",
                "(If Lv&70)"
            ],
            "x": 709,
            "y": 343,
            "previousRequired": 49,
            "cost": 4
        }),
        new StarSignBase(51, <StarSignModel>{
            "index": 51,
            "name": "The Bulwark",
            "bonuses": [
                "+20% Total Damage",
                "-12% Movement Speed"
            ],
            "x": 529,
            "y": 334,
            "previousRequired": 50,
            "cost": 4
        }),
        new StarSignBase(52, <StarSignModel>{
            "index": 52,
            "name": "Big Brain Major",
            "bonuses": [
                "+6% Class EXP gain",
                "(If Lv&80)"
            ],
            "x": 287,
            "y": 286,
            "previousRequired": 51,
            "cost": 4
        }),
        new StarSignBase(53, <StarSignModel>{
            "index": 53,
            "name": "The Fiesty",
            "bonuses": [
                "+6% Total Damage"
            ],
            "x": 217,
            "y": 238,
            "previousRequired": 52,
            "cost": 5
        }),
        new StarSignBase(54, <StarSignModel>{
            "index": 54,
            "name": "The Overachiever",
            "bonuses": [
                "+15% Total Damage",
                "-7% Fight AFK Gain"
            ],
            "x": 159,
            "y": 177,
            "previousRequired": 53,
            "cost": 5
        }),
        new StarSignBase(55, <StarSignModel>{
            "index": 55,
            "name": "Comatose Major",
            "bonuses": [
                "+4% Skill AFK Gain",
                "(If Lv&90)"
            ],
            "x": 212,
            "y": 155,
            "previousRequired": 53,
            "cost": 5
        }),
        new StarSignBase(56, <StarSignModel>{
            "index": 56,
            "name": "S. Snoozer Major",
            "bonuses": [
                "+4% Fight AFK Gain",
                "(If Lv&100)"
            ],
            "x": 347,
            "y": 105,
            "previousRequired": 55,
            "cost": 5
        }),
        new StarSignBase(57, <StarSignModel>{
            "index": 57,
            "name": "Breedabilli",
            "bonuses": [
                "+35% Breedable Spd",
                "+15% Shiny Mob LV spd"
            ],
            "x": 623,
            "y": 135,
            "previousRequired": 56,
            "cost": 4
        }),
        new StarSignBase(58, <StarSignModel>{
            "index": 58,
            "name": "Gordonius Major",
            "bonuses": [
                "+15% Cooking SPD",
                "(Multiplicative!)"
            ],
            "x": 721,
            "y": 214,
            "previousRequired": 57,
            "cost": 4
        }),
        new StarSignBase(59, <StarSignModel>{
            "index": 59,
            "name": "Power Bowower",
            "bonuses": [
                "+30% Mob DMG for",
                "Breeding Skill"
            ],
            "x": 748,
            "y": 271,
            "previousRequired": 58,
            "cost": 4
        }),
        new StarSignBase(60, <StarSignModel>{
            "index": 60,
            "name": "Scienscion",
            "bonuses": [
                "+20% Lab EXP Gain"
            ],
            "x": 685,
            "y": 297,
            "previousRequired": 58,
            "cost": 4
        }),
        new StarSignBase(61, <StarSignModel>{
            "index": 61,
            "name": "Artifosho",
            "bonuses": [
                "+15% Artifact Find",
                "Chance",
                "(Multiplicative)"
            ],
            "x": 523,
            "y": 285,
            "previousRequired": 60,
            "cost": 4
        }),
        new StarSignBase(62, <StarSignModel>{
            "index": 62,
            "name": "Divividov",
            "bonuses": [
                "+30% Divinity EXP"
            ],
            "x": 349,
            "y": 208,
            "previousRequired": 61,
            "cost": 4
        }),
        new StarSignBase(63, <StarSignModel>{
            "index": 63,
            "name": "C. Shanti Minor",
            "bonuses": [
                "+20% Sailing SPD"
            ],
            "x": 443,
            "y": 173,
            "previousRequired": 62,
            "cost": 4
        }),
        new StarSignBase(64, <StarSignModel>{
            "index": 64,
            "name": "Muscle Magnus",
            "bonuses": [
                "+50 STR"
            ],
            "x": 459,
            "y": 392,
            "previousRequired": 0,
            "cost": 1
        }),
        new StarSignBase(65, <StarSignModel>{
            "index": 65,
            "name": "Cropiovo Minor",
            "bonuses": [
                "+3% Crop Evo",
                "chance per Farming LV"
            ],
            "x": 347,
            "y": 338,
            "previousRequired": 64,
            "cost": 2
        }),
        new StarSignBase(66, <StarSignModel>{
            "index": 66,
            "name": "Fabarmi",
            "bonuses": [
                "+20% Farming EXP"
            ],
            "x": 308,
            "y": 364,
            "previousRequired": 65,
            "cost": 2
        }),
        new StarSignBase(67, <StarSignModel>{
            "index": 67,
            "name": "O.G. Signalais",
            "bonuses": [
                "+15% OG Chance"
            ],
            "x": 183,
            "y": 353,
            "previousRequired": 66,
            "cost": 2
        }),
        new StarSignBase(68, <StarSignModel>{
            "index": 68,
            "name": "Lightspeed Frog",
            "bonuses": [
                "+50 AGI"
            ],
            "x": 127,
            "y": 292,
            "previousRequired": 67,
            "cost": 3
        }),
        new StarSignBase(69, <StarSignModel>{
            "index": 69,
            "name": "Beanbie Major",
            "bonuses": [
                "+20% Golden Food",
                "bonuses"
            ],
            "x": 145,
            "y": 233,
            "previousRequired": 68,
            "cost": 3
        }),
        new StarSignBase(70, <StarSignModel>{
            "index": 70,
            "name": "Damarian Major",
            "bonuses": [
                "+25% Total Damage"
            ],
            "x": 26,
            "y": 180,
            "previousRequired": 69,
            "cost": 4
        }),
        new StarSignBase(71, <StarSignModel>{
            "index": 71,
            "name": "Lotto Larrinald",
            "bonuses": [
                "+50 LUK"
            ],
            "x": 109,
            "y": 107,
            "previousRequired": 70,
            "cost": 5
        }),
        new StarSignBase(72, <StarSignModel>{
            "index": 72,
            "name": "Intellostooge",
            "bonuses": [
                "+50 WIS"
            ],
            "x": 190,
            "y": 194,
            "previousRequired": 69,
            "cost": 4
        }),
        new StarSignBase(73, <StarSignModel>{
            "index": 73,
            "name": "S. Tealio",
            "bonuses": [
                "+12% Ninja Twin",
                "Stealth"
            ],
            "x": 250,
            "y": 322,
            "previousRequired": 65,
            "cost": 3
        }),
        new StarSignBase(74, <StarSignModel>{
            "index": 74,
            "name": "Sneekee E. X.",
            "bonuses": [
                "+15% Sneaking EXP"
            ],
            "x": 293,
            "y": 269,
            "previousRequired": 73,
            "cost": 3
        }),
        new StarSignBase(75, <StarSignModel>{
            "index": 75,
            "name": "Jadaciussi",
            "bonuses": [
                "+10% Jade Gain",
                "(Multiplicative!)"
            ],
            "x": 385,
            "y": 233,
            "previousRequired": 74,
            "cost": 3
        }),
        new StarSignBase(76, <StarSignModel>{
            "index": 76,
            "name": "Druipi Major",
            "bonuses": [
                "+12% Drop Rate"
            ],
            "x": 283,
            "y": 207,
            "previousRequired": 75,
            "cost": 4
        }),
        new StarSignBase(77, <StarSignModel>{
            "index": 77,
            "name": "Sumo Magno",
            "bonuses": [
                "+20% Summoning EXP"
            ],
            "x": 227,
            "y": 137,
            "previousRequired": 76,
            "cost": 4
        }),
        new StarSignBase(78, <StarSignModel>{
            "index": 78,
            "name": "Killian Maximus",
            "bonuses": [
                "+3% Multikill Per Tier"
            ],
            "x": 305,
            "y": 87,
            "previousRequired": 77,
            "cost": 5
        }),
        new StarSignBase(79, <StarSignModel>{
            "index": 79,
            "name": "Seraph Cosmos",
            "bonuses": [
                "All characters now get",
                "1.10x Star Sign bonuses",
                "per 20 Summoning LV"
            ],
            "x": 474,
            "y": 188,
            "previousRequired": 75,
            "cost": 11
        }),
        new StarSignBase(80, <StarSignModel>{
            "index": 80,
            "name": "Glimmer of Beyond",
            "bonuses": [
                "This star sign is",
                "unreachable for now..."
            ],
            "x": 679,
            "y": 344,
            "previousRequired": 64,
            "cost": 999
        }),
        new StarSignBase(81, <StarSignModel>{
            "index": 81,
            "name": "Fillerz48",
            "bonuses": [],
            "x": 859,
            "y": 386,
            "previousRequired": 80,
            "cost": 999
        }),
        new StarSignBase(82, <StarSignModel>{
            "index": 82,
            "name": "Fillerz49",
            "bonuses": [],
            "x": 891,
            "y": 290,
            "previousRequired": 81,
            "cost": 999
        }),
        new StarSignBase(83, <StarSignModel>{
            "index": 83,
            "name": "Fillerz50",
            "bonuses": [],
            "x": 813,
            "y": 321,
            "previousRequired": 84,
            "cost": 999
        }),
        new StarSignBase(84, <StarSignModel>{
            "index": 84,
            "name": "Fillerz51",
            "bonuses": [],
            "x": 749,
            "y": 276,
            "previousRequired": 80,
            "cost": 999
        }),
        new StarSignBase(85, <StarSignModel>{
            "index": 85,
            "name": "Fillerz52",
            "bonuses": [],
            "x": 855,
            "y": 234,
            "previousRequired": 84,
            "cost": 999
        }),
        new StarSignBase(86, <StarSignModel>{
            "index": 86,
            "name": "Fillerz53",
            "bonuses": [],
            "x": 898,
            "y": 133,
            "previousRequired": 85,
            "cost": 999
        }),
        new StarSignBase(87, <StarSignModel>{
            "index": 87,
            "name": "Fillerz54",
            "bonuses": [],
            "x": 879,
            "y": 77,
            "previousRequired": 86,
            "cost": 999
        }),
        new StarSignBase(88, <StarSignModel>{
            "index": 88,
            "name": "Fillerz55",
            "bonuses": [],
            "x": 813,
            "y": 108,
            "previousRequired": 85,
            "cost": 999
        }),
        new StarSignBase(89, <StarSignModel>{
            "index": 89,
            "name": "Fillerz56",
            "bonuses": [],
            "x": 751,
            "y": 79,
            "previousRequired": 88,
            "cost": 999
        }),
        new StarSignBase(90, <StarSignModel>{
            "index": 90,
            "name": "Fillerz57",
            "bonuses": [],
            "x": 709,
            "y": 160,
            "previousRequired": 88,
            "cost": 999
        }),
        new StarSignBase(91, <StarSignModel>{
            "index": 91,
            "name": "Fillerz58",
            "bonuses": [],
            "x": 657,
            "y": 104,
            "previousRequired": 90,
            "cost": 999
        }),
        new StarSignBase(92, <StarSignModel>{
            "index": 92,
            "name": "Fillerz59",
            "bonuses": [],
            "x": 701,
            "y": 235,
            "previousRequired": 90,
            "cost": 999
        }),
        new StarSignBase(93, <StarSignModel>{
            "index": 93,
            "name": "Fillerz32",
            "bonuses": [],
            "x": 618,
            "y": 247,
            "previousRequired": 92,
            "cost": 999
        })    
]
}
