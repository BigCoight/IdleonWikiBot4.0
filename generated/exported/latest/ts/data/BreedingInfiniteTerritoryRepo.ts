import { BreedingInfiniteTerritoryModel } from '../model/breedingInfiniteTerritoryModel';
import { BreedingTerritoryEnemyModel } from '../model/breedingTerritoryEnemyModel';
import { GameText } from '../model/gameText';

export class BreedingInfiniteTerritoryBase { constructor(public index: number, public data: BreedingInfiniteTerritoryModel) { } }



export const initBreedingInfiniteTerritoryRepo = () => {
    return [    
        new BreedingInfiniteTerritoryBase(0, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("shovelR"),
                    "health": 50,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("shovelR"),
                    "health": 50,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("shovelR"),
                    "health": 125,
                    "colour": 0,
                    "size": 300
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                273,
                4044453.4564464167,
                6637940589.66478,
                6535825887861.313
            ]
        }),
        new BreedingInfiniteTerritoryBase(1, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("mushG"),
                    "health": 500,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("beanG"),
                    "health": 10,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                271.19999999999993,
                3789427.069991787,
                6115852635.472616,
                5985125346698.402
            ]
        }),
        new BreedingInfiniteTerritoryBase(2, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("carrotO"),
                    "health": 700,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("snakeG"),
                    "health": 10,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("frogBIG"),
                    "health": 25,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                510.2492399999998,
                6653066.546888856,
                10563424641.974154,
                10275701524931.19
            ]
        }),
        new BreedingInfiniteTerritoryBase(3, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("goblinG"),
                    "health": 800,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                250.4869191999999,
                3026540.9568964522,
                4729453546.160626,
                4573499369623.835
            ]
        }),
        new BreedingInfiniteTerritoryBase(4, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("acorn"),
                    "health": 900,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("frogD"),
                    "health": 210,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                589.2531626539998,
                6571151.375827992,
                10110265787.801805,
                9720097574469.02
            ]
        }),
        new BreedingInfiniteTerritoryBase(5, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("frogBIG"),
                    "health": 2500,
                    "colour": 70,
                    "size": 200
                },
                {
                    "id": new GameText("frogBIG"),
                    "health": 10,
                    "colour": 0,
                    "size": 100
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                689.8077311299196,
                7087407.202575553,
                10740727882.806658,
                10267169332678.21
            ]
        }),
        new BreedingInfiniteTerritoryBase(6, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("ratB"),
                    "health": 1500,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("ratB"),
                    "health": 1500,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("ratB"),
                    "health": 1500,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                1457.3662268262992,
                13794633.605406648,
                20598897210.561405,
                19579771852596.348
            ]
        }),
        new BreedingInfiniteTerritoryBase(7, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("poopSmall"),
                    "health": 2000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("poopSmall"),
                    "health": 2000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("poopSmall"),
                    "health": 2000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("poopSmall"),
                    "health": 2000,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                2674.441910173478,
                23346698.55474655,
                34363944888.17596,
                32482552477808.566
            ]
        }),
        new BreedingInfiniteTerritoryBase(8, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("mushG"),
                    "health": 800,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("mushR"),
                    "health": 100,
                    "colour": 0,
                    "size": 300
                },
                {
                    "id": new GameText("mushW"),
                    "health": 25,
                    "colour": 0,
                    "size": 400
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                2678.116679933938,
                21601445.672586247,
                31351236071.524075,
                29472792475053.055
            ]
        }),
        new BreedingInfiniteTerritoryBase(9, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("ghost"),
                    "health": 900,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("ghost"),
                    "health": 210,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("ghost"),
                    "health": 25,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("moonman"),
                    "health": 1000,
                    "colour": 0,
                    "size": 400
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                4251.3201506353325,
                31759035.593030542,
                45465150197.54205,
                42510864064567.55
            ]
        }),
        new BreedingInfiniteTerritoryBase(10, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("jarSand"),
                    "health": 50,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                919.9277626689216,
                6381853.035921215,
                9014416034.88871,
                8383937003314.196
            ]
        }),
        new BreedingInfiniteTerritoryBase(11, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("mimicA"),
                    "health": 500,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                1841.213352293812,
                11895247.72056243,
                16583601387.908182,
                15343061665655.088
            ]
        }),
        new BreedingInfiniteTerritoryBase(12, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("jarSand"),
                    "health": 700,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                2582.508863094204,
                15582522.085714802,
                21448062636.864845,
                19741354725766.43
            ]
        }),
        new BreedingInfiniteTerritoryBase(13, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("jarSand"),
                    "health": 800,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("mimicA"),
                    "health": 800,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                3565.752083141685,
                20151972.918854203,
                27392948010.01837,
                25085084997647.797
            ]
        }),
        new BreedingInfiniteTerritoryBase(14, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("crabcake"),
                    "health": 900,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                2208.366266107268,
                11722650.793452712,
                15741262841.006947,
                14342862018912.379
            ]
        }),
        new BreedingInfiniteTerritoryBase(15, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("coconut"),
                    "health": 50,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                3272.234261611214,
                16359362.07822051,
                21706521161.726093,
                19680529305804.703
            ]
        }),
        new BreedingInfiniteTerritoryBase(16, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("sandcastle"),
                    "health": 500,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                4699.771475320616,
                22186990.155178282,
                29096855156.93128,
                26252646975766.63
            ]
        }),
        new BreedingInfiniteTerritoryBase(17, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("pincermin"),
                    "health": 7000,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                4944.979401798397,
                22098739.132169083,
                28651602200.03096,
                25726814837756.066
            ]
        }),
        new BreedingInfiniteTerritoryBase(18, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("potato"),
                    "health": 800,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                5044.56579252906,
                21391307.34925841,
                27425774019.24194,
                24509531468552.383
            ]
        }),
        new BreedingInfiniteTerritoryBase(19, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("babaHour"),
                    "health": 900,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                8622.940720221299,
                34774106.22098324,
                44098180538.42457,
                39225107380984.83
            ]
        }),
        new BreedingInfiniteTerritoryBase(20, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("moonman"),
                    "health": 50,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                7910.049219054356,
                34710823.54141734,
                49721677932.42334,
                50264073468054.74
            ]
        }),
        new BreedingInfiniteTerritoryBase(21, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("sandgiant"),
                    "health": 500,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                15418.64217666853,
                64612781.70068883,
                91588032280.60211,
                92166467996267.39
            ]
        }),
        new BreedingInfiniteTerritoryBase(22, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("rocky"),
                    "health": 700,
                    "colour": 100,
                    "size": 300
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                11713.804027866292,
                46966003.73167954,
                65892641576.219444,
                66011573909876.36
            ]
        }),
        new BreedingInfiniteTerritoryBase(23, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("snailZ"),
                    "health": 800,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                14208.360759936479,
                54603955.442978874,
                75840493042.85002,
                75641368077855.88
            ]
        }),
        new BreedingInfiniteTerritoryBase(24, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("babaMummy"),
                    "health": 900,
                    "colour": 0,
                    "size": 300
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                27518.894496568944,
                101541486.43905574,
                139647206000.1224,
                138672746837497.36
            ]
        }),
        new BreedingInfiniteTerritoryBase(25, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("snailZ"),
                    "health": 50,
                    "colour": 150,
                    "size": 300
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                37403.799932809416,
                132726568.45826282,
                180777177121.8906,
                178742645077005.53
            ]
        }),
        new BreedingInfiniteTerritoryBase(26, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("sheep"),
                    "health": 500,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                25060.069560150558,
                85647151.27008094,
                115552255158.15706,
                113766211423282.08
            ]
        }),
        new BreedingInfiniteTerritoryBase(27, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("flake"),
                    "health": 7000,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                30169.44505525128,
                99451064.67543091,
                132933683240.26463,
                130329969257216.64
            ]
        }),
        new BreedingInfiniteTerritoryBase(28, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("stache"),
                    "health": 800,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                43512.738290863395,
                138534919.462769,
                183494452813.87106,
                179155524219877.75
            ]
        }),
        new BreedingInfiniteTerritoryBase(29, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("flake"),
                    "health": 900,
                    "colour": 0,
                    "size": 300
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                60918.387909607336,
                187564082.65306693,
                246222180234.6766,
                239417346779012.5
            ]
        }),
        new BreedingInfiniteTerritoryBase(30, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("bloque"),
                    "health": 50,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                62565.741340538494,
                186519598.34591243,
                242710934088.64038,
                235050771303487.75
            ]
        }),
        new BreedingInfiniteTerritoryBase(31, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("bloque"),
                    "health": 500,
                    "colour": 0,
                    "size": 300
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                62383.61793966906,
                180279173.79039952,
                232578348228.9973,
                224340562939470.53
            ]
        }),
        new BreedingInfiniteTerritoryBase(32, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("stache"),
                    "health": 700,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                104357.24518289465,
                292657313.02177584,
                374378954938.17896,
                359697979924288.7
            ]
        }),
        new BreedingInfiniteTerritoryBase(33, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("mamoth"),
                    "health": 800,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                88951.69307906905,
                242327776.29086456,
                307433441980.4597,
                294230152362675.5
            ]
        }),
        new BreedingInfiniteTerritoryBase(34, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("snowball"),
                    "health": 900,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                169626.88696375728,
                449348839.3999162,
                565448527632.796,
                539088035132179.94
            ]
        }),
        new BreedingInfiniteTerritoryBase(35, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("mamoth"),
                    "health": 50,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                126205.9215092904,
                325398183.2220136,
                406209435455.1476,
                385804975458708.25
            ]
        }),
        new BreedingInfiniteTerritoryBase(36, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("glass"),
                    "health": 500,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                150069.1996818882,
                376929396.8862776,
                466855503095.6471,
                441745134107689.8
            ]
        }),
        new BreedingInfiniteTerritoryBase(37, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("penguin"),
                    "health": 7000,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                285201.0756668191,
                698426279.486729,
                858402807185.3246,
                809229666619502.8
            ]
        }),
        new BreedingInfiniteTerritoryBase(38, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("snowball"),
                    "health": 800,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                380706.9535028904,
                909728051.9907491,
                1109657918582.874,
                1042271094620800.6
            ]
        }),
        new BreedingInfiniteTerritoryBase(39, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("thermostat"),
                    "health": 900,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                250709.93966688498,
                585029323.3964258,
                708303645439.4219,
                662889507600595.4
            ]
        }),
        new BreedingInfiniteTerritoryBase(40, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("snakeB"),
                    "health": 50,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                330023.8493969292,
                858966580.8861966,
                1178309398443.4746,
                1254154411700273.2
            ]
        }),
        new BreedingInfiniteTerritoryBase(41, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("speaker"),
                    "health": 500,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                469799.0423399189,
                1195778645.7056415,
                1628577480578.3884,
                1727298971189728.8
            ]
        }),
        new BreedingInfiniteTerritoryBase(42, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("eye"),
                    "health": 700,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                649621.41178169,
                1618068794.2663167,
                2188175638655.924,
                2312740224387172.5
            ]
        }),
        new BreedingInfiniteTerritoryBase(43, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("eye"),
                    "health": 800,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                659394.9165766403,
                1608264994.6323628,
                2159842244330.7944,
                2274940989814474.5
            ]
        }),
        new BreedingInfiniteTerritoryBase(44, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("ram"),
                    "health": 900,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                650191.1031175933,
                1553794712.071294,
                2072467109917.2375,
                2175488086569802.5
            ]
        }),
        new BreedingInfiniteTerritoryBase(45, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("sheep"),
                    "health": 50,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                1076226.2680395097,
                2521451375.87893,
                3340590904152.02,
                3494866053852980.5
            ]
        }),
        new BreedingInfiniteTerritoryBase(46, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("skele2"),
                    "health": 500,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                908197.86500957,
                2087203848.2330563,
                2747034664313.912,
                2864352614658514.5
            ]
        }),
        new BreedingInfiniteTerritoryBase(47, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("skele"),
                    "health": 7000,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                1715487.9285223968,
                3869387475.8014283,
                5059583675268.392,
                5258342263676522
            ]
        }),
        new BreedingInfiniteTerritoryBase(48, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("skele2"),
                    "health": 800,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                1264877.4577310372,
                2801536693.736419,
                3639885640252.7847,
                3770594898501607
            ]
        }),
        new BreedingInfiniteTerritoryBase(49, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("Crystal2"),
                    "health": 900,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0,
            "hpByCycle": [
                1491191.7538961528,
                3244805619.6926775,
                4189319146244.0605,
                4325832637812692
            ]
        })    
]
}
