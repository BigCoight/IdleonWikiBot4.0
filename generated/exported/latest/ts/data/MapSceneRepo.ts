import { GameText } from '../model/gameText';
import { MapSceneModel } from '../model/mapSceneModel';
import { MapTransitionModel } from '../model/mapTransitionModel';

export class MapSceneBase { constructor(public index: number, public data: MapSceneModel) { } }



export const initMapSceneRepo = () => {
    return [    
        new MapSceneBase(0, <MapSceneModel>{
            "mapIndex": 0,
            "mainNpc": "Scripticus",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 5,
                    "scene": new GameText("MininggA")
                },
                {
                    "toMap": 6,
                    "scene": new GameText("zDesertaTown")
                },
                {
                    "toMap": 7,
                    "scene": new GameText("GrasslandsA")
                }
            ],
            "npcNodes": [
                9,
                10,
                16,
                13,
                15,
                14,
                17,
                18
            ]
        }),
        new MapSceneBase(1, <MapSceneModel>{
            "mapIndex": 1,
            "mainNpc": "Woodsman",
            "afkTargetSide": "OakTree",
            "transitions": [
                {
                    "toMap": 8,
                    "scene": new GameText("GrasslandaTown")
                },
                {
                    "toMap": 9,
                    "scene": new GameText("GrasslandsB")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(2, <MapSceneModel>{
            "mapIndex": 2,
            "mainNpc": "Picnic_Stowaway",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 9,
                    "scene": new GameText("GrasslandsA")
                },
                {
                    "toMap": 10,
                    "scene": new GameText("GrasslandsC")
                },
                {
                    "toMap": 15,
                    "scene": new GameText("GrasslandsE")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(3, <MapSceneModel>{
            "mapIndex": 3,
            "mainNpc": "",
            "afkTargetSide": "Ore2",
            "transitions": [
                {
                    "toMap": 13,
                    "scene": new GameText("MininggF")
                },
                {
                    "toMap": 14,
                    "scene": new GameText("Miningz2")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(4, <MapSceneModel>{
            "mapIndex": 4,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": undefined,
                    "scene": new GameText("GrasslandaTown")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(5, <MapSceneModel>{
            "mapIndex": 5,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": undefined,
                    "scene": new GameText("GrasslandaTown")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(6, <MapSceneModel>{
            "mapIndex": 6,
            "mainNpc": "Glumlee",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 5,
                    "scene": new GameText("GrasslandaTown")
                },
                {
                    "toMap": 3,
                    "scene": new GameText("MininggB")
                }
            ],
            "npcNodes": [
                4
            ]
        }),
        new MapSceneBase(7, <MapSceneModel>{
            "mapIndex": 7,
            "mainNpc": "Krunk",
            "afkTargetSide": "Gold",
            "transitions": [
                {
                    "toMap": 18,
                    "scene": new GameText("MininggA")
                },
                {
                    "toMap": 19,
                    "scene": new GameText("MininggC")
                },
                {
                    "toMap": 20,
                    "scene": new GameText("GrasslandsH")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(8, <MapSceneModel>{
            "mapIndex": 8,
            "mainNpc": "",
            "afkTargetSide": "ToiletTree",
            "transitions": [
                {
                    "toMap": 8,
                    "scene": new GameText("GrasslandaTown")
                },
                {
                    "toMap": 9,
                    "scene": new GameText("SewerB")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(9, <MapSceneModel>{
            "mapIndex": 9,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 2,
                    "scene": new GameText("SewerB")
                },
                {
                    "toMap": 4,
                    "scene": new GameText("SewerD")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(10, <MapSceneModel>{
            "mapIndex": 10,
            "mainNpc": "",
            "afkTargetSide": "Dementia",
            "transitions": [
                {
                    "toMap": 6,
                    "scene": new GameText("MininggB")
                },
                {
                    "toMap": 7,
                    "scene": new GameText("MininggD")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(11, <MapSceneModel>{
            "mapIndex": 11,
            "mainNpc": "",
            "afkTargetSide": "Lustre",
            "transitions": [
                {
                    "toMap": 14,
                    "scene": new GameText("MininggC")
                },
                {
                    "toMap": 99,
                    "scene": new GameText("Miningg2")
                },
                {
                    "toMap": 16,
                    "scene": new GameText("MininggE")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(12, <MapSceneModel>{
            "mapIndex": 12,
            "mainNpc": "Keymaster",
            "afkTargetSide": "Dreadlo",
            "transitions": [
                {
                    "toMap": 13,
                    "scene": new GameText("MininggD")
                },
                {
                    "toMap": 14,
                    "scene": new GameText("MininggF")
                }
            ],
            "npcNodes": [
                2
            ]
        }),
        new MapSceneBase(13, <MapSceneModel>{
            "mapIndex": 13,
            "mainNpc": "Sprout",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 15,
                    "scene": new GameText("JungleA")
                },
                {
                    "toMap": 14,
                    "scene": new GameText("TreeInteriorB")
                },
                {
                    "toMap": 16,
                    "scene": new GameText("TreeInteriorD")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(14, <MapSceneModel>{
            "mapIndex": 14,
            "mainNpc": "Promotheus",
            "afkTargetSide": "BirchTree",
            "transitions": [
                {
                    "toMap": 8,
                    "scene": new GameText("GrasslandsB")
                },
                {
                    "toMap": 9,
                    "scene": new GameText("JungleA")
                },
                {
                    "toMap": 10,
                    "scene": new GameText("GrasslandsD")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(15, <MapSceneModel>{
            "mapIndex": 15,
            "mainNpc": "TP_Pete",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 10,
                    "scene": new GameText("SewerA")
                },
                {
                    "toMap": 11,
                    "scene": new GameText("SewerC")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(16, <MapSceneModel>{
            "mapIndex": 16,
            "mainNpc": "Stiltzcho",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 9,
                    "scene": new GameText("GrasslandsC")
                },
                {
                    "toMap": 10,
                    "scene": new GameText("JungleB")
                },
                {
                    "toMap": 11,
                    "scene": new GameText("TreeInteriorA")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(17, <MapSceneModel>{
            "mapIndex": 17,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 6,
                    "scene": new GameText("GrasslandsC")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(18, <MapSceneModel>{
            "mapIndex": 18,
            "mainNpc": "Dazey",
            "afkTargetSide": "StumpTree",
            "transitions": [
                {
                    "toMap": 13,
                    "scene": new GameText("TreeInteriorA")
                },
                {
                    "toMap": 14,
                    "scene": new GameText("TreeInteriorC")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(19, <MapSceneModel>{
            "mapIndex": 19,
            "mainNpc": "Funguy",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 6,
                    "scene": new GameText("JungleA")
                },
                {
                    "toMap": 7,
                    "scene": new GameText("JungleC")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(20, <MapSceneModel>{
            "mapIndex": 20,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 4,
                    "scene": new GameText("TutorialA")
                },
                {
                    "toMap": 2,
                    "scene": new GameText("TutorialB")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(21, <MapSceneModel>{
            "mapIndex": 21,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 4,
                    "scene": new GameText("TutorialA")
                },
                {
                    "toMap": 5,
                    "scene": new GameText("TutorialC")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(22, <MapSceneModel>{
            "mapIndex": 22,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 13,
                    "scene": new GameText("TreeInteriorA")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(23, <MapSceneModel>{
            "mapIndex": 23,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": undefined,
                    "scene": new GameText("JungleZ")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(24, <MapSceneModel>{
            "mapIndex": 24,
            "mainNpc": "Bushlyte",
            "afkTargetSide": "JungleTree",
            "transitions": [
                {
                    "toMap": 13,
                    "scene": new GameText("JungleB")
                },
                {
                    "toMap": 14,
                    "scene": new GameText("ForestA")
                },
                {
                    "toMap": 15,
                    "scene": new GameText("JungleGAME")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(25, <MapSceneModel>{
            "mapIndex": 25,
            "mainNpc": "Nothing",
            "afkTargetSide": "Ore4",
            "transitions": [
                {
                    "toMap": 13,
                    "scene": new GameText("Miningz1")
                },
                {
                    "toMap": 14,
                    "scene": new GameText("Miningz3")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(26, <MapSceneModel>{
            "mapIndex": 26,
            "mainNpc": "Forest_Soul",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 8,
                    "scene": new GameText("JungleC")
                },
                {
                    "toMap": 9,
                    "scene": new GameText("ForestB")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(27, <MapSceneModel>{
            "mapIndex": 27,
            "mainNpc": "Tiki_Chief",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 9,
                    "scene": new GameText("ForestA")
                },
                {
                    "toMap": 16,
                    "scene": new GameText("JungleGAME")
                },
                {
                    "toMap": 11,
                    "scene": new GameText("ForestC")
                }
            ],
            "npcNodes": [
                12,
                13,
                16
            ]
        }),
        new MapSceneBase(28, <MapSceneModel>{
            "mapIndex": 28,
            "mainNpc": "Papua_Piggea",
            "afkTargetSide": "ForestTree",
            "transitions": [
                {
                    "toMap": 5,
                    "scene": new GameText("ForestB")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(29, <MapSceneModel>{
            "mapIndex": 29,
            "mainNpc": "Tiki_Chief",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 7,
                    "scene": new GameText("ForestB")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(30, <MapSceneModel>{
            "mapIndex": 30,
            "mainNpc": "Root_Soul",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 7,
                    "scene": new GameText("TreeInteriorA")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(31, <MapSceneModel>{
            "mapIndex": 31,
            "mainNpc": "Telescope",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 7,
                    "scene": new GameText("TreeInteriorB")
                }
            ],
            "npcNodes": [
                8
            ]
        }),
        new MapSceneBase(32, <MapSceneModel>{
            "mapIndex": 32,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 13,
                    "scene": new GameText("MininggE")
                },
                {
                    "toMap": 14,
                    "scene": new GameText("Miningz1")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(33, <MapSceneModel>{
            "mapIndex": 33,
            "mainNpc": "",
            "afkTargetSide": "Ore6",
            "transitions": [
                {
                    "toMap": 17,
                    "scene": new GameText("Miningz2")
                },
                {
                    "toMap": 18,
                    "scene": new GameText("Miningz4")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(34, <MapSceneModel>{
            "mapIndex": 34,
            "mainNpc": "",
            "afkTargetSide": "Ore8",
            "transitions": [
                {
                    "toMap": 17,
                    "scene": new GameText("Miningz3")
                },
                {
                    "toMap": 18,
                    "scene": new GameText("Miningz5")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(35, <MapSceneModel>{
            "mapIndex": 35,
            "mainNpc": "",
            "afkTargetSide": "Ore10",
            "transitions": [
                {
                    "toMap": 19,
                    "scene": new GameText("Miningz4")
                },
                {
                    "toMap": 20,
                    "scene": new GameText("Miningz6")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(36, <MapSceneModel>{
            "mapIndex": 36,
            "mainNpc": "Toadstall",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 5,
                    "scene": new GameText("GrasslandsB")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(37, <MapSceneModel>{
            "mapIndex": 37,
            "mainNpc": "Nothing",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 12,
                    "scene": new GameText("PREVIOUSMAP")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(38, <MapSceneModel>{
            "mapIndex": 38,
            "mainNpc": "Meel",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 2,
                    "scene": new GameText("SewerC")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(39, <MapSceneModel>{
            "mapIndex": 39,
            "mainNpc": "Toadstall",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 2,
                    "scene": new GameText("GrasslandsB")
                }
            ],
            "npcNodes": [
                4
            ]
        }),
        new MapSceneBase(40, <MapSceneModel>{
            "mapIndex": 40,
            "mainNpc": "Toadstall",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(41, <MapSceneModel>{
            "mapIndex": 41,
            "mainNpc": "Pet_Dog",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(42, <MapSceneModel>{
            "mapIndex": 42,
            "mainNpc": "",
            "afkTargetSide": "Z",
            "transitions": [
                {
                    "toMap": 4,
                    "scene": new GameText("GrasslandsD")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(43, <MapSceneModel>{
            "mapIndex": 43,
            "mainNpc": "",
            "afkTargetSide": "Z",
            "transitions": [
                {
                    "toMap": 2,
                    "scene": new GameText("PREVIOUSMAP")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(44, <MapSceneModel>{
            "mapIndex": 44,
            "mainNpc": "Z",
            "afkTargetSide": "Ore12",
            "transitions": [
                {
                    "toMap": 15,
                    "scene": new GameText("Miningz5")
                },
                {
                    "toMap": 16,
                    "scene": new GameText("Miningz7")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(45, <MapSceneModel>{
            "mapIndex": 45,
            "mainNpc": "Z",
            "afkTargetSide": "Ore14",
            "transitions": [
                {
                    "toMap": 13,
                    "scene": new GameText("Miningz6")
                },
                {
                    "toMap": 14,
                    "scene": new GameText("Miningz7")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(46, <MapSceneModel>{
            "mapIndex": 46,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(47, <MapSceneModel>{
            "mapIndex": 47,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(48, <MapSceneModel>{
            "mapIndex": 48,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(49, <MapSceneModel>{
            "mapIndex": 49,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(50, <MapSceneModel>{
            "mapIndex": 50,
            "mainNpc": "Cowbo_Jones",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 4,
                    "scene": new GameText("zFishingA")
                },
                {
                    "toMap": 5,
                    "scene": new GameText("ySnowaTown")
                },
                {
                    "toMap": 6,
                    "scene": new GameText("zDesertCalmA")
                },
                {
                    "toMap": 15,
                    "scene": new GameText("GrasslandaTown")
                }
            ],
            "npcNodes": [
                7,
                8,
                9,
                10,
                12,
                13,
                14
            ]
        }),
        new MapSceneBase(51, <MapSceneModel>{
            "mapIndex": 51,
            "mainNpc": "",
            "afkTargetSide": "Bug1",
            "transitions": [
                {
                    "toMap": 6,
                    "scene": new GameText("zDesertaTown")
                },
                {
                    "toMap": 7,
                    "scene": new GameText("zDesertCalmB")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(52, <MapSceneModel>{
            "mapIndex": 52,
            "mainNpc": "Centurion",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 8,
                    "scene": new GameText("zDesertCalmA")
                },
                {
                    "toMap": 9,
                    "scene": new GameText("zDesertCalmC")
                },
                {
                    "toMap": 10,
                    "scene": new GameText("zDesertCavernA")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(53, <MapSceneModel>{
            "mapIndex": 53,
            "mainNpc": "Speccius",
            "afkTargetSide": "PalmTree",
            "transitions": [
                {
                    "toMap": 8,
                    "scene": new GameText("zDesertCalmB")
                },
                {
                    "toMap": 9,
                    "scene": new GameText("zDesertMildA")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(54, <MapSceneModel>{
            "mapIndex": 54,
            "mainNpc": "Whattso",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 6,
                    "scene": new GameText("zDesertaTown")
                },
                {
                    "toMap": 7,
                    "scene": new GameText("zFishingB")
                }
            ],
            "npcNodes": [
                8
            ]
        }),
        new MapSceneBase(55, <MapSceneModel>{
            "mapIndex": 55,
            "mainNpc": "Fishpaste97",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 9,
                    "scene": new GameText("zFishingA")
                },
                {
                    "toMap": 10,
                    "scene": new GameText("zFishingC")
                }
            ],
            "npcNodes": [
                11
            ]
        }),
        new MapSceneBase(56, <MapSceneModel>{
            "mapIndex": 56,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 9,
                    "scene": new GameText("zFishingA")
                },
                {
                    "toMap": 10,
                    "scene": new GameText("zFishingC")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(57, <MapSceneModel>{
            "mapIndex": 57,
            "mainNpc": "XxX_Cattleprod_XxX",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 5,
                    "scene": new GameText("zDesertCalmC")
                },
                {
                    "toMap": 6,
                    "scene": new GameText("zDesertMildB")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(58, <MapSceneModel>{
            "mapIndex": 58,
            "mainNpc": "Goldric",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 4,
                    "scene": new GameText("zDesertMildA")
                },
                {
                    "toMap": 5,
                    "scene": new GameText("zDesertMildC")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(59, <MapSceneModel>{
            "mapIndex": 59,
            "mainNpc": "",
            "afkTargetSide": "Bug3",
            "transitions": [
                {
                    "toMap": 12,
                    "scene": new GameText("zDesertMildB")
                },
                {
                    "toMap": 13,
                    "scene": new GameText("zDesertMildD")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(60, <MapSceneModel>{
            "mapIndex": 60,
            "mainNpc": "Carpetiem",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 5,
                    "scene": new GameText("zDesertMildC")
                },
                {
                    "toMap": 6,
                    "scene": new GameText("zDesertNightA")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(61, <MapSceneModel>{
            "mapIndex": 61,
            "mainNpc": "Omar_Da_Ogar",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 1,
                    "scene": new GameText("zFishingB")
                }
            ],
            "npcNodes": [
                11
            ]
        }),
        new MapSceneBase(62, <MapSceneModel>{
            "mapIndex": 62,
            "mainNpc": "steak",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 9,
                    "scene": new GameText("zDesertMildD")
                },
                {
                    "toMap": 10,
                    "scene": new GameText("zDesertNightB")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(63, <MapSceneModel>{
            "mapIndex": 63,
            "mainNpc": "Dune_Soul",
            "afkTargetSide": "Bug4",
            "transitions": [
                {
                    "toMap": 9,
                    "scene": new GameText("zDesertNightA")
                },
                {
                    "toMap": 10,
                    "scene": new GameText("zDesertNightC")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(64, <MapSceneModel>{
            "mapIndex": 64,
            "mainNpc": "Wellington",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 9,
                    "scene": new GameText("zDesertNightB")
                },
                {
                    "toMap": 10,
                    "scene": new GameText("zDesertNightD")
                },
                {
                    "toMap": 11,
                    "scene": new GameText("zDesertMummy")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(65, <MapSceneModel>{
            "mapIndex": 65,
            "mainNpc": "Djonnut",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 5,
                    "scene": new GameText("zDesertNightC")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(66, <MapSceneModel>{
            "mapIndex": 66,
            "mainNpc": "snailZ",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 16,
                    "scene": new GameText("zDesertNightD")
                }
            ],
            "npcNodes": [
                6
            ]
        }),
        new MapSceneBase(67, <MapSceneModel>{
            "mapIndex": 67,
            "mainNpc": "Bandit_Bob",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 5,
                    "scene": new GameText("zDesertCalmB")
                },
                {
                    "toMap": 6,
                    "scene": new GameText("zDesertCavernB")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(68, <MapSceneModel>{
            "mapIndex": 68,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 6,
                    "scene": new GameText("zDesertCalmB")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(69, <MapSceneModel>{
            "mapIndex": 69,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 2,
                    "scene": new GameText("zDesertNightC")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(70, <MapSceneModel>{
            "mapIndex": 70,
            "mainNpc": "Gangster_Gus",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 5,
                    "scene": new GameText("zDesertCavernA")
                }
            ],
            "npcNodes": [
                7
            ]
        }),
        new MapSceneBase(71, <MapSceneModel>{
            "mapIndex": 71,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 99,
                    "scene": new GameText("zDesertCavernA")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(72, <MapSceneModel>{
            "mapIndex": 72,
            "mainNpc": "",
            "afkTargetSide": "FishBig",
            "transitions": [
                {
                    "toMap": 99,
                    "scene": new GameText("zFishingD")
                }
            ],
            "npcNodes": [
                1
            ]
        }),
        new MapSceneBase(73, <MapSceneModel>{
            "mapIndex": 73,
            "mainNpc": "",
            "afkTargetSide": "Z",
            "transitions": [
                {
                    "toMap": 2,
                    "scene": new GameText("zDesertCalmC")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(74, <MapSceneModel>{
            "mapIndex": 74,
            "mainNpc": "",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(75, <MapSceneModel>{
            "mapIndex": 75,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(76, <MapSceneModel>{
            "mapIndex": 76,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(77, <MapSceneModel>{
            "mapIndex": 77,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(78, <MapSceneModel>{
            "mapIndex": 78,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(79, <MapSceneModel>{
            "mapIndex": 79,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(80, <MapSceneModel>{
            "mapIndex": 80,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(81, <MapSceneModel>{
            "mapIndex": 81,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(82, <MapSceneModel>{
            "mapIndex": 82,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(83, <MapSceneModel>{
            "mapIndex": 83,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(84, <MapSceneModel>{
            "mapIndex": 84,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(85, <MapSceneModel>{
            "mapIndex": 85,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(86, <MapSceneModel>{
            "mapIndex": 86,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(87, <MapSceneModel>{
            "mapIndex": 87,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(88, <MapSceneModel>{
            "mapIndex": 88,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(89, <MapSceneModel>{
            "mapIndex": 89,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(90, <MapSceneModel>{
            "mapIndex": 90,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(91, <MapSceneModel>{
            "mapIndex": 91,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(92, <MapSceneModel>{
            "mapIndex": 92,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(93, <MapSceneModel>{
            "mapIndex": 93,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(94, <MapSceneModel>{
            "mapIndex": 94,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(95, <MapSceneModel>{
            "mapIndex": 95,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(96, <MapSceneModel>{
            "mapIndex": 96,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(97, <MapSceneModel>{
            "mapIndex": 97,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(98, <MapSceneModel>{
            "mapIndex": 98,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(99, <MapSceneModel>{
            "mapIndex": 99,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(100, <MapSceneModel>{
            "mapIndex": 100,
            "mainNpc": "Hoggindaz",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 7,
                    "scene": new GameText("ySnowA1")
                },
                {
                    "toMap": 9,
                    "scene": new GameText("xSpaceaaTown")
                },
                {
                    "toMap": 8,
                    "scene": new GameText("ySnowZ1")
                },
                {
                    "toMap": 10,
                    "scene": new GameText("zDesertaTown")
                },
                {
                    "toMap": 21,
                    "scene": new GameText("ySnowA4")
                }
            ],
            "npcNodes": [
                11,
                12,
                13,
                14,
                15,
                16,
                17,
                18,
                19,
                20,
                21,
                22,
                23
            ]
        }),
        new MapSceneBase(101, <MapSceneModel>{
            "mapIndex": 101,
            "mainNpc": "",
            "afkTargetSide": "SaharanFoal",
            "transitions": [
                {
                    "toMap": 8,
                    "scene": new GameText("ySnowaTown")
                },
                {
                    "toMap": 9,
                    "scene": new GameText("ySnowA2")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(102, <MapSceneModel>{
            "mapIndex": 102,
            "mainNpc": "Lord_of_the_Hunt",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 3,
                    "scene": new GameText("ySnowaTown")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(103, <MapSceneModel>{
            "mapIndex": 103,
            "mainNpc": "Lonely_Hunter",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 7,
                    "scene": new GameText("ySnowA1")
                },
                {
                    "toMap": 8,
                    "scene": new GameText("ySnowA3")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(104, <MapSceneModel>{
            "mapIndex": 104,
            "mainNpc": "Snouts",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 9,
                    "scene": new GameText("ySnowA2")
                },
                {
                    "toMap": 10,
                    "scene": new GameText("ySnowB1")
                },
                {
                    "toMap": 11,
                    "scene": new GameText("ySnowD1")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(105, <MapSceneModel>{
            "mapIndex": 105,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 8,
                    "scene": new GameText("ySnowA3")
                },
                {
                    "toMap": 9,
                    "scene": new GameText("ySnowB2")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(106, <MapSceneModel>{
            "mapIndex": 106,
            "mainNpc": "Shuvelle",
            "afkTargetSide": "Bug5",
            "transitions": [
                {
                    "toMap": 8,
                    "scene": new GameText("ySnowB1")
                },
                {
                    "toMap": 9,
                    "scene": new GameText("ySnowB3")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(107, <MapSceneModel>{
            "mapIndex": 107,
            "mainNpc": "Frigid_Soul",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 6,
                    "scene": new GameText("ySnowB2")
                },
                {
                    "toMap": 7,
                    "scene": new GameText("ySnowB4")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(108, <MapSceneModel>{
            "mapIndex": 108,
            "mainNpc": "Yondergreen",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 9,
                    "scene": new GameText("ySnowB3")
                },
                {
                    "toMap": 10,
                    "scene": new GameText("ySnowB5")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(109, <MapSceneModel>{
            "mapIndex": 109,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 10,
                    "scene": new GameText("ySnowB4")
                },
                {
                    "toMap": 11,
                    "scene": new GameText("ySnowC1")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(110, <MapSceneModel>{
            "mapIndex": 110,
            "mainNpc": "",
            "afkTargetSide": "Tree7",
            "transitions": [
                {
                    "toMap": 10,
                    "scene": new GameText("ySnowB5")
                },
                {
                    "toMap": 11,
                    "scene": new GameText("ySnowC2")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(111, <MapSceneModel>{
            "mapIndex": 111,
            "mainNpc": "Crystalswine",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 9,
                    "scene": new GameText("ySnowC1")
                },
                {
                    "toMap": 10,
                    "scene": new GameText("ySnowC3")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(112, <MapSceneModel>{
            "mapIndex": 112,
            "mainNpc": "Bill_Brr",
            "afkTargetSide": "Bug6",
            "transitions": [
                {
                    "toMap": 8,
                    "scene": new GameText("ySnowC2")
                },
                {
                    "toMap": 9,
                    "scene": new GameText("ySnowC4")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(113, <MapSceneModel>{
            "mapIndex": 113,
            "mainNpc": "Bellows",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 10,
                    "scene": new GameText("ySnowC3")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(114, <MapSceneModel>{
            "mapIndex": 114,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 5,
                    "scene": new GameText("ySnowC4")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(115, <MapSceneModel>{
            "mapIndex": 115,
            "mainNpc": "flake",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 6,
                    "scene": new GameText("ySnowA2")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(116, <MapSceneModel>{
            "mapIndex": 116,
            "mainNpc": "ram",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 6,
                    "scene": new GameText("ySnowA3")
                },
                {
                    "toMap": 7,
                    "scene": new GameText("ySnowD2")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(117, <MapSceneModel>{
            "mapIndex": 117,
            "mainNpc": "skele2",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 2,
                    "scene": new GameText("ySnowD1")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(118, <MapSceneModel>{
            "mapIndex": 118,
            "mainNpc": "Worldo",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 3,
                    "scene": new GameText("ySnowaTown")
                }
            ],
            "npcNodes": [
                4
            ]
        }),
        new MapSceneBase(119, <MapSceneModel>{
            "mapIndex": 119,
            "mainNpc": "Worldo",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 99,
                    "scene": new GameText("ySnowA4")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(120, <MapSceneModel>{
            "mapIndex": 120,
            "mainNpc": "",
            "afkTargetSide": "Z",
            "transitions": [
                {
                    "toMap": 3,
                    "scene": new GameText("ySnowD2")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(121, <MapSceneModel>{
            "mapIndex": 121,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(122, <MapSceneModel>{
            "mapIndex": 122,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(123, <MapSceneModel>{
            "mapIndex": 123,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(124, <MapSceneModel>{
            "mapIndex": 124,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(125, <MapSceneModel>{
            "mapIndex": 125,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(126, <MapSceneModel>{
            "mapIndex": 126,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(127, <MapSceneModel>{
            "mapIndex": 127,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(128, <MapSceneModel>{
            "mapIndex": 128,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(129, <MapSceneModel>{
            "mapIndex": 129,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(130, <MapSceneModel>{
            "mapIndex": 130,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(131, <MapSceneModel>{
            "mapIndex": 131,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(132, <MapSceneModel>{
            "mapIndex": 132,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(133, <MapSceneModel>{
            "mapIndex": 133,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(134, <MapSceneModel>{
            "mapIndex": 134,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(135, <MapSceneModel>{
            "mapIndex": 135,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(136, <MapSceneModel>{
            "mapIndex": 136,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(137, <MapSceneModel>{
            "mapIndex": 137,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(138, <MapSceneModel>{
            "mapIndex": 138,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(139, <MapSceneModel>{
            "mapIndex": 139,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(140, <MapSceneModel>{
            "mapIndex": 140,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(141, <MapSceneModel>{
            "mapIndex": 141,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(142, <MapSceneModel>{
            "mapIndex": 142,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(143, <MapSceneModel>{
            "mapIndex": 143,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(144, <MapSceneModel>{
            "mapIndex": 144,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(145, <MapSceneModel>{
            "mapIndex": 145,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(146, <MapSceneModel>{
            "mapIndex": 146,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(147, <MapSceneModel>{
            "mapIndex": 147,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(148, <MapSceneModel>{
            "mapIndex": 148,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(149, <MapSceneModel>{
            "mapIndex": 149,
            "mainNpc": "Z",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(150, <MapSceneModel>{
            "mapIndex": 150,
            "mainNpc": "Gobo",
            "afkTargetSide": "Laboratory",
            "transitions": [
                {
                    "toMap": 10,
                    "scene": new GameText("ySnowaTown")
                },
                {
                    "toMap": 12,
                    "scene": new GameText("wLavaaTown")
                },
                {
                    "toMap": 11,
                    "scene": new GameText("xSpaceA1")
                }
            ],
            "npcNodes": [
                13,
                14,
                15,
                16,
                18,
                19
            ]
        }),
        new MapSceneBase(151, <MapSceneModel>{
            "mapIndex": 151,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 6,
                    "scene": new GameText("xSpaceaaTown")
                },
                {
                    "toMap": 7,
                    "scene": new GameText("xSpaceA2")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(152, <MapSceneModel>{
            "mapIndex": 152,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 11,
                    "scene": new GameText("xSpaceA1")
                },
                {
                    "toMap": 12,
                    "scene": new GameText("xSpaceA3")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(153, <MapSceneModel>{
            "mapIndex": 153,
            "mainNpc": "Oinkin",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 4,
                    "scene": new GameText("xSpaceA2")
                },
                {
                    "toMap": 5,
                    "scene": new GameText("xSpaceA4")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(154, <MapSceneModel>{
            "mapIndex": 154,
            "mainNpc": "Eliteus",
            "afkTargetSide": "AlienTree",
            "transitions": [
                {
                    "toMap": 11,
                    "scene": new GameText("xSpaceA3")
                },
                {
                    "toMap": 12,
                    "scene": new GameText("xSpaceB1")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(155, <MapSceneModel>{
            "mapIndex": 155,
            "mainNpc": "Squish_Soul",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 15,
                    "scene": new GameText("xSpaceA4")
                },
                {
                    "toMap": 16,
                    "scene": new GameText("xSpaceB2")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(156, <MapSceneModel>{
            "mapIndex": 156,
            "mainNpc": "Royal_Worm",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 7,
                    "scene": new GameText("xSpaceB1")
                },
                {
                    "toMap": 8,
                    "scene": new GameText("xSpaceB3")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(157, <MapSceneModel>{
            "mapIndex": 157,
            "mainNpc": "Capital_P",
            "afkTargetSide": "Bug7",
            "transitions": [
                {
                    "toMap": 6,
                    "scene": new GameText("xSpaceB2")
                },
                {
                    "toMap": 7,
                    "scene": new GameText("xSpaceB4")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(158, <MapSceneModel>{
            "mapIndex": 158,
            "mainNpc": "Blobbo",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 7,
                    "scene": new GameText("xSpaceB3")
                },
                {
                    "toMap": 8,
                    "scene": new GameText("xSpaceB5")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(159, <MapSceneModel>{
            "mapIndex": 159,
            "mainNpc": "",
            "afkTargetSide": "Tree8",
            "transitions": [
                {
                    "toMap": 13,
                    "scene": new GameText("xSpaceB4")
                },
                {
                    "toMap": 14,
                    "scene": new GameText("xSpaceC1")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(160, <MapSceneModel>{
            "mapIndex": 160,
            "mainNpc": "w4c1",
            "afkTargetSide": "Bug8",
            "transitions": [
                {
                    "toMap": 6,
                    "scene": new GameText("xSpaceB5")
                },
                {
                    "toMap": 7,
                    "scene": new GameText("xSpaceC2")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(161, <MapSceneModel>{
            "mapIndex": 161,
            "mainNpc": "Rift_Ripper",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 11,
                    "scene": new GameText("xSpaceC1")
                },
                {
                    "toMap": 12,
                    "scene": new GameText("xSpaceC3")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(162, <MapSceneModel>{
            "mapIndex": 162,
            "mainNpc": "Monolith",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 10,
                    "scene": new GameText("xSpaceC2")
                },
                {
                    "toMap": 11,
                    "scene": new GameText("xSpaceC4")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(163, <MapSceneModel>{
            "mapIndex": 163,
            "mainNpc": "w4c4",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 8,
                    "scene": new GameText("xSpaceC3")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(164, <MapSceneModel>{
            "mapIndex": 164,
            "mainNpc": "mushP",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 2,
                    "scene": new GameText("xSpaceA2")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(165, <MapSceneModel>{
            "mapIndex": 165,
            "mainNpc": "w4c4",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 12,
                    "scene": new GameText("xSpaceC4")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(166, <MapSceneModel>{
            "mapIndex": 166,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 15,
                    "scene": new GameText("xSpaceC2")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(167, <MapSceneModel>{
            "mapIndex": 167,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(168, <MapSceneModel>{
            "mapIndex": 168,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": [
                4
            ]
        }),
        new MapSceneBase(169, <MapSceneModel>{
            "mapIndex": 169,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(170, <MapSceneModel>{
            "mapIndex": 170,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(171, <MapSceneModel>{
            "mapIndex": 171,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(172, <MapSceneModel>{
            "mapIndex": 172,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(173, <MapSceneModel>{
            "mapIndex": 173,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(174, <MapSceneModel>{
            "mapIndex": 174,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(175, <MapSceneModel>{
            "mapIndex": 175,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(176, <MapSceneModel>{
            "mapIndex": 176,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(177, <MapSceneModel>{
            "mapIndex": 177,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(178, <MapSceneModel>{
            "mapIndex": 178,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(179, <MapSceneModel>{
            "mapIndex": 179,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(180, <MapSceneModel>{
            "mapIndex": 180,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(181, <MapSceneModel>{
            "mapIndex": 181,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(182, <MapSceneModel>{
            "mapIndex": 182,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(183, <MapSceneModel>{
            "mapIndex": 183,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(184, <MapSceneModel>{
            "mapIndex": 184,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(185, <MapSceneModel>{
            "mapIndex": 185,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(186, <MapSceneModel>{
            "mapIndex": 186,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(187, <MapSceneModel>{
            "mapIndex": 187,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(188, <MapSceneModel>{
            "mapIndex": 188,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(189, <MapSceneModel>{
            "mapIndex": 189,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(190, <MapSceneModel>{
            "mapIndex": 190,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(191, <MapSceneModel>{
            "mapIndex": 191,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(192, <MapSceneModel>{
            "mapIndex": 192,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(193, <MapSceneModel>{
            "mapIndex": 193,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(194, <MapSceneModel>{
            "mapIndex": 194,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(195, <MapSceneModel>{
            "mapIndex": 195,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(196, <MapSceneModel>{
            "mapIndex": 196,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(197, <MapSceneModel>{
            "mapIndex": 197,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(198, <MapSceneModel>{
            "mapIndex": 198,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(199, <MapSceneModel>{
            "mapIndex": 199,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(200, <MapSceneModel>{
            "mapIndex": 200,
            "mainNpc": "Nothing",
            "afkTargetSide": "Divinity",
            "transitions": [
                {
                    "toMap": 12,
                    "scene": new GameText("xSpaceaaTown")
                },
                {
                    "toMap": 13,
                    "scene": new GameText("vSpiritaTown")
                },
                {
                    "toMap": 14,
                    "scene": new GameText("wLavaA1")
                }
            ],
            "npcNodes": [
                17,
                18,
                19,
                22,
                23
            ]
        }),
        new MapSceneBase(201, <MapSceneModel>{
            "mapIndex": 201,
            "mainNpc": "Slargon",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 5,
                    "scene": new GameText("wLavaaTown")
                },
                {
                    "toMap": 6,
                    "scene": new GameText("wLavaA2")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(202, <MapSceneModel>{
            "mapIndex": 202,
            "mainNpc": "w5a2",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 8,
                    "scene": new GameText("wLavaA1")
                },
                {
                    "toMap": 9,
                    "scene": new GameText("wLavaA3")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(203, <MapSceneModel>{
            "mapIndex": 203,
            "mainNpc": "w5a3",
            "afkTargetSide": "Tree9",
            "transitions": [
                {
                    "toMap": 9,
                    "scene": new GameText("wLavaA2")
                },
                {
                    "toMap": 10,
                    "scene": new GameText("wLavaA4")
                },
                {
                    "toMap": 12,
                    "scene": new GameText("wLavaAhole")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(204, <MapSceneModel>{
            "mapIndex": 204,
            "mainNpc": "Pirate_Porkchop",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 8,
                    "scene": new GameText("wLavaA3")
                },
                {
                    "toMap": 9,
                    "scene": new GameText("wLavaA5")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(205, <MapSceneModel>{
            "mapIndex": 205,
            "mainNpc": "w5a5",
            "afkTargetSide": "Bug9",
            "transitions": [
                {
                    "toMap": 16,
                    "scene": new GameText("wLavaA4")
                },
                {
                    "toMap": 17,
                    "scene": new GameText("wLavaB1")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(206, <MapSceneModel>{
            "mapIndex": 206,
            "mainNpc": "w5b1",
            "afkTargetSide": "Tree10",
            "transitions": [
                {
                    "toMap": 7,
                    "scene": new GameText("wLavaA5")
                },
                {
                    "toMap": 8,
                    "scene": new GameText("wLavaB2")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(207, <MapSceneModel>{
            "mapIndex": 207,
            "mainNpc": "w5b2",
            "afkTargetSide": "Bug10",
            "transitions": [
                {
                    "toMap": 11,
                    "scene": new GameText("wLavaB1")
                },
                {
                    "toMap": 12,
                    "scene": new GameText("wLavaB3")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(208, <MapSceneModel>{
            "mapIndex": 208,
            "mainNpc": "Oozie_Soul",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 4,
                    "scene": new GameText("wLavaB2")
                },
                {
                    "toMap": 5,
                    "scene": new GameText("wLavaB4")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(209, <MapSceneModel>{
            "mapIndex": 209,
            "mainNpc": "Poigu",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 6,
                    "scene": new GameText("wLavaB3")
                },
                {
                    "toMap": 7,
                    "scene": new GameText("wLavaB5")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(210, <MapSceneModel>{
            "mapIndex": 210,
            "mainNpc": "w5b5",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 9,
                    "scene": new GameText("wLavaB4")
                },
                {
                    "toMap": 10,
                    "scene": new GameText("wLavaB6")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(211, <MapSceneModel>{
            "mapIndex": 211,
            "mainNpc": "Tired_Mole",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 10,
                    "scene": new GameText("wLavaB5")
                },
                {
                    "toMap": 11,
                    "scene": new GameText("wLavaC1")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(212, <MapSceneModel>{
            "mapIndex": 212,
            "mainNpc": "w5c1",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 13,
                    "scene": new GameText("wLavaB6")
                },
                {
                    "toMap": 14,
                    "scene": new GameText("wLavaC2")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(213, <MapSceneModel>{
            "mapIndex": 213,
            "mainNpc": "w5c2",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 8,
                    "scene": new GameText("wLavaC1")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(214, <MapSceneModel>{
            "mapIndex": 214,
            "mainNpc": "w5a1",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 2,
                    "scene": new GameText("wLavaB6")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(215, <MapSceneModel>{
            "mapIndex": 215,
            "mainNpc": "w5b6",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 5,
                    "scene": new GameText("wLavaA2")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(216, <MapSceneModel>{
            "mapIndex": 216,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 5,
                    "scene": new GameText("wLavaA3")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(217, <MapSceneModel>{
            "mapIndex": 217,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(218, <MapSceneModel>{
            "mapIndex": 218,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(219, <MapSceneModel>{
            "mapIndex": 219,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(220, <MapSceneModel>{
            "mapIndex": 220,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(221, <MapSceneModel>{
            "mapIndex": 221,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(222, <MapSceneModel>{
            "mapIndex": 222,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(223, <MapSceneModel>{
            "mapIndex": 223,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(224, <MapSceneModel>{
            "mapIndex": 224,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(225, <MapSceneModel>{
            "mapIndex": 225,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(226, <MapSceneModel>{
            "mapIndex": 226,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(227, <MapSceneModel>{
            "mapIndex": 227,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(228, <MapSceneModel>{
            "mapIndex": 228,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(229, <MapSceneModel>{
            "mapIndex": 229,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(230, <MapSceneModel>{
            "mapIndex": 230,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(231, <MapSceneModel>{
            "mapIndex": 231,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(232, <MapSceneModel>{
            "mapIndex": 232,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(233, <MapSceneModel>{
            "mapIndex": 233,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(234, <MapSceneModel>{
            "mapIndex": 234,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(235, <MapSceneModel>{
            "mapIndex": 235,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(236, <MapSceneModel>{
            "mapIndex": 236,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(237, <MapSceneModel>{
            "mapIndex": 237,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(238, <MapSceneModel>{
            "mapIndex": 238,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(239, <MapSceneModel>{
            "mapIndex": 239,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(240, <MapSceneModel>{
            "mapIndex": 240,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(241, <MapSceneModel>{
            "mapIndex": 241,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(242, <MapSceneModel>{
            "mapIndex": 242,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(243, <MapSceneModel>{
            "mapIndex": 243,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(244, <MapSceneModel>{
            "mapIndex": 244,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(245, <MapSceneModel>{
            "mapIndex": 245,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(246, <MapSceneModel>{
            "mapIndex": 246,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(247, <MapSceneModel>{
            "mapIndex": 247,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(248, <MapSceneModel>{
            "mapIndex": 248,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(249, <MapSceneModel>{
            "mapIndex": 249,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(250, <MapSceneModel>{
            "mapIndex": 250,
            "mainNpc": "Nothing",
            "afkTargetSide": "Farming",
            "transitions": [
                {
                    "toMap": 12,
                    "scene": new GameText("wLavaaTown")
                },
                {
                    "toMap": 13,
                    "scene": new GameText("uAquaaTown")
                },
                {
                    "toMap": 14,
                    "scene": new GameText("vSpiritA1")
                }
            ],
            "npcNodes": [
                17,
                18,
                19,
                22,
                23
            ]
        }),
        new MapSceneBase(251, <MapSceneModel>{
            "mapIndex": 251,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 6,
                    "scene": new GameText("vSpiritaTown")
                },
                {
                    "toMap": 7,
                    "scene": new GameText("vSpiritA2")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(252, <MapSceneModel>{
            "mapIndex": 252,
            "mainNpc": "Hoov",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 7,
                    "scene": new GameText("vSpiritA1")
                },
                {
                    "toMap": 8,
                    "scene": new GameText("vSpiritA3")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(253, <MapSceneModel>{
            "mapIndex": 253,
            "mainNpc": "",
            "afkTargetSide": "Tree12",
            "transitions": [
                {
                    "toMap": 5,
                    "scene": new GameText("vSpiritA2")
                },
                {
                    "toMap": 6,
                    "scene": new GameText("vSpiritA4")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(254, <MapSceneModel>{
            "mapIndex": 254,
            "mainNpc": "Masterius",
            "afkTargetSide": "Bug12",
            "transitions": [
                {
                    "toMap": 7,
                    "scene": new GameText("vSpiritA3")
                },
                {
                    "toMap": 8,
                    "scene": new GameText("vSpiritA5")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(255, <MapSceneModel>{
            "mapIndex": 255,
            "mainNpc": "Woodlin_Elder",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 12,
                    "scene": new GameText("vSpiritA4")
                },
                {
                    "toMap": 13,
                    "scene": new GameText("vSpiritB1")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(256, <MapSceneModel>{
            "mapIndex": 256,
            "mainNpc": "Tribal_Shaman",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 7,
                    "scene": new GameText("vSpiritA5")
                },
                {
                    "toMap": 8,
                    "scene": new GameText("vSpiritB2")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(257, <MapSceneModel>{
            "mapIndex": 257,
            "mainNpc": "",
            "afkTargetSide": "Bug13",
            "transitions": [
                {
                    "toMap": 5,
                    "scene": new GameText("vSpiritB1")
                },
                {
                    "toMap": 6,
                    "scene": new GameText("vSpiritB3")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(258, <MapSceneModel>{
            "mapIndex": 258,
            "mainNpc": "Legumulyte",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 11,
                    "scene": new GameText("vSpiritB2")
                },
                {
                    "toMap": 12,
                    "scene": new GameText("vSpiritB4")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(259, <MapSceneModel>{
            "mapIndex": 259,
            "mainNpc": "Brezy_Soul",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 11,
                    "scene": new GameText("vSpiritB3")
                },
                {
                    "toMap": 12,
                    "scene": new GameText("vSpiritC1")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(260, <MapSceneModel>{
            "mapIndex": 260,
            "mainNpc": "Potti",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 15,
                    "scene": new GameText("vSpiritB4")
                },
                {
                    "toMap": 16,
                    "scene": new GameText("vSpiritC2")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(261, <MapSceneModel>{
            "mapIndex": 261,
            "mainNpc": "",
            "afkTargetSide": "Tree13",
            "transitions": [
                {
                    "toMap": 7,
                    "scene": new GameText("vSpiritC1")
                },
                {
                    "toMap": 8,
                    "scene": new GameText("vSpiritD1")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(262, <MapSceneModel>{
            "mapIndex": 262,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 21,
                    "scene": new GameText("vSpiritC2")
                },
                {
                    "toMap": 22,
                    "scene": new GameText("vSpiritD2")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(263, <MapSceneModel>{
            "mapIndex": 263,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 8,
                    "scene": new GameText("vSpiritD1")
                },
                {
                    "toMap": 9,
                    "scene": new GameText("vSpiritD3")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(264, <MapSceneModel>{
            "mapIndex": 264,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 7,
                    "scene": new GameText("vSpiritD2")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(265, <MapSceneModel>{
            "mapIndex": 265,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 4,
                    "scene": new GameText("vSpiritA2")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(266, <MapSceneModel>{
            "mapIndex": 266,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 5,
                    "scene": new GameText("vSpiritD3")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(267, <MapSceneModel>{
            "mapIndex": 267,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(268, <MapSceneModel>{
            "mapIndex": 268,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(269, <MapSceneModel>{
            "mapIndex": 269,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(270, <MapSceneModel>{
            "mapIndex": 270,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(271, <MapSceneModel>{
            "mapIndex": 271,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(272, <MapSceneModel>{
            "mapIndex": 272,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(273, <MapSceneModel>{
            "mapIndex": 273,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(274, <MapSceneModel>{
            "mapIndex": 274,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(275, <MapSceneModel>{
            "mapIndex": 275,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(276, <MapSceneModel>{
            "mapIndex": 276,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(277, <MapSceneModel>{
            "mapIndex": 277,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(278, <MapSceneModel>{
            "mapIndex": 278,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(279, <MapSceneModel>{
            "mapIndex": 279,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(280, <MapSceneModel>{
            "mapIndex": 280,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(281, <MapSceneModel>{
            "mapIndex": 281,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(282, <MapSceneModel>{
            "mapIndex": 282,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(283, <MapSceneModel>{
            "mapIndex": 283,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(284, <MapSceneModel>{
            "mapIndex": 284,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(285, <MapSceneModel>{
            "mapIndex": 285,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(286, <MapSceneModel>{
            "mapIndex": 286,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(287, <MapSceneModel>{
            "mapIndex": 287,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(288, <MapSceneModel>{
            "mapIndex": 288,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(289, <MapSceneModel>{
            "mapIndex": 289,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(290, <MapSceneModel>{
            "mapIndex": 290,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(291, <MapSceneModel>{
            "mapIndex": 291,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(292, <MapSceneModel>{
            "mapIndex": 292,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(293, <MapSceneModel>{
            "mapIndex": 293,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(294, <MapSceneModel>{
            "mapIndex": 294,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(295, <MapSceneModel>{
            "mapIndex": 295,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(296, <MapSceneModel>{
            "mapIndex": 296,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(297, <MapSceneModel>{
            "mapIndex": 297,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(298, <MapSceneModel>{
            "mapIndex": 298,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(299, <MapSceneModel>{
            "mapIndex": 299,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": []
        }),
        new MapSceneBase(300, <MapSceneModel>{
            "mapIndex": 300,
            "mainNpc": "Nothing",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 12,
                    "scene": new GameText("vSpiritaTown")
                },
                {
                    "toMap": 13,
                    "scene": new GameText("NEXTWORLD")
                },
                {
                    "toMap": 14,
                    "scene": new GameText("uAquaA1")
                }
            ],
            "npcNodes": [
                15,
                16,
                17,
                18,
                19,
                22,
                23
            ]
        }),
        new MapSceneBase(301, <MapSceneModel>{
            "mapIndex": 301,
            "mainNpc": "",
            "afkTargetSide": "Spelunking0",
            "transitions": [
                {
                    "toMap": 6,
                    "scene": new GameText("uAquaaTown")
                },
                {
                    "toMap": 7,
                    "scene": new GameText("uAquaA2")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(302, <MapSceneModel>{
            "mapIndex": 302,
            "mainNpc": "Zenelith",
            "afkTargetSide": "Tree14",
            "transitions": [
                {
                    "toMap": 15,
                    "scene": new GameText("uAquaA1")
                },
                {
                    "toMap": 16,
                    "scene": new GameText("uAquaA3")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(303, <MapSceneModel>{
            "mapIndex": 303,
            "mainNpc": "Snootie",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 6,
                    "scene": new GameText("uAquaA2")
                },
                {
                    "toMap": 8,
                    "scene": new GameText("uAquaA7")
                },
                {
                    "toMap": 7,
                    "scene": new GameText("uAquaA4")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(304, <MapSceneModel>{
            "mapIndex": 304,
            "mainNpc": "D._Coral",
            "afkTargetSide": "Spelunking1",
            "transitions": [
                {
                    "toMap": 7,
                    "scene": new GameText("uAquaA3")
                },
                {
                    "toMap": 8,
                    "scene": new GameText("uAquaA5")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(305, <MapSceneModel>{
            "mapIndex": 305,
            "mainNpc": "Coral_Kid",
            "afkTargetSide": "Prehistrium",
            "transitions": [
                {
                    "toMap": 27,
                    "scene": new GameText("uAquaA4")
                },
                {
                    "toMap": 28,
                    "scene": new GameText("uAquaB1")
                },
                {
                    "toMap": 29,
                    "scene": new GameText("uAquaA6")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(306, <MapSceneModel>{
            "mapIndex": 306,
            "mainNpc": "Musselini",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 3,
                    "scene": new GameText("uAquaA5")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(307, <MapSceneModel>{
            "mapIndex": 307,
            "mainNpc": "Sad_Urie",
            "afkTargetSide": "Bug15",
            "transitions": [
                {
                    "toMap": 11,
                    "scene": new GameText("uAquaA3")
                },
                {
                    "toMap": 12,
                    "scene": new GameText("uAquaA10")
                },
                {
                    "toMap": 13,
                    "scene": new GameText("uAquaA8")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(308, <MapSceneModel>{
            "mapIndex": 308,
            "mainNpc": "Deeps_Soul",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 20,
                    "scene": new GameText("uAquaA7")
                },
                {
                    "toMap": 21,
                    "scene": new GameText("uAquaA9")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(309, <MapSceneModel>{
            "mapIndex": 309,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 16,
                    "scene": new GameText("uAquaA8")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(310, <MapSceneModel>{
            "mapIndex": 310,
            "mainNpc": "",
            "afkTargetSide": "Spelunking2",
            "transitions": [
                {
                    "toMap": 8,
                    "scene": new GameText("uAquaA7")
                },
                {
                    "toMap": 9,
                    "scene": new GameText("uAquaA11")
                },
                {
                    "toMap": 10,
                    "scene": new GameText("uAquaA10")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(311, <MapSceneModel>{
            "mapIndex": 311,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 14,
                    "scene": new GameText("uAquaA10")
                },
                {
                    "toMap": 15,
                    "scene": new GameText("uAquaA12")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(312, <MapSceneModel>{
            "mapIndex": 312,
            "mainNpc": "Coralcave_Prince",
            "afkTargetSide": "Spelunking3",
            "transitions": [
                {
                    "toMap": 5,
                    "scene": new GameText("uAquaA11")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(313, <MapSceneModel>{
            "mapIndex": 313,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 8,
                    "scene": new GameText("uAquaA10")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(314, <MapSceneModel>{
            "mapIndex": 314,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 8,
                    "scene": new GameText("uAquaA2")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(315, <MapSceneModel>{
            "mapIndex": 315,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 14,
                    "scene": new GameText("uAquaA5")
                },
                {
                    "toMap": 15,
                    "scene": new GameText("uAquaB2")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(316, <MapSceneModel>{
            "mapIndex": 316,
            "mainNpc": "Minehead",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 8,
                    "scene": new GameText("uAquaB1")
                },
                {
                    "toMap": 9,
                    "scene": new GameText("uAquaB3")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(317, <MapSceneModel>{
            "mapIndex": 317,
            "mainNpc": "Glimbo",
            "afkTargetSide": "Spelunking4",
            "transitions": [
                {
                    "toMap": 11,
                    "scene": new GameText("uAquaB2")
                },
                {
                    "toMap": 12,
                    "scene": new GameText("uAquaB11")
                },
                {
                    "toMap": 13,
                    "scene": new GameText("uAquaB4")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(318, <MapSceneModel>{
            "mapIndex": 318,
            "mainNpc": "Sushi_Station",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 9,
                    "scene": new GameText("uAquaB3")
                },
                {
                    "toMap": 10,
                    "scene": new GameText("uAquaB5")
                }
            ],
            "npcNodes": [
                0
            ]
        }),
        new MapSceneBase(319, <MapSceneModel>{
            "mapIndex": 319,
            "mainNpc": "Jelly",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 11,
                    "scene": new GameText("uAquaB4")
                },
                {
                    "toMap": 12,
                    "scene": new GameText("uAquaB6")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(320, <MapSceneModel>{
            "mapIndex": 320,
            "mainNpc": "",
            "afkTargetSide": "Spelunking5",
            "transitions": [
                {
                    "toMap": 17,
                    "scene": new GameText("uAquaB5")
                },
                {
                    "toMap": 18,
                    "scene": new GameText("uAquaB7")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(321, <MapSceneModel>{
            "mapIndex": 321,
            "mainNpc": "The_Button",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 7,
                    "scene": new GameText("uAquaB6")
                },
                {
                    "toMap": 8,
                    "scene": new GameText("uAquaB8")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(322, <MapSceneModel>{
            "mapIndex": 322,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 9,
                    "scene": new GameText("uAquaB7")
                },
                {
                    "toMap": 10,
                    "scene": new GameText("uAquaB9")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(323, <MapSceneModel>{
            "mapIndex": 323,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 12,
                    "scene": new GameText("uAquaB8")
                },
                {
                    "toMap": 13,
                    "scene": new GameText("uAquaB10")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(324, <MapSceneModel>{
            "mapIndex": 324,
            "mainNpc": "",
            "afkTargetSide": "Spelunking6",
            "transitions": [
                {
                    "toMap": 8,
                    "scene": new GameText("uAquaB9")
                },
                {
                    "toMap": 9,
                    "scene": new GameText("uAquaB10")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(325, <MapSceneModel>{
            "mapIndex": 325,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 11,
                    "scene": new GameText("uAquaB3")
                },
                {
                    "toMap": 12,
                    "scene": new GameText("uAquaB12")
                }
            ],
            "npcNodes": []
        }),
        new MapSceneBase(326, <MapSceneModel>{
            "mapIndex": 326,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 6,
                    "scene": new GameText("uAquaB11")
                }
            ],
            "npcNodes": []
        })    
]
}
