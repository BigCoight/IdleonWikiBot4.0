import { TalentTreeModel } from '../model/talentTreeModel';

export class TalentTreeBase { constructor(public index: number, public data: TalentTreeModel) { } }



export const initTalentTreeRepo = () => {
    return [    
        new TalentTreeBase(0, <TalentTreeModel>{
            "name": "BEGINNER",
            "special": false,
            "talents": [
                0,
                1,
                8,
                9,
                5,
                10,
                11,
                12,
                13,
                6,
                75,
                76,
                77,
                78,
                79
            ]
        }),
        new TalentTreeBase(1, <TalentTreeModel>{
            "name": "JOURNEYMAN",
            "special": false,
            "talents": [
                15,
                16,
                17,
                18,
                19,
                20,
                21,
                22,
                23,
                24,
                25,
                26,
                27,
                28,
                29
            ]
        }),
        new TalentTreeBase(2, <TalentTreeModel>{
            "name": "MAESTRO",
            "special": false,
            "talents": [
                30,
                31,
                32,
                33,
                34,
                35,
                36,
                37,
                38,
                39,
                40,
                41,
                42,
                43,
                44
            ]
        }),
        new TalentTreeBase(3, <TalentTreeModel>{
            "name": "VOIDWALKER",
            "special": false,
            "talents": [
                45,
                46,
                47,
                48,
                49,
                50,
                51,
                52,
                53,
                54,
                55,
                56,
                57,
                58,
                59
            ]
        }),
        new TalentTreeBase(4, <TalentTreeModel>{
            "name": "INFINILYTE",
            "special": false,
            "talents": [
                60,
                61,
                62,
                63,
                64,
                65,
                66,
                67,
                68,
                69,
                70,
                71,
                72,
                73,
                74
            ]
        }),
        new TalentTreeBase(5, <TalentTreeModel>{
            "name": "RAGE BASICS",
            "special": false,
            "talents": [
                0,
                1,
                8,
                9,
                5,
                10,
                11,
                12,
                13,
                6,
                85,
                86,
                87,
                88,
                89
            ]
        }),
        new TalentTreeBase(6, <TalentTreeModel>{
            "name": "WARRIOR",
            "special": false,
            "talents": [
                90,
                91,
                92,
                93,
                94,
                95,
                96,
                97,
                98,
                99,
                100,
                101,
                102,
                103,
                104
            ]
        }),
        new TalentTreeBase(7, <TalentTreeModel>{
            "name": "BARBARIAN",
            "special": false,
            "talents": [
                105,
                106,
                107,
                108,
                109,
                110,
                111,
                112,
                81,
                114,
                115,
                116,
                117,
                118,
                119
            ]
        }),
        new TalentTreeBase(8, <TalentTreeModel>{
            "name": "SQUIRE",
            "special": false,
            "talents": [
                120,
                121,
                122,
                123,
                124,
                125,
                111,
                127,
                81,
                129,
                130,
                131,
                132,
                133,
                119
            ]
        }),
        new TalentTreeBase(9, <TalentTreeModel>{
            "name": "BLOOD BERSERKER",
            "special": false,
            "talents": [
                135,
                136,
                137,
                138,
                139,
                140,
                141,
                142,
                143,
                144,
                145,
                146,
                147,
                148,
                149
            ]
        }),
        new TalentTreeBase(10, <TalentTreeModel>{
            "name": "NOPE",
            "special": false,
            "talents": [
                150,
                151,
                152,
                153,
                154,
                155,
                156,
                157,
                158,
                159,
                160,
                161,
                162,
                163,
                164
            ]
        }),
        new TalentTreeBase(11, <TalentTreeModel>{
            "name": "DIVINE KNIGHT",
            "special": false,
            "talents": [
                165,
                166,
                167,
                168,
                169,
                170,
                141,
                142,
                143,
                144,
                175,
                176,
                177,
                178,
                149
            ]
        }),
        new TalentTreeBase(12, <TalentTreeModel>{
            "name": "NOPE",
            "special": false,
            "talents": [
                180,
                181,
                182,
                183,
                184,
                185,
                186,
                187,
                188,
                189,
                190,
                191,
                192,
                193,
                194
            ]
        }),
        new TalentTreeBase(13, <TalentTreeModel>{
            "name": "DEATH BRINGER",
            "special": false,
            "talents": [
                195,
                196,
                197,
                198,
                199,
                200,
                201,
                202,
                203,
                204,
                205,
                206,
                207,
                208,
                209
            ]
        }),
        new TalentTreeBase(14, <TalentTreeModel>{
            "name": "FILLER",
            "special": false,
            "talents": [
                210,
                211,
                212,
                213,
                214,
                215,
                216,
                217,
                218,
                219,
                220,
                221,
                222,
                223,
                224
            ]
        }),
        new TalentTreeBase(15, <TalentTreeModel>{
            "name": "ROYAL GUARDIAN",
            "special": false,
            "talents": [
                225,
                226,
                227,
                229,
                228,
                230,
                231,
                232,
                203,
                234,
                235,
                236,
                237,
                238,
                239
            ]
        }),
        new TalentTreeBase(16, <TalentTreeModel>{
            "name": "FILLER",
            "special": false,
            "talents": [
                240,
                241,
                242,
                243,
                244,
                245,
                246,
                247,
                248,
                249,
                250,
                251,
                252,
                253,
                254
            ]
        }),
        new TalentTreeBase(17, <TalentTreeModel>{
            "name": "CALM BASICS",
            "special": false,
            "talents": [
                0,
                1,
                8,
                9,
                5,
                10,
                11,
                12,
                13,
                6,
                263,
                266,
                267,
                268,
                269
            ]
        }),
        new TalentTreeBase(18, <TalentTreeModel>{
            "name": "ARCHER",
            "special": false,
            "talents": [
                270,
                271,
                272,
                273,
                274,
                284,
                276,
                277,
                278,
                279,
                280,
                281,
                282,
                283,
                265
            ]
        }),
        new TalentTreeBase(19, <TalentTreeModel>{
            "name": "BOWMAN",
            "special": false,
            "talents": [
                285,
                286,
                287,
                288,
                289,
                290,
                291,
                292,
                293,
                294,
                295,
                296,
                297,
                298,
                299
            ]
        }),
        new TalentTreeBase(20, <TalentTreeModel>{
            "name": "HUNTER",
            "special": false,
            "talents": [
                300,
                301,
                302,
                303,
                304,
                305,
                291,
                307,
                293,
                309,
                310,
                311,
                312,
                313,
                299
            ]
        }),
        new TalentTreeBase(21, <TalentTreeModel>{
            "name": "SIEGE BREAKER",
            "special": false,
            "talents": [
                360,
                316,
                317,
                318,
                319,
                320,
                366,
                367,
                368,
                144,
                325,
                326,
                327,
                328,
                374
            ]
        }),
        new TalentTreeBase(22, <TalentTreeModel>{
            "name": "NOPE",
            "special": false,
            "talents": [
                330,
                331,
                332,
                333,
                334,
                335,
                336,
                337,
                338,
                339,
                340,
                341,
                342,
                343,
                344
            ]
        }),
        new TalentTreeBase(23, <TalentTreeModel>{
            "name": "NOPE",
            "special": false,
            "talents": [
                345,
                346,
                347,
                348,
                349,
                350,
                351,
                352,
                353,
                354,
                355,
                356,
                357,
                358,
                359
            ]
        }),
        new TalentTreeBase(24, <TalentTreeModel>{
            "name": "BEAST MASTER",
            "special": false,
            "talents": [
                315,
                361,
                362,
                363,
                364,
                365,
                366,
                367,
                368,
                144,
                370,
                371,
                372,
                373,
                374
            ]
        }),
        new TalentTreeBase(25, <TalentTreeModel>{
            "name": "FILLER",
            "special": false,
            "talents": [
                375,
                376,
                377,
                378,
                379,
                380,
                381,
                382,
                383,
                384,
                385,
                386,
                387,
                388,
                389
            ]
        }),
        new TalentTreeBase(26, <TalentTreeModel>{
            "name": "FILLER",
            "special": false,
            "talents": [
                390,
                391,
                392,
                393,
                394,
                395,
                396,
                397,
                398,
                399,
                400,
                401,
                402,
                403,
                404
            ]
        }),
        new TalentTreeBase(27, <TalentTreeModel>{
            "name": "FILLER",
            "special": false,
            "talents": [
                405,
                406,
                407,
                408,
                409,
                410,
                411,
                412,
                413,
                414,
                415,
                416,
                417,
                418,
                419
            ]
        }),
        new TalentTreeBase(28, <TalentTreeModel>{
            "name": "WIND WALKER",
            "special": false,
            "talents": [
                420,
                421,
                422,
                423,
                424,
                425,
                426,
                427,
                428,
                429,
                430,
                431,
                432,
                433,
                434
            ]
        }),
        new TalentTreeBase(29, <TalentTreeModel>{
            "name": "SAVVY BASICS",
            "special": false,
            "talents": [
                0,
                1,
                8,
                9,
                5,
                10,
                11,
                12,
                13,
                6,
                445,
                446,
                447,
                448,
                449
            ]
        }),
        new TalentTreeBase(30, <TalentTreeModel>{
            "name": "MAGE",
            "special": false,
            "talents": [
                450,
                451,
                452,
                453,
                454,
                455,
                456,
                457,
                458,
                459,
                460,
                461,
                462,
                464,
                463
            ]
        }),
        new TalentTreeBase(31, <TalentTreeModel>{
            "name": "WIZARD",
            "special": false,
            "talents": [
                465,
                466,
                467,
                468,
                469,
                470,
                486,
                472,
                488,
                474,
                475,
                476,
                477,
                478,
                494
            ]
        }),
        new TalentTreeBase(32, <TalentTreeModel>{
            "name": "SHAMAN",
            "special": false,
            "talents": [
                480,
                481,
                482,
                483,
                484,
                485,
                486,
                487,
                488,
                489,
                490,
                491,
                492,
                493,
                494
            ]
        }),
        new TalentTreeBase(33, <TalentTreeModel>{
            "name": "ELEMENTAL SORCERER",
            "special": false,
            "talents": [
                495,
                496,
                497,
                498,
                499,
                500,
                531,
                532,
                533,
                144,
                505,
                506,
                507,
                508,
                539
            ]
        }),
        new TalentTreeBase(34, <TalentTreeModel>{
            "name": "SPIRITUAL MONK",
            "special": false,
            "talents": [
                510,
                511,
                512,
                513,
                514,
                515,
                516,
                517,
                518,
                519,
                520,
                521,
                522,
                523,
                524
            ]
        }),
        new TalentTreeBase(35, <TalentTreeModel>{
            "name": "BUBONIC CONJUROR",
            "special": false,
            "talents": [
                525,
                526,
                527,
                528,
                529,
                530,
                531,
                532,
                533,
                144,
                535,
                536,
                537,
                538,
                539
            ]
        }),
        new TalentTreeBase(36, <TalentTreeModel>{
            "name": "NOPE",
            "special": false,
            "talents": [
                540,
                541,
                542,
                543,
                544,
                545,
                546,
                547,
                548,
                549,
                550,
                551,
                552,
                553,
                554
            ]
        }),
        new TalentTreeBase(37, <TalentTreeModel>{
            "name": "FILLER",
            "special": false,
            "talents": [
                555,
                556,
                557,
                558,
                559,
                560,
                561,
                562,
                563,
                564,
                565,
                566,
                567,
                568,
                569
            ]
        }),
        new TalentTreeBase(38, <TalentTreeModel>{
            "name": "FILLER",
            "special": false,
            "talents": [
                570,
                571,
                572,
                573,
                574,
                575,
                576,
                577,
                578,
                579,
                580,
                581,
                582,
                583,
                584
            ]
        }),
        new TalentTreeBase(39, <TalentTreeModel>{
            "name": "ARCANE CULTIST",
            "special": false,
            "talents": [
                585,
                586,
                587,
                588,
                589,
                590,
                591,
                592,
                593,
                594,
                595,
                596,
                597,
                598,
                599
            ]
        }),
        new TalentTreeBase(40, <TalentTreeModel>{
            "name": "FILLER",
            "special": false,
            "talents": [
                600,
                601,
                602,
                603,
                604,
                605,
                606,
                607,
                608,
                609,
                610,
                611,
                612,
                613,
                614
            ]
        }),
        new TalentTreeBase(41, <TalentTreeModel>{
            "name": "Special Talent 1",
            "special": true,
            "talents": [
                657,
                658,
                617,
                618,
                619,
                620,
                621,
                622,
                623,
                624,
                616,
                626,
                627
            ]
        }),
        new TalentTreeBase(42, <TalentTreeModel>{
            "name": "Special Talent 2",
            "special": true,
            "talents": [
                632,
                631,
                630,
                629,
                628,
                633,
                634,
                635,
                636,
                637,
                638,
                639,
                640
            ]
        }),
        new TalentTreeBase(43, <TalentTreeModel>{
            "name": "Special Talent 3",
            "special": true,
            "talents": [
                641,
                642,
                643,
                644,
                645,
                646,
                647,
                625,
                649,
                650,
                651,
                652,
                653
            ]
        }),
        new TalentTreeBase(44, <TalentTreeModel>{
            "name": "Special Talent 4",
            "special": true,
            "talents": [
                654,
                655,
                656,
                615,
                648,
                659,
                660,
                661,
                662,
                663,
                664,
                665,
                666
            ]
        }),
        new TalentTreeBase(45, <TalentTreeModel>{
            "name": "Special Talent 5",
            "special": true,
            "talents": [
                667,
                668,
                669,
                670,
                671,
                672,
                673,
                674,
                675,
                676,
                677,
                678,
                679
            ]
        })    
]
}
