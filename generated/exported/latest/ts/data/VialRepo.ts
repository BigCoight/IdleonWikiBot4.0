import { GameText } from '../model/gameText';
import { VialModel } from '../model/vialModel';

export class VialBase { constructor(public index: number, public data: VialModel) { } }



export const initVialRepo = () => {
    return [    
        new VialBase(0, <VialModel>{
            "index": 0,
            "name": new GameText("COPPER_CORONA"),
            "item": "Copper",
            "chance": 99
        }),
        new VialBase(1, <VialModel>{
            "index": 1,
            "name": new GameText("SIPPY_SPLINTERS"),
            "item": "OakTree",
            "chance": 90
        }),
        new VialBase(2, <VialModel>{
            "index": 2,
            "name": new GameText("MUSHROOM_SOUP"),
            "item": "Grasslands1",
            "chance": 80
        }),
        new VialBase(3, <VialModel>{
            "index": 3,
            "name": new GameText("SPOOL_SPRITE"),
            "item": "CraftMat1",
            "chance": 70
        }),
        new VialBase(4, <VialModel>{
            "index": 4,
            "name": new GameText("BARIUM_MIXTURE"),
            "item": "CopperBar",
            "chance": 60
        }),
        new VialBase(5, <VialModel>{
            "index": 5,
            "name": new GameText("DIETER_DRINK"),
            "item": "Grasslands3",
            "chance": 60
        }),
        new VialBase(6, <VialModel>{
            "index": 6,
            "name": new GameText("SKINNY_0_CAL"),
            "item": "Jungle2",
            "chance": 40
        }),
        new VialBase(7, <VialModel>{
            "index": 7,
            "name": new GameText("THUMB_POW"),
            "item": "CraftMat5",
            "chance": 50
        }),
        new VialBase(8, <VialModel>{
            "index": 8,
            "name": new GameText("JUNGLE_JUICE"),
            "item": "JungleTree",
            "chance": 40
        }),
        new VialBase(9, <VialModel>{
            "index": 9,
            "name": new GameText("BARLEY_BREW"),
            "item": "IronBar",
            "chance": 35
        }),
        new VialBase(10, <VialModel>{
            "index": 10,
            "name": new GameText("ANEARFUL"),
            "item": "Forest1",
            "chance": 30
        }),
        new VialBase(11, <VialModel>{
            "index": 11,
            "name": new GameText("TEA_WITH_PEA"),
            "item": "ToiletTree",
            "chance": 25
        }),
        new VialBase(12, <VialModel>{
            "index": 12,
            "name": new GameText("GOLD_GUZZLE"),
            "item": "Gold",
            "chance": 17
        }),
        new VialBase(13, <VialModel>{
            "index": 13,
            "name": new GameText("RAMIFICOCTION"),
            "item": "Forest3",
            "chance": 16
        }),
        new VialBase(14, <VialModel>{
            "index": 14,
            "name": new GameText("SEAWATER"),
            "item": "Fish1",
            "chance": 13
        }),
        new VialBase(15, <VialModel>{
            "index": 15,
            "name": new GameText("TAIL_TIME"),
            "item": "Sewers2",
            "chance": 9
        }),
        new VialBase(16, <VialModel>{
            "index": 16,
            "name": new GameText("FLY_IN_MY_DRINK"),
            "item": "Bug1",
            "chance": 13
        }),
        new VialBase(17, <VialModel>{
            "index": 17,
            "name": new GameText("MIMICRAUGHT"),
            "item": "DesertA2",
            "chance": 10
        }),
        new VialBase(18, <VialModel>{
            "index": 18,
            "name": new GameText("BLUE_FLAV"),
            "item": "Plat",
            "chance": 7
        }),
        new VialBase(19, <VialModel>{
            "index": 19,
            "name": new GameText("SLUG_SLURP"),
            "item": "Fish2",
            "chance": 11
        }),
        new VialBase(20, <VialModel>{
            "index": 20,
            "name": new GameText("PICKLE_JAR"),
            "item": "BobJoePickle",
            "chance": 1
        }),
        new VialBase(21, <VialModel>{
            "index": 21,
            "name": new GameText("FUR_REFRESHER"),
            "item": "SnowA1",
            "chance": 25
        }),
        new VialBase(22, <VialModel>{
            "index": 22,
            "name": new GameText("SIPPY_SOUL"),
            "item": "Soul1",
            "chance": 25
        }),
        new VialBase(23, <VialModel>{
            "index": 23,
            "name": new GameText("CRAB_JUICE"),
            "item": "Critter2",
            "chance": 20
        }),
        new VialBase(24, <VialModel>{
            "index": 24,
            "name": new GameText("VOID_VIAL"),
            "item": "Void",
            "chance": 20
        }),
        new VialBase(25, <VialModel>{
            "index": 25,
            "name": new GameText("RED_MALT"),
            "item": "Refinery1",
            "chance": 15
        }),
        new VialBase(26, <VialModel>{
            "index": 26,
            "name": new GameText("EW_GROSS_GROSS"),
            "item": "Bug5",
            "chance": 14
        }),
        new VialBase(27, <VialModel>{
            "index": 27,
            "name": new GameText("THE_SPANISH_SAHARA"),
            "item": "SaharanFoal",
            "chance": 13
        }),
        new VialBase(28, <VialModel>{
            "index": 28,
            "name": new GameText("POISON_TINCTURE"),
            "item": "Critter1A",
            "chance": 5
        }),
        new VialBase(29, <VialModel>{
            "index": 29,
            "name": new GameText("ETRUSCAN_LAGER"),
            "item": "SnowB2",
            "chance": 12
        }),
        new VialBase(30, <VialModel>{
            "index": 30,
            "name": new GameText("CHONKER_CHUG"),
            "item": "Soul2",
            "chance": 10
        }),
        new VialBase(31, <VialModel>{
            "index": 31,
            "name": new GameText("BUBONIC_BURP"),
            "item": "Critter4",
            "chance": 9
        }),
        new VialBase(32, <VialModel>{
            "index": 32,
            "name": new GameText("VISIBLE_INK"),
            "item": "SnowB3",
            "chance": 7
        }),
        new VialBase(33, <VialModel>{
            "index": 33,
            "name": new GameText("ORANGE_MALT"),
            "item": "Refinery2",
            "chance": 5
        }),
        new VialBase(34, <VialModel>{
            "index": 34,
            "name": new GameText("SNOW_SLURRY"),
            "item": "SnowB5",
            "chance": 4
        }),
        new VialBase(35, <VialModel>{
            "index": 35,
            "name": new GameText("SLOWERGY_DRINK"),
            "item": "Soul4",
            "chance": 3
        }),
        new VialBase(36, <VialModel>{
            "index": 36,
            "name": new GameText("SIPPY_CUP"),
            "item": "SnowC1",
            "chance": 3
        }),
        new VialBase(37, <VialModel>{
            "index": 37,
            "name": new GameText("BUNNY_BREW"),
            "item": "Critter7",
            "chance": 2
        }),
        new VialBase(38, <VialModel>{
            "index": 38,
            "name": new GameText("40-40_PURITY"),
            "item": "SnowC4",
            "chance": 2
        }),
        new VialBase(39, <VialModel>{
            "index": 39,
            "name": new GameText("SHAVED_ICE"),
            "item": "Refinery5",
            "chance": 1
        }),
        new VialBase(40, <VialModel>{
            "index": 40,
            "name": new GameText("GOOSEY_GLUG"),
            "item": "Critter9",
            "chance": 1
        }),
        new VialBase(41, <VialModel>{
            "index": 41,
            "name": new GameText("BALL_PICKLE_JAR"),
            "item": "BallJoePickle",
            "chance": 1
        }),
        new VialBase(42, <VialModel>{
            "index": 42,
            "name": new GameText("CAPACHINO"),
            "item": "GalaxyA1",
            "chance": 1
        }),
        new VialBase(43, <VialModel>{
            "index": 43,
            "name": new GameText("DONUT_DRINK"),
            "item": "GalaxyA3",
            "chance": 1
        }),
        new VialBase(44, <VialModel>{
            "index": 44,
            "name": new GameText("LONG_ISLAND_TEA"),
            "item": "Fish6",
            "chance": 1
        }),
        new VialBase(45, <VialModel>{
            "index": 45,
            "name": new GameText("SPOOK_PINT"),
            "item": "Soul5",
            "chance": 1
        }),
        new VialBase(46, <VialModel>{
            "index": 46,
            "name": new GameText("CALCIUM_CARBONATE"),
            "item": "GalaxyB3",
            "chance": 1
        }),
        new VialBase(47, <VialModel>{
            "index": 47,
            "name": new GameText("BLOAT_DRAFT"),
            "item": "Critter10",
            "chance": 1
        }),
        new VialBase(48, <VialModel>{
            "index": 48,
            "name": new GameText("CHOCO_MILKSHAKE"),
            "item": "GalaxyB4",
            "chance": 1
        }),
        new VialBase(49, <VialModel>{
            "index": 49,
            "name": new GameText("PEARL_SELTZER"),
            "item": "GalaxyC1b",
            "chance": 1
        }),
        new VialBase(50, <VialModel>{
            "index": 50,
            "name": new GameText("KRAKENADE"),
            "item": "Fish8",
            "chance": 1
        }),
        new VialBase(51, <VialModel>{
            "index": 51,
            "name": new GameText("ELECTROLYTE"),
            "item": "GalaxyC4",
            "chance": 1
        }),
        new VialBase(52, <VialModel>{
            "index": 52,
            "name": new GameText("ASH_AGUA"),
            "item": "LavaA1",
            "chance": 1
        }),
        new VialBase(53, <VialModel>{
            "index": 53,
            "name": new GameText("MAPLE_SYRUP"),
            "item": "Tree9",
            "chance": 1
        }),
        new VialBase(54, <VialModel>{
            "index": 54,
            "name": new GameText("HAMPTER_DRIPPY"),
            "item": "LavaA5b",
            "chance": 1
        }),
        new VialBase(55, <VialModel>{
            "index": 55,
            "name": new GameText("DREADNOG"),
            "item": "DreadloBar",
            "chance": 1
        }),
        new VialBase(56, <VialModel>{
            "index": 56,
            "name": new GameText("DUSTED_DRINK"),
            "item": "Bug10",
            "chance": 1
        }),
        new VialBase(57, <VialModel>{
            "index": 57,
            "name": new GameText("OJ_JOOCE"),
            "item": "LavaB3",
            "chance": 1
        }),
        new VialBase(58, <VialModel>{
            "index": 58,
            "name": new GameText("OOZIE_OOBLEK"),
            "item": "Soul6",
            "chance": 1
        }),
        new VialBase(59, <VialModel>{
            "index": 59,
            "name": new GameText("VENISON_MALT"),
            "item": "LavaC2",
            "chance": 1
        }),
        new VialBase(60, <VialModel>{
            "index": 60,
            "name": new GameText("MARBLE_MOCHA"),
            "item": "Marble",
            "chance": 1
        }),
        new VialBase(61, <VialModel>{
            "index": 61,
            "name": new GameText("WILLOW_SIPPY"),
            "item": "Tree11",
            "chance": 1
        }),
        new VialBase(62, <VialModel>{
            "index": 62,
            "name": new GameText("SHINYFIN_STEW"),
            "item": "Fish13",
            "chance": 1
        }),
        new VialBase(63, <VialModel>{
            "index": 63,
            "name": new GameText("DREAMY_DRINK"),
            "item": "Bug11",
            "chance": 1
        }),
        new VialBase(64, <VialModel>{
            "index": 64,
            "name": new GameText("RICECAKORADE"),
            "item": "SpiA2",
            "chance": 1
        }),
        new VialBase(65, <VialModel>{
            "index": 65,
            "name": new GameText("LADYBUG_SERUM"),
            "item": "Bug12",
            "chance": 1
        }),
        new VialBase(66, <VialModel>{
            "index": 66,
            "name": new GameText("FLAVORGIL"),
            "item": "Fish12",
            "chance": 1
        }),
        new VialBase(67, <VialModel>{
            "index": 67,
            "name": new GameText("GREENLEAF_TEA"),
            "item": "SpiB1",
            "chance": 1
        }),
        new VialBase(68, <VialModel>{
            "index": 68,
            "name": new GameText("FIREFLY_GROG"),
            "item": "Bug13",
            "chance": 1
        }),
        new VialBase(69, <VialModel>{
            "index": 69,
            "name": new GameText("DABAR_SPECIAL"),
            "item": "GodshardBar",
            "chance": 1
        }),
        new VialBase(70, <VialModel>{
            "index": 70,
            "name": new GameText("REFRESHMENT"),
            "item": "Soul7",
            "chance": 1
        }),
        new VialBase(71, <VialModel>{
            "index": 71,
            "name": new GameText("GIBBED_DRINK"),
            "item": "SpiC2",
            "chance": 1
        }),
        new VialBase(72, <VialModel>{
            "index": 72,
            "name": new GameText("DED_SAP"),
            "item": "Tree13",
            "chance": 1
        }),
        new VialBase(73, <VialModel>{
            "index": 73,
            "name": new GameText("ROYALE_COLA"),
            "item": "SpiD3",
            "chance": 1
        }),
        new VialBase(74, <VialModel>{
            "index": 74,
            "name": new GameText("TURTLE_TISANE"),
            "item": "Critter11",
            "chance": 1
        }),
        new VialBase(75, <VialModel>{
            "index": 75,
            "name": new GameText("CHAPTER_CHUG"),
            "item": "Spelunking0",
            "chance": 1
        }),
        new VialBase(76, <VialModel>{
            "index": 76,
            "name": new GameText("SIPPY_SEAWEED"),
            "item": "Tree14",
            "chance": 1
        }),
        new VialBase(77, <VialModel>{
            "index": 77,
            "name": new GameText("WRIGGLE_WATER"),
            "item": "w7A3",
            "chance": 1
        }),
        new VialBase(78, <VialModel>{
            "index": 78,
            "name": new GameText("ROCKY_BOBA"),
            "item": "Prehistrium",
            "chance": 1
        }),
        new VialBase(79, <VialModel>{
            "index": 79,
            "name": new GameText("OCTOSODA"),
            "item": "Soul8",
            "chance": 1
        }),
        new VialBase(80, <VialModel>{
            "index": 80,
            "name": new GameText("PAPER_PINT"),
            "item": "Spelunking2",
            "chance": 1
        }),
        new VialBase(81, <VialModel>{
            "index": 81,
            "name": new GameText("SCALE_ON_ICE"),
            "item": "w7A5",
            "chance": 1
        }),
        new VialBase(82, <VialModel>{
            "index": 82,
            "name": new GameText("TRASH_DRANK"),
            "item": "Bug15",
            "chance": 1
        }),
        new VialBase(83, <VialModel>{
            "index": 83,
            "name": new GameText("CRABOMAYSE"),
            "item": "w7A12",
            "chance": 1
        }),
        new VialBase(84, <VialModel>{
            "index": 84,
            "name": new GameText("SHIPINABOTTLE"),
            "item": "w7B12b",
            "chance": 1
        }),
        new VialBase(85, <VialModel>{
            "index": 85,
            "name": new GameText("CANTEEN_READ"),
            "item": "Spelunking5",
            "chance": 1
        })    
]
}
