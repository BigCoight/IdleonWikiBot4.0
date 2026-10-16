import { AlchemyVialModel } from '../model/alchemyVialModel';
import { GameText } from '../model/gameText';

export class AlchemyVialBase { constructor(public index: number, public data: AlchemyVialModel) { } }



export const initAlchemyVialRepo = () => {
    return [    
        new AlchemyVialBase(0, <AlchemyVialModel>{
            "index": 0,
            "name": new GameText("COPPER_CORONA"),
            "item": "Copper",
            "chance": 99
        }),
        new AlchemyVialBase(1, <AlchemyVialModel>{
            "index": 1,
            "name": new GameText("SIPPY_SPLINTERS"),
            "item": "OakTree",
            "chance": 90
        }),
        new AlchemyVialBase(2, <AlchemyVialModel>{
            "index": 2,
            "name": new GameText("MUSHROOM_SOUP"),
            "item": "Grasslands1",
            "chance": 80
        }),
        new AlchemyVialBase(3, <AlchemyVialModel>{
            "index": 3,
            "name": new GameText("SPOOL_SPRITE"),
            "item": "CraftMat1",
            "chance": 70
        }),
        new AlchemyVialBase(4, <AlchemyVialModel>{
            "index": 4,
            "name": new GameText("BARIUM_MIXTURE"),
            "item": "CopperBar",
            "chance": 60
        }),
        new AlchemyVialBase(5, <AlchemyVialModel>{
            "index": 5,
            "name": new GameText("DIETER_DRINK"),
            "item": "Grasslands3",
            "chance": 60
        }),
        new AlchemyVialBase(6, <AlchemyVialModel>{
            "index": 6,
            "name": new GameText("SKINNY_0_CAL"),
            "item": "Jungle2",
            "chance": 40
        }),
        new AlchemyVialBase(7, <AlchemyVialModel>{
            "index": 7,
            "name": new GameText("THUMB_POW"),
            "item": "CraftMat5",
            "chance": 50
        }),
        new AlchemyVialBase(8, <AlchemyVialModel>{
            "index": 8,
            "name": new GameText("JUNGLE_JUICE"),
            "item": "JungleTree",
            "chance": 40
        }),
        new AlchemyVialBase(9, <AlchemyVialModel>{
            "index": 9,
            "name": new GameText("BARLEY_BREW"),
            "item": "IronBar",
            "chance": 35
        }),
        new AlchemyVialBase(10, <AlchemyVialModel>{
            "index": 10,
            "name": new GameText("ANEARFUL"),
            "item": "Forest1",
            "chance": 30
        }),
        new AlchemyVialBase(11, <AlchemyVialModel>{
            "index": 11,
            "name": new GameText("TEA_WITH_PEA"),
            "item": "ToiletTree",
            "chance": 25
        }),
        new AlchemyVialBase(12, <AlchemyVialModel>{
            "index": 12,
            "name": new GameText("GOLD_GUZZLE"),
            "item": "Gold",
            "chance": 17
        }),
        new AlchemyVialBase(13, <AlchemyVialModel>{
            "index": 13,
            "name": new GameText("RAMIFICOCTION"),
            "item": "Forest3",
            "chance": 16
        }),
        new AlchemyVialBase(14, <AlchemyVialModel>{
            "index": 14,
            "name": new GameText("SEAWATER"),
            "item": "Fish1",
            "chance": 13
        }),
        new AlchemyVialBase(15, <AlchemyVialModel>{
            "index": 15,
            "name": new GameText("TAIL_TIME"),
            "item": "Sewers2",
            "chance": 9
        }),
        new AlchemyVialBase(16, <AlchemyVialModel>{
            "index": 16,
            "name": new GameText("FLY_IN_MY_DRINK"),
            "item": "Bug1",
            "chance": 13
        }),
        new AlchemyVialBase(17, <AlchemyVialModel>{
            "index": 17,
            "name": new GameText("MIMICRAUGHT"),
            "item": "DesertA2",
            "chance": 10
        }),
        new AlchemyVialBase(18, <AlchemyVialModel>{
            "index": 18,
            "name": new GameText("BLUE_FLAV"),
            "item": "Plat",
            "chance": 7
        }),
        new AlchemyVialBase(19, <AlchemyVialModel>{
            "index": 19,
            "name": new GameText("SLUG_SLURP"),
            "item": "Fish2",
            "chance": 11
        }),
        new AlchemyVialBase(20, <AlchemyVialModel>{
            "index": 20,
            "name": new GameText("PICKLE_JAR"),
            "item": "BobJoePickle",
            "chance": 1
        }),
        new AlchemyVialBase(21, <AlchemyVialModel>{
            "index": 21,
            "name": new GameText("FUR_REFRESHER"),
            "item": "SnowA1",
            "chance": 25
        }),
        new AlchemyVialBase(22, <AlchemyVialModel>{
            "index": 22,
            "name": new GameText("SIPPY_SOUL"),
            "item": "Soul1",
            "chance": 25
        }),
        new AlchemyVialBase(23, <AlchemyVialModel>{
            "index": 23,
            "name": new GameText("CRAB_JUICE"),
            "item": "Critter2",
            "chance": 20
        }),
        new AlchemyVialBase(24, <AlchemyVialModel>{
            "index": 24,
            "name": new GameText("VOID_VIAL"),
            "item": "Void",
            "chance": 20
        }),
        new AlchemyVialBase(25, <AlchemyVialModel>{
            "index": 25,
            "name": new GameText("RED_MALT"),
            "item": "Refinery1",
            "chance": 15
        }),
        new AlchemyVialBase(26, <AlchemyVialModel>{
            "index": 26,
            "name": new GameText("EW_GROSS_GROSS"),
            "item": "Bug5",
            "chance": 14
        }),
        new AlchemyVialBase(27, <AlchemyVialModel>{
            "index": 27,
            "name": new GameText("THE_SPANISH_SAHARA"),
            "item": "SaharanFoal",
            "chance": 13
        }),
        new AlchemyVialBase(28, <AlchemyVialModel>{
            "index": 28,
            "name": new GameText("POISON_TINCTURE"),
            "item": "Critter1A",
            "chance": 5
        }),
        new AlchemyVialBase(29, <AlchemyVialModel>{
            "index": 29,
            "name": new GameText("ETRUSCAN_LAGER"),
            "item": "SnowB2",
            "chance": 12
        }),
        new AlchemyVialBase(30, <AlchemyVialModel>{
            "index": 30,
            "name": new GameText("CHONKER_CHUG"),
            "item": "Soul2",
            "chance": 10
        }),
        new AlchemyVialBase(31, <AlchemyVialModel>{
            "index": 31,
            "name": new GameText("BUBONIC_BURP"),
            "item": "Critter4",
            "chance": 9
        }),
        new AlchemyVialBase(32, <AlchemyVialModel>{
            "index": 32,
            "name": new GameText("VISIBLE_INK"),
            "item": "SnowB3",
            "chance": 7
        }),
        new AlchemyVialBase(33, <AlchemyVialModel>{
            "index": 33,
            "name": new GameText("ORANGE_MALT"),
            "item": "Refinery2",
            "chance": 5
        }),
        new AlchemyVialBase(34, <AlchemyVialModel>{
            "index": 34,
            "name": new GameText("SNOW_SLURRY"),
            "item": "SnowB5",
            "chance": 4
        }),
        new AlchemyVialBase(35, <AlchemyVialModel>{
            "index": 35,
            "name": new GameText("SLOWERGY_DRINK"),
            "item": "Soul4",
            "chance": 3
        }),
        new AlchemyVialBase(36, <AlchemyVialModel>{
            "index": 36,
            "name": new GameText("SIPPY_CUP"),
            "item": "SnowC1",
            "chance": 3
        }),
        new AlchemyVialBase(37, <AlchemyVialModel>{
            "index": 37,
            "name": new GameText("BUNNY_BREW"),
            "item": "Critter7",
            "chance": 2
        }),
        new AlchemyVialBase(38, <AlchemyVialModel>{
            "index": 38,
            "name": new GameText("40-40_PURITY"),
            "item": "SnowC4",
            "chance": 2
        }),
        new AlchemyVialBase(39, <AlchemyVialModel>{
            "index": 39,
            "name": new GameText("SHAVED_ICE"),
            "item": "Refinery5",
            "chance": 1
        }),
        new AlchemyVialBase(40, <AlchemyVialModel>{
            "index": 40,
            "name": new GameText("GOOSEY_GLUG"),
            "item": "Critter9",
            "chance": 1
        }),
        new AlchemyVialBase(41, <AlchemyVialModel>{
            "index": 41,
            "name": new GameText("BALL_PICKLE_JAR"),
            "item": "BallJoePickle",
            "chance": 1
        }),
        new AlchemyVialBase(42, <AlchemyVialModel>{
            "index": 42,
            "name": new GameText("CAPACHINO"),
            "item": "GalaxyA1",
            "chance": 1
        }),
        new AlchemyVialBase(43, <AlchemyVialModel>{
            "index": 43,
            "name": new GameText("DONUT_DRINK"),
            "item": "GalaxyA3",
            "chance": 1
        }),
        new AlchemyVialBase(44, <AlchemyVialModel>{
            "index": 44,
            "name": new GameText("LONG_ISLAND_TEA"),
            "item": "Fish6",
            "chance": 1
        }),
        new AlchemyVialBase(45, <AlchemyVialModel>{
            "index": 45,
            "name": new GameText("SPOOK_PINT"),
            "item": "Soul5",
            "chance": 1
        }),
        new AlchemyVialBase(46, <AlchemyVialModel>{
            "index": 46,
            "name": new GameText("CALCIUM_CARBONATE"),
            "item": "GalaxyB3",
            "chance": 1
        }),
        new AlchemyVialBase(47, <AlchemyVialModel>{
            "index": 47,
            "name": new GameText("BLOAT_DRAFT"),
            "item": "Critter10",
            "chance": 1
        }),
        new AlchemyVialBase(48, <AlchemyVialModel>{
            "index": 48,
            "name": new GameText("CHOCO_MILKSHAKE"),
            "item": "GalaxyB4",
            "chance": 1
        }),
        new AlchemyVialBase(49, <AlchemyVialModel>{
            "index": 49,
            "name": new GameText("PEARL_SELTZER"),
            "item": "GalaxyC1b",
            "chance": 1
        }),
        new AlchemyVialBase(50, <AlchemyVialModel>{
            "index": 50,
            "name": new GameText("KRAKENADE"),
            "item": "Fish8",
            "chance": 1
        }),
        new AlchemyVialBase(51, <AlchemyVialModel>{
            "index": 51,
            "name": new GameText("ELECTROLYTE"),
            "item": "GalaxyC4",
            "chance": 1
        }),
        new AlchemyVialBase(52, <AlchemyVialModel>{
            "index": 52,
            "name": new GameText("ASH_AGUA"),
            "item": "LavaA1",
            "chance": 1
        }),
        new AlchemyVialBase(53, <AlchemyVialModel>{
            "index": 53,
            "name": new GameText("MAPLE_SYRUP"),
            "item": "Tree9",
            "chance": 1
        }),
        new AlchemyVialBase(54, <AlchemyVialModel>{
            "index": 54,
            "name": new GameText("HAMPTER_DRIPPY"),
            "item": "LavaA5b",
            "chance": 1
        }),
        new AlchemyVialBase(55, <AlchemyVialModel>{
            "index": 55,
            "name": new GameText("DREADNOG"),
            "item": "DreadloBar",
            "chance": 1
        }),
        new AlchemyVialBase(56, <AlchemyVialModel>{
            "index": 56,
            "name": new GameText("DUSTED_DRINK"),
            "item": "Bug10",
            "chance": 1
        }),
        new AlchemyVialBase(57, <AlchemyVialModel>{
            "index": 57,
            "name": new GameText("OJ_JOOCE"),
            "item": "LavaB3",
            "chance": 1
        }),
        new AlchemyVialBase(58, <AlchemyVialModel>{
            "index": 58,
            "name": new GameText("OOZIE_OOBLEK"),
            "item": "Soul6",
            "chance": 1
        }),
        new AlchemyVialBase(59, <AlchemyVialModel>{
            "index": 59,
            "name": new GameText("VENISON_MALT"),
            "item": "LavaC2",
            "chance": 1
        }),
        new AlchemyVialBase(60, <AlchemyVialModel>{
            "index": 60,
            "name": new GameText("MARBLE_MOCHA"),
            "item": "Marble",
            "chance": 1
        }),
        new AlchemyVialBase(61, <AlchemyVialModel>{
            "index": 61,
            "name": new GameText("WILLOW_SIPPY"),
            "item": "Tree11",
            "chance": 1
        }),
        new AlchemyVialBase(62, <AlchemyVialModel>{
            "index": 62,
            "name": new GameText("SHINYFIN_STEW"),
            "item": "Fish13",
            "chance": 1
        }),
        new AlchemyVialBase(63, <AlchemyVialModel>{
            "index": 63,
            "name": new GameText("DREAMY_DRINK"),
            "item": "Bug11",
            "chance": 1
        }),
        new AlchemyVialBase(64, <AlchemyVialModel>{
            "index": 64,
            "name": new GameText("RICECAKORADE"),
            "item": "SpiA2",
            "chance": 1
        }),
        new AlchemyVialBase(65, <AlchemyVialModel>{
            "index": 65,
            "name": new GameText("LADYBUG_SERUM"),
            "item": "Bug12",
            "chance": 1
        }),
        new AlchemyVialBase(66, <AlchemyVialModel>{
            "index": 66,
            "name": new GameText("FLAVORGIL"),
            "item": "Fish12",
            "chance": 1
        }),
        new AlchemyVialBase(67, <AlchemyVialModel>{
            "index": 67,
            "name": new GameText("GREENLEAF_TEA"),
            "item": "SpiB1",
            "chance": 1
        }),
        new AlchemyVialBase(68, <AlchemyVialModel>{
            "index": 68,
            "name": new GameText("FIREFLY_GROG"),
            "item": "Bug13",
            "chance": 1
        }),
        new AlchemyVialBase(69, <AlchemyVialModel>{
            "index": 69,
            "name": new GameText("DABAR_SPECIAL"),
            "item": "GodshardBar",
            "chance": 1
        }),
        new AlchemyVialBase(70, <AlchemyVialModel>{
            "index": 70,
            "name": new GameText("REFRESHMENT"),
            "item": "Soul7",
            "chance": 1
        }),
        new AlchemyVialBase(71, <AlchemyVialModel>{
            "index": 71,
            "name": new GameText("GIBBED_DRINK"),
            "item": "SpiC2",
            "chance": 1
        }),
        new AlchemyVialBase(72, <AlchemyVialModel>{
            "index": 72,
            "name": new GameText("DED_SAP"),
            "item": "Tree13",
            "chance": 1
        }),
        new AlchemyVialBase(73, <AlchemyVialModel>{
            "index": 73,
            "name": new GameText("ROYALE_COLA"),
            "item": "SpiD3",
            "chance": 1
        }),
        new AlchemyVialBase(74, <AlchemyVialModel>{
            "index": 74,
            "name": new GameText("TURTLE_TISANE"),
            "item": "Critter11",
            "chance": 1
        }),
        new AlchemyVialBase(75, <AlchemyVialModel>{
            "index": 75,
            "name": new GameText("CHAPTER_CHUG"),
            "item": "Spelunking0",
            "chance": 1
        }),
        new AlchemyVialBase(76, <AlchemyVialModel>{
            "index": 76,
            "name": new GameText("SIPPY_SEAWEED"),
            "item": "Tree14",
            "chance": 1
        }),
        new AlchemyVialBase(77, <AlchemyVialModel>{
            "index": 77,
            "name": new GameText("WRIGGLE_WATER"),
            "item": "w7A3",
            "chance": 1
        }),
        new AlchemyVialBase(78, <AlchemyVialModel>{
            "index": 78,
            "name": new GameText("ROCKY_BOBA"),
            "item": "Prehistrium",
            "chance": 1
        }),
        new AlchemyVialBase(79, <AlchemyVialModel>{
            "index": 79,
            "name": new GameText("OCTOSODA"),
            "item": "Soul8",
            "chance": 1
        }),
        new AlchemyVialBase(80, <AlchemyVialModel>{
            "index": 80,
            "name": new GameText("PAPER_PINT"),
            "item": "Spelunking2",
            "chance": 1
        }),
        new AlchemyVialBase(81, <AlchemyVialModel>{
            "index": 81,
            "name": new GameText("SCALE_ON_ICE"),
            "item": "w7A5",
            "chance": 1
        }),
        new AlchemyVialBase(82, <AlchemyVialModel>{
            "index": 82,
            "name": new GameText("TRASH_DRANK"),
            "item": "Bug15",
            "chance": 1
        }),
        new AlchemyVialBase(83, <AlchemyVialModel>{
            "index": 83,
            "name": new GameText("CRABOMAYSE"),
            "item": "w7A12",
            "chance": 1
        }),
        new AlchemyVialBase(84, <AlchemyVialModel>{
            "index": 84,
            "name": new GameText("SHIPINABOTTLE"),
            "item": "w7B12b",
            "chance": 1
        }),
        new AlchemyVialBase(85, <AlchemyVialModel>{
            "index": 85,
            "name": new GameText("CANTEEN_READ"),
            "item": "Spelunking5",
            "chance": 1
        }),
        new AlchemyVialBase(86, <AlchemyVialModel>{
            "index": 86,
            "name": new GameText("SPIKED_DRINK"),
            "item": "w7B10",
            "chance": 1
        })    
]
}
