import { ExoticMarketUpgradeModel } from '../model/exoticMarketUpgradeModel';

export class ExoticMarketUpgradeBase { constructor(public index: number, public data: ExoticMarketUpgradeModel) { } }



export const initExoticMarketRepo = () => {
    return [    
        new ExoticMarketUpgradeBase(0, <ExoticMarketUpgradeModel>{
            "name": "SPROUTLUCK I",
            "bonus": "}x crop evolution chance",
            "x1": 3,
            "x2": 500,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(1, <ExoticMarketUpgradeModel>{
            "name": "SPROUTLUCK II",
            "bonus": "}x crop evolution chance",
            "x1": 5,
            "x2": 600,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(2, <ExoticMarketUpgradeModel>{
            "name": "SPROUTLUCK III",
            "bonus": "}x crop evolution chance",
            "x1": 6,
            "x2": 700,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(3, <ExoticMarketUpgradeModel>{
            "name": "SPROUTLUCK IV",
            "bonus": "}x crop evolution chance",
            "x1": 7,
            "x2": 800,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(4, <ExoticMarketUpgradeModel>{
            "name": "GENEOLOGY I",
            "bonus": "+{% crop evolution chance per Farming LV above 50",
            "x1": 9,
            "x2": 6,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(5, <ExoticMarketUpgradeModel>{
            "name": "GENEOLOGY II",
            "bonus": "+{% crop evolution chance per Farming LV above 100",
            "x1": 11,
            "x2": 12,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(6, <ExoticMarketUpgradeModel>{
            "name": "GENEOLOGY III",
            "bonus": "+{% crop evolution chance per Farming LV above 150",
            "x1": 13,
            "x2": 20,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(7, <ExoticMarketUpgradeModel>{
            "name": "GENEOLOGY IV",
            "bonus": "+{% crop evolution chance per Farming LV above 200",
            "x1": 15,
            "x2": 28,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(8, <ExoticMarketUpgradeModel>{
            "name": "GENEOLOGY V",
            "bonus": "+{% crop evolution chance per Farming LV above 250",
            "x1": 16,
            "x2": 50,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(9, <ExoticMarketUpgradeModel>{
            "name": "STABLEROOT I",
            "bonus": "+{% Land Rank EXP gain for all plots",
            "x1": 17,
            "x2": 350,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(10, <ExoticMarketUpgradeModel>{
            "name": "STABLEROOT II",
            "bonus": "+{% Land Rank EXP gain for all plots",
            "x1": 18,
            "x2": 250,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(11, <ExoticMarketUpgradeModel>{
            "name": "STABLEROOT III",
            "bonus": "+{% Land Rank EXP gain for all plots",
            "x1": 20,
            "x2": 400,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(12, <ExoticMarketUpgradeModel>{
            "name": "VIGOUROOT I",
            "bonus": "}x Land Rank EXP gain for all plots",
            "x1": 21,
            "x2": 100,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(13, <ExoticMarketUpgradeModel>{
            "name": "VIGOUROOT II",
            "bonus": "}x Land Rank EXP gain for all plots",
            "x1": 23,
            "x2": 130,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(14, <ExoticMarketUpgradeModel>{
            "name": "PLUMP DATABASE",
            "bonus": "+{% higher bonuses from the Land Rank Database",
            "x1": 24,
            "x2": 60,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(15, <ExoticMarketUpgradeModel>{
            "name": "DATADIGGING",
            "bonus": "+$ higher max LV for 5th column of Land Rank Database",
            "x1": 25,
            "x2": 5,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(16, <ExoticMarketUpgradeModel>{
            "name": "LEGUMIOSO I",
            "bonus": "+{% Extra Beans from Legumulyte",
            "x1": 27,
            "x2": 250,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(17, <ExoticMarketUpgradeModel>{
            "name": "LEGUMIOSO II",
            "bonus": "+{% Extra Beans from Legumulyte",
            "x1": 29,
            "x2": 350,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(18, <ExoticMarketUpgradeModel>{
            "name": "LEGUMIOSO III",
            "bonus": "+{% Extra Beans from Legumulyte",
            "x1": 30,
            "x2": 420,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(19, <ExoticMarketUpgradeModel>{
            "name": "LARGUMES I",
            "bonus": "}x more Beans from Lugumulyte",
            "x1": 31,
            "x2": 90,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(20, <ExoticMarketUpgradeModel>{
            "name": "LARGUMES II",
            "bonus": "}x more Beans from Lugumulyte",
            "x1": 32,
            "x2": 130,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(21, <ExoticMarketUpgradeModel>{
            "name": "FARMER BRAIN",
            "bonus": "+{% Farming EXP gain on all characters",
            "x1": 33,
            "x2": 300,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(22, <ExoticMarketUpgradeModel>{
            "name": "FARMER KNOWHOW",
            "bonus": "}x Farming EXP gain on all characters",
            "x1": 34,
            "x2": 120,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(23, <ExoticMarketUpgradeModel>{
            "name": "STALK VALUE I",
            "bonus": "+{% higher Crop Value max cap",
            "x1": 36,
            "x2": 50,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(24, <ExoticMarketUpgradeModel>{
            "name": "STALK VALUE II",
            "bonus": "+{% higher Crop Value max cap",
            "x1": 37,
            "x2": 70,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(25, <ExoticMarketUpgradeModel>{
            "name": "STALK VALUE III",
            "bonus": "+{% higher Crop Value max cap",
            "x1": 38,
            "x2": 120,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(26, <ExoticMarketUpgradeModel>{
            "name": "EVERGROW I",
            "bonus": "}x Overgrowth Chance for all crops",
            "x1": 40,
            "x2": 100,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(27, <ExoticMarketUpgradeModel>{
            "name": "EVERGROW II",
            "bonus": "}x Overgrowth Chance for all crops",
            "x1": 41,
            "x2": 150,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(28, <ExoticMarketUpgradeModel>{
            "name": "DOUBLE PETAL I",
            "bonus": "+{% chance for crops to be worth 2x when harvested",
            "x1": 42,
            "x2": 50,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(29, <ExoticMarketUpgradeModel>{
            "name": "DOUBLE PETAL II",
            "bonus": "+{% chance for crops to be worth 2x when harvested",
            "x1": 44,
            "x2": 70,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(30, <ExoticMarketUpgradeModel>{
            "name": "GOGOGROW",
            "bonus": "+{% Growth Speed for all land plots",
            "x1": 45,
            "x2": 50,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(31, <ExoticMarketUpgradeModel>{
            "name": "BOUNTIFUL I",
            "bonus": "+{% chance for +1 crop when fully grown",
            "x1": 46,
            "x2": 50,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(32, <ExoticMarketUpgradeModel>{
            "name": "BOUNTIFUL II",
            "bonus": "+{% chance for +1 crop when fully grown",
            "x1": 48,
            "x2": 60,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(33, <ExoticMarketUpgradeModel>{
            "name": "BOUNTIFUL III",
            "bonus": "+{% chance for +1 crop when fully grown",
            "x1": 50,
            "x2": 70,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(34, <ExoticMarketUpgradeModel>{
            "name": "BETTER DAY I",
            "bonus": "+{% cheaper Day Market upgrades",
            "x1": 51,
            "x2": 40,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(35, <ExoticMarketUpgradeModel>{
            "name": "BETTER DAY II",
            "bonus": "+{% cheaper Day Market upgrades",
            "x1": 53,
            "x2": 55,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(36, <ExoticMarketUpgradeModel>{
            "name": "BETTER NIGHT I",
            "bonus": "+{% cheaper Night Market upgrades",
            "x1": 54,
            "x2": 40,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(37, <ExoticMarketUpgradeModel>{
            "name": "BETTER NIGHT II",
            "bonus": "+{% cheaper Night Market upgrades",
            "x1": 56,
            "x2": 55,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(38, <ExoticMarketUpgradeModel>{
            "name": "BETTER EXOTIC",
            "bonus": "+{% extra LVs when buying Exotic Upgrades",
            "x1": 58,
            "x2": 70,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(39, <ExoticMarketUpgradeModel>{
            "name": "FREEXOTIC",
            "bonus": "+{% chance to save a purchase when buying Exotic",
            "x1": 60,
            "x2": 30,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(40, <ExoticMarketUpgradeModel>{
            "name": "SCIENTERRIFIC",
            "bonus": "+{% higher bonuses from Crop Scientist",
            "x1": 62,
            "x2": 20,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(41, <ExoticMarketUpgradeModel>{
            "name": "BRIAR PATCH",
            "bonus": "+{% Total Damage @ (Not Farming Related)",
            "x1": 64,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(42, <ExoticMarketUpgradeModel>{
            "name": "GRAVEL POUND",
            "bonus": "}x Total Spelunking POW @ (Not Farming Related)",
            "x1": 66,
            "x2": 300,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(43, <ExoticMarketUpgradeModel>{
            "name": "SAP SURGE",
            "bonus": "}x Amber found in Spelunking @ (Not Farming Related)",
            "x1": 67,
            "x2": 500,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(44, <ExoticMarketUpgradeModel>{
            "name": "4 LEAF CLOVER",
            "bonus": "+{% Palette Luck in Gaming @ (Not Farming Related)",
            "x1": 69,
            "x2": 150,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(45, <ExoticMarketUpgradeModel>{
            "name": "5 LEAF CLOVER",
            "bonus": "}x Artifact Find Chance @ (Not Farming Related)",
            "x1": 79,
            "x2": 30,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(46, <ExoticMarketUpgradeModel>{
            "name": "BUD COURIER",
            "bonus": "+{% chance for 2x Snail Mail @ (Not Farming Related)",
            "x1": 71,
            "x2": 35,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(47, <ExoticMarketUpgradeModel>{
            "name": "STUDIOUS SPORE",
            "bonus": "+{% Spelunking EXP Gain @ (Not Farming Related)",
            "x1": 73,
            "x2": 200,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(48, <ExoticMarketUpgradeModel>{
            "name": "PRISMA PETAL",
            "bonus": "+{% Prisma Bubble Bonus @ (Not Farming Related)",
            "x1": 75,
            "x2": 2,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(49, <ExoticMarketUpgradeModel>{
            "name": "EXALTED ELDOU",
            "bonus": "+{% Exalted Stamp Bonus @ (Not Farming Related)",
            "x1": 77,
            "x2": 2,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(50, <ExoticMarketUpgradeModel>{
            "name": "INTELLEAF",
            "bonus": "+{% Class EXP @ (Not Farming Related)",
            "x1": 78,
            "x2": 300,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(51, <ExoticMarketUpgradeModel>{
            "name": "GRAPEVINE",
            "bonus": "}x Villager EXP gain @ (Not Farming Related)",
            "x1": 81,
            "x2": 70,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(52, <ExoticMarketUpgradeModel>{
            "name": "HOLLOW TRUNK",
            "bonus": "}x Jar Collectibles Chance @ (Not Farming Related)",
            "x1": 83,
            "x2": 200,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(53, <ExoticMarketUpgradeModel>{
            "name": "BONEMEAL SOIL",
            "bonus": "+{% Deathbringer Bones @ (Not Farming Related)",
            "x1": 85,
            "x2": 160,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(54, <ExoticMarketUpgradeModel>{
            "name": "FORCE OF NAUTRE",
            "bonus": "+{% Windwalker Dust @ (Not Farming Related)",
            "x1": 86,
            "x2": 160,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(55, <ExoticMarketUpgradeModel>{
            "name": "PURPLE GRASS",
            "bonus": "+{% Arcane Cultist Tachyons @ (Not Farming Related)",
            "x1": 87,
            "x2": 160,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(56, <ExoticMarketUpgradeModel>{
            "name": "POTENT HEMLOCK",
            "bonus": "+{% Kill per Kill @ (Not Farming Related)",
            "x1": 88,
            "x2": 35,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(57, <ExoticMarketUpgradeModel>{
            "name": "GOLD FIGLEAF",
            "bonus": "+{% Gold Balls gained in Arcade @ (Not Farming Related)",
            "x1": 89,
            "x2": 10,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(58, <ExoticMarketUpgradeModel>{
            "name": "SNAPEGRASS",
            "bonus": "}x Jade Gain in Sneaking @ (Not Farming Related)",
            "x1": 91,
            "x2": 1500,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(59, <ExoticMarketUpgradeModel>{
            "name": "POMMELION SEED",
            "bonus": "+{% Drop Rate @ (Not Farming Related)",
            "x1": 92,
            "x2": 25,
            "x3": 1,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(60, <ExoticMarketUpgradeModel>{
            "name": "NAME MAGNI",
            "bonus": "+{% everything is awesome evrythn is cool when u r tem",
            "x1": 93,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(61, <ExoticMarketUpgradeModel>{
            "name": "NAME MAGNI",
            "bonus": "+{% everything is awesome evrythn is cool when u r tem",
            "x1": 94,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(62, <ExoticMarketUpgradeModel>{
            "name": "NAME MAGNI",
            "bonus": "+{% everything is awesome evrythn is cool when u r tem",
            "x1": 95,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(63, <ExoticMarketUpgradeModel>{
            "name": "NAME MAGNI",
            "bonus": "+{% everything is awesome evrythn is cool when u r tem",
            "x1": 96,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(64, <ExoticMarketUpgradeModel>{
            "name": "NAME MAGNI",
            "bonus": "+{% everything is awesome evrythn is cool when u r tem",
            "x1": 97,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(65, <ExoticMarketUpgradeModel>{
            "name": "NAME MAGNI",
            "bonus": "+{% everything is awesome evrythn is cool when u r tem",
            "x1": 98,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(66, <ExoticMarketUpgradeModel>{
            "name": "NAME MAGNI",
            "bonus": "+{% everything is awesome evrythn is cool when u r tem",
            "x1": 99,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(67, <ExoticMarketUpgradeModel>{
            "name": "NAME MAGNI",
            "bonus": "+{% everything is awesome evrythn is cool when u r tem",
            "x1": 100,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(68, <ExoticMarketUpgradeModel>{
            "name": "NAME MAGNI",
            "bonus": "+{% everything is awesome evrythn is cool when u r tem",
            "x1": 101,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(69, <ExoticMarketUpgradeModel>{
            "name": "NAME MAGNI",
            "bonus": "+{% everything is awesome evrythn is cool when u r tem",
            "x1": 102,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(70, <ExoticMarketUpgradeModel>{
            "name": "NAME MAGNI",
            "bonus": "+{% everything is awesome evrythn is cool when u r tem",
            "x1": 104,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(71, <ExoticMarketUpgradeModel>{
            "name": "NAME MAGNI",
            "bonus": "+{% everything is awesome evrythn is cool when u r tem",
            "x1": 106,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(72, <ExoticMarketUpgradeModel>{
            "name": "NAME MAGNI",
            "bonus": "+{% everything is awesome evrythn is cool when u r tem",
            "x1": 108,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(73, <ExoticMarketUpgradeModel>{
            "name": "NAME MAGNI",
            "bonus": "+{% everything is awesome evrythn is cool when u r tem",
            "x1": 110,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(74, <ExoticMarketUpgradeModel>{
            "name": "NAME MAGNI",
            "bonus": "+{% everything is awesome evrythn is cool when u r tem",
            "x1": 112,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(75, <ExoticMarketUpgradeModel>{
            "name": "NAME MAGNI",
            "bonus": "+{% everything is awesome evrythn is cool when u r tem",
            "x1": 113,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(76, <ExoticMarketUpgradeModel>{
            "name": "NAME MAGNI",
            "bonus": "+{% everything is awesome evrythn is cool when u r tem",
            "x1": 114,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(77, <ExoticMarketUpgradeModel>{
            "name": "NAME MAGNI",
            "bonus": "+{% everything is awesome evrythn is cool when u r tem",
            "x1": 116,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(78, <ExoticMarketUpgradeModel>{
            "name": "NAME MAGNI",
            "bonus": "+{% everything is awesome evrythn is cool when u r tem",
            "x1": 118,
            "x2": 1,
            "x3": 0,
            "x4": 2
        }),
        new ExoticMarketUpgradeBase(79, <ExoticMarketUpgradeModel>{
            "name": "NAME MAGNI",
            "bonus": "+{% everything is awesome evrythn is cool when u r tem",
            "x1": 119,
            "x2": 1,
            "x3": 0,
            "x4": 2
        })    
]
}
