import { GameText } from '../model/gameText';
import { MapModel } from '../model/mapModel';
import { MapTransitionModel } from '../model/mapTransitionModel';

export class MapBase { constructor(public id: string, public data: MapModel) { } }



export const initMapRepo = () => {
    return [    
        new MapBase("GrasslandaTown", <MapModel>{
            "id": 0,
            "internalName": "GrasslandaTown",
            "name": new GameText("Blunder Hills"),
            "world": "Blunder Hills",
            "enemy": "",
            "portalRequirements": [
                1,
                0
            ],
            "maxOnScreen": 0,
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
            ],
            "sideRooms": []
        }),
        new MapBase("GrasslandsA", <MapModel>{
            "id": 1,
            "internalName": "GrasslandsA",
            "name": new GameText("Spore Meadows"),
            "world": "Blunder Hills",
            "enemy": "mushG",
            "portalRequirements": [
                21
            ],
            "maxOnScreen": 15,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("GrasslandsB", <MapModel>{
            "id": 2,
            "internalName": "GrasslandsB",
            "name": new GameText("Froggy Fields"),
            "world": "Blunder Hills",
            "enemy": "frogG",
            "portalRequirements": [
                25
            ],
            "maxOnScreen": 34,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("Miningz1", <MapModel>{
            "id": 3,
            "internalName": "Miningz1",
            "name": new GameText("Firespark Gulch"),
            "world": "Blunder Hills",
            "enemy": "Ore1",
            "portalRequirements": [
                100,
                10
            ],
            "maxOnScreen": 34,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("PlayerSelect", <MapModel>{
            "id": 4,
            "internalName": "PlayerSelect",
            "name": new GameText("PlayerSelect"),
            "world": "Blunder Hills",
            "enemy": "",
            "portalRequirements": [
                150
            ],
            "maxOnScreen": 0,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": undefined,
                    "scene": new GameText("GrasslandaTown")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("MininggA", <MapModel>{
            "id": 6,
            "internalName": "MininggA",
            "name": new GameText("Tunnels Entrance"),
            "world": "Blunder Hills",
            "enemy": "Copper",
            "portalRequirements": [
                10
            ],
            "maxOnScreen": 11,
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
            ],
            "sideRooms": []
        }),
        new MapBase("MininggB", <MapModel>{
            "id": 7,
            "internalName": "MininggB",
            "name": new GameText("Freefall Caverns"),
            "world": "Blunder Hills",
            "enemy": "Iron",
            "portalRequirements": [
                25,
                81
            ],
            "maxOnScreen": 20,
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
            "npcNodes": [],
            "sideRooms": [
                new GameText("The Royal Castle")
            ]
        }),
        new MapBase("SewerA", <MapModel>{
            "id": 8,
            "internalName": "SewerA",
            "name": new GameText("Ploppy Sewers"),
            "world": "Blunder Hills",
            "enemy": "poopSmall",
            "portalRequirements": [
                20000
            ],
            "maxOnScreen": 28,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("SewerC", <MapModel>{
            "id": 9,
            "internalName": "SewerC",
            "name": new GameText("The Office"),
            "world": "Blunder Hills",
            "enemy": "poopSmall",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 7,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("MininggC", <MapModel>{
            "id": 10,
            "internalName": "MininggC",
            "name": new GameText("The Ol' Straightaway"),
            "world": "Blunder Hills",
            "enemy": "Plat",
            "portalRequirements": [
                40
            ],
            "maxOnScreen": 18,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("MininggD", <MapModel>{
            "id": 11,
            "internalName": "MininggD",
            "name": new GameText("Echoing Egress"),
            "world": "Blunder Hills",
            "enemy": "Void",
            "portalRequirements": [
                50,
                60
            ],
            "maxOnScreen": 29,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("MininggE", <MapModel>{
            "id": 12,
            "internalName": "MininggE",
            "name": new GameText("Slip Slidy Ledges"),
            "world": "Blunder Hills",
            "enemy": "Starfire",
            "portalRequirements": [
                60
            ],
            "maxOnScreen": 16,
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
            ],
            "sideRooms": []
        }),
        new MapBase("TreeInteriorA", <MapModel>{
            "id": 13,
            "internalName": "TreeInteriorA",
            "name": new GameText("The Base Of The Bark"),
            "world": "Blunder Hills",
            "enemy": "branch",
            "portalRequirements": [
                2500,
                50000
            ],
            "maxOnScreen": 25,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("GrasslandsC", <MapModel>{
            "id": 14,
            "internalName": "GrasslandsC",
            "name": new GameText("Valley Of The Beans"),
            "world": "Blunder Hills",
            "enemy": "beanG",
            "portalRequirements": [
                50,
                2000
            ],
            "maxOnScreen": 22,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("SewerB", <MapModel>{
            "id": 15,
            "internalName": "SewerB",
            "name": new GameText("Rats Nest"),
            "world": "Blunder Hills",
            "enemy": "ratB",
            "portalRequirements": [
                35000
            ],
            "maxOnScreen": 25,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("JungleA", <MapModel>{
            "id": 16,
            "internalName": "JungleA",
            "name": new GameText("Jungle Perimeter"),
            "world": "Blunder Hills",
            "enemy": "slimeG",
            "portalRequirements": [
                60,
                3000
            ],
            "maxOnScreen": 25,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("GrasslandsD", <MapModel>{
            "id": 17,
            "internalName": "GrasslandsD",
            "name": new GameText("Birch Enclave"),
            "world": "Blunder Hills",
            "enemy": "mushR",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 15,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 6,
                    "scene": new GameText("GrasslandsC")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("TreeInteriorB", <MapModel>{
            "id": 18,
            "internalName": "TreeInteriorB",
            "name": new GameText("Hollowed Trunk"),
            "world": "Blunder Hills",
            "enemy": "acorn",
            "portalRequirements": [
                5000
            ],
            "maxOnScreen": 25,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("JungleB", <MapModel>{
            "id": 19,
            "internalName": "JungleB",
            "name": new GameText("Winding Willows"),
            "world": "Blunder Hills",
            "enemy": "snakeG",
            "portalRequirements": [
                90
            ],
            "maxOnScreen": 17,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("TutorialA", <MapModel>{
            "id": 20,
            "internalName": "TutorialA",
            "name": new GameText("TutorialA"),
            "world": "Blunder Hills",
            "enemy": "",
            "portalRequirements": [
                7
            ],
            "maxOnScreen": 7,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("TutorialB", <MapModel>{
            "id": 21,
            "internalName": "TutorialB",
            "name": new GameText("TutorialB"),
            "world": "Blunder Hills",
            "enemy": "",
            "portalRequirements": [
                5
            ],
            "maxOnScreen": 6,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("TutorialC", <MapModel>{
            "id": 22,
            "internalName": "TutorialC",
            "name": new GameText("TutorialC"),
            "world": "Blunder Hills",
            "enemy": "",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 13,
                    "scene": new GameText("TreeInteriorA")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("TutorialD", <MapModel>{
            "id": 23,
            "internalName": "TutorialD",
            "name": new GameText("TutorialD"),
            "world": "Blunder Hills",
            "enemy": "",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": undefined,
                    "scene": new GameText("JungleZ")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("JungleC", <MapModel>{
            "id": 24,
            "internalName": "JungleC",
            "name": new GameText("Vegetable Patch"),
            "world": "Blunder Hills",
            "enemy": "carrotO",
            "portalRequirements": [
                120,
                2000
            ],
            "maxOnScreen": 16,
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
            "npcNodes": [],
            "sideRooms": [
                new GameText("Spike Surprise")
            ]
        }),
        new MapBase("Miningz2", <MapModel>{
            "id": 25,
            "internalName": "Miningz2",
            "name": new GameText("Astronomer Passageway"),
            "world": "Blunder Hills",
            "enemy": "Ore3",
            "portalRequirements": [
                200
            ],
            "maxOnScreen": 19,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("ForestA", <MapModel>{
            "id": 26,
            "internalName": "ForestA",
            "name": new GameText("Forest Outskirts"),
            "world": "Blunder Hills",
            "enemy": "goblinG",
            "portalRequirements": [
                130
            ],
            "maxOnScreen": 21,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("ForestB", <MapModel>{
            "id": 27,
            "internalName": "ForestB",
            "name": new GameText("Encroaching Forest Villas"),
            "world": "Blunder Hills",
            "enemy": "plank",
            "portalRequirements": [
                30,
                4200
            ],
            "maxOnScreen": 17,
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
            ],
            "sideRooms": [
                new GameText("Spike Surprise")
            ]
        }),
        new MapBase("ForestC", <MapModel>{
            "id": 28,
            "internalName": "ForestC",
            "name": new GameText("Tucked Away"),
            "world": "Blunder Hills",
            "enemy": "frogBIG",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 16,
            "mainNpc": "Papua_Piggea",
            "afkTargetSide": "ForestTree",
            "transitions": [
                {
                    "toMap": 5,
                    "scene": new GameText("ForestB")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("ForestBOSS", <MapModel>{
            "id": 29,
            "internalName": "ForestBOSS",
            "name": new GameText("End Of The Road"),
            "world": "Blunder Hills",
            "enemy": "plank",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "mainNpc": "Tiki_Chief",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 7,
                    "scene": new GameText("ForestB")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("TreeInteriorD", <MapModel>{
            "id": 30,
            "internalName": "TreeInteriorD",
            "name": new GameText("The Roots"),
            "world": "Blunder Hills",
            "enemy": "acorn",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 1,
            "mainNpc": "Root_Soul",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 7,
                    "scene": new GameText("TreeInteriorA")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("TreeInteriorC", <MapModel>{
            "id": 31,
            "internalName": "TreeInteriorC",
            "name": new GameText("Where the Branches End"),
            "world": "Blunder Hills",
            "enemy": "mushW",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 7,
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
            ],
            "sideRooms": []
        }),
        new MapBase("MininggF", <MapModel>{
            "id": 32,
            "internalName": "MininggF",
            "name": new GameText("Motherlode Pit"),
            "world": "Blunder Hills",
            "enemy": "Godshard",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 15,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("Miningz3", <MapModel>{
            "id": 33,
            "internalName": "Miningz3",
            "name": new GameText("Dwarven Upper Village"),
            "world": "Blunder Hills",
            "enemy": "Ore5",
            "portalRequirements": [
                350
            ],
            "maxOnScreen": 0,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("Miningz4", <MapModel>{
            "id": 34,
            "internalName": "Miningz4",
            "name": new GameText("Dwarven Lower Village"),
            "world": "Blunder Hills",
            "enemy": "Ore7",
            "portalRequirements": [
                500
            ],
            "maxOnScreen": 0,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("Miningz5", <MapModel>{
            "id": 35,
            "internalName": "Miningz5",
            "name": new GameText("Crimsondrop Cave"),
            "world": "Blunder Hills",
            "enemy": "Ore9",
            "portalRequirements": [
                750
            ],
            "maxOnScreen": 0,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("ColosseumA", <MapModel>{
            "id": 36,
            "internalName": "ColosseumA",
            "name": new GameText("Dewdrop Colosseum"),
            "world": "Blunder Hills",
            "enemy": "frogG",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "mainNpc": "Toadstall",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 5,
                    "scene": new GameText("GrasslandsB")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("JungleGAME", <MapModel>{
            "id": 37,
            "internalName": "JungleGAME",
            "name": new GameText("Spike Surprise"),
            "world": "Blunder Hills",
            "enemy": "",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 10,
            "mainNpc": "Nothing",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 12,
                    "scene": new GameText("PREVIOUSMAP")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("SewerD", <MapModel>{
            "id": 38,
            "internalName": "SewerD",
            "name": new GameText("Meel's Crypt"),
            "world": "Blunder Hills",
            "enemy": "poopD",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 30,
            "mainNpc": "Meel",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 2,
                    "scene": new GameText("SewerC")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("GrasslandsE", <MapModel>{
            "id": 39,
            "internalName": "GrasslandsE",
            "name": new GameText("Grandfrog's Backyard"),
            "world": "Blunder Hills",
            "enemy": "frogG",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 5,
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
            ],
            "sideRooms": []
        }),
        new MapBase("Dungeon1", <MapModel>{
            "id": 40,
            "internalName": "Dungeon1",
            "name": new GameText("Grandfrog's Gazebo"),
            "world": "Blunder Hills",
            "enemy": "frogG",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 1,
            "mainNpc": "Toadstall",
            "afkTargetSide": "",
            "transitions": [],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("GrasslandsF", <MapModel>{
            "id": 41,
            "internalName": "GrasslandsF",
            "name": new GameText("Pet Park"),
            "world": "Blunder Hills",
            "enemy": "",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "mainNpc": "Pet_Dog",
            "afkTargetSide": "Z",
            "transitions": [],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("GrasslandsG", <MapModel>{
            "id": 42,
            "internalName": "GrasslandsG",
            "name": new GameText("Grand Owl Perch"),
            "world": "Blunder Hills",
            "enemy": "",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 1,
            "mainNpc": "",
            "afkTargetSide": "Z",
            "transitions": [
                {
                    "toMap": 4,
                    "scene": new GameText("GrasslandsD")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("GrasslandsH", <MapModel>{
            "id": 43,
            "internalName": "GrasslandsH",
            "name": new GameText("The Royal Castle"),
            "world": "Blunder Hills",
            "enemy": "",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 15,
            "mainNpc": "",
            "afkTargetSide": "Z",
            "transitions": [
                {
                    "toMap": 2,
                    "scene": new GameText("PREVIOUSMAP")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("Miningz6", <MapModel>{
            "id": 44,
            "internalName": "Miningz6",
            "name": new GameText("Glistening Gallows"),
            "world": "Blunder Hills",
            "enemy": "Ore11",
            "portalRequirements": [
                1000
            ],
            "maxOnScreen": 0,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("Miningz7", <MapModel>{
            "id": 45,
            "internalName": "Miningz7",
            "name": new GameText("Blunder Mountain Core"),
            "world": "Blunder Hills",
            "enemy": "Ore13",
            "portalRequirements": [
                1500
            ],
            "maxOnScreen": 0,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("zDesertaTown", <MapModel>{
            "id": 50,
            "internalName": "zDesertaTown",
            "name": new GameText("YumYum Grotto"),
            "world": "Yum-Yum Desert",
            "enemy": "",
            "portalRequirements": [
                1,
                0,
                0
            ],
            "maxOnScreen": 0,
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
            ],
            "sideRooms": []
        }),
        new MapBase("zDesertCalmA", <MapModel>{
            "id": 51,
            "internalName": "zDesertCalmA",
            "name": new GameText("Jar Bridge"),
            "world": "Yum-Yum Desert",
            "enemy": "jarSand",
            "portalRequirements": [
                100
            ],
            "maxOnScreen": 17,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("zDesertCalmB", <MapModel>{
            "id": 52,
            "internalName": "zDesertCalmB",
            "name": new GameText("The Mimic Hole"),
            "world": "Yum-Yum Desert",
            "enemy": "mimicA",
            "portalRequirements": [
                120,
                1000
            ],
            "maxOnScreen": 21,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("zDesertCalmC", <MapModel>{
            "id": 53,
            "internalName": "zDesertCalmC",
            "name": new GameText("Dessert Dunes"),
            "world": "Yum-Yum Desert",
            "enemy": "crabcake",
            "portalRequirements": [
                150
            ],
            "maxOnScreen": 18,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("zFishingA", <MapModel>{
            "id": 54,
            "internalName": "zFishingA",
            "name": new GameText("Salty Shores"),
            "world": "Yum-Yum Desert",
            "enemy": "FishSmall",
            "portalRequirements": [
                15
            ],
            "maxOnScreen": 2,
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
            ],
            "sideRooms": []
        }),
        new MapBase("zFishingB", <MapModel>{
            "id": 55,
            "internalName": "zFishingB",
            "name": new GameText("Faraway Piers"),
            "world": "Yum-Yum Desert",
            "enemy": "FishSmall",
            "portalRequirements": [
                30
            ],
            "maxOnScreen": 3,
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
            ],
            "sideRooms": []
        }),
        new MapBase("zDesertMildA", <MapModel>{
            "id": 57,
            "internalName": "zDesertMildA",
            "name": new GameText("The Grandioso Canyon"),
            "world": "Yum-Yum Desert",
            "enemy": "coconut",
            "portalRequirements": [
                200
            ],
            "maxOnScreen": 15,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("zDesertMildB", <MapModel>{
            "id": 58,
            "internalName": "zDesertMildB",
            "name": new GameText("Shifty Sandbox"),
            "world": "Yum-Yum Desert",
            "enemy": "sandcastle",
            "portalRequirements": [
                250
            ],
            "maxOnScreen": 18,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("zDesertMildC", <MapModel>{
            "id": 59,
            "internalName": "zDesertMildC",
            "name": new GameText("Pincer Plateau"),
            "world": "Yum-Yum Desert",
            "enemy": "pincermin",
            "portalRequirements": [
                300
            ],
            "maxOnScreen": 14,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("zDesertMildD", <MapModel>{
            "id": 60,
            "internalName": "zDesertMildD",
            "name": new GameText("Slamabam Straightaway"),
            "world": "Yum-Yum Desert",
            "enemy": "potato",
            "portalRequirements": [
                500,
                0
            ],
            "maxOnScreen": 17,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("zFishingC", <MapModel>{
            "id": 61,
            "internalName": "zFishingC",
            "name": new GameText("Deepwater Docks"),
            "world": "Yum-Yum Desert",
            "enemy": "FishMed",
            "portalRequirements": [
                30
            ],
            "maxOnScreen": 3,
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
            ],
            "sideRooms": []
        }),
        new MapBase("zDesertNightA", <MapModel>{
            "id": 62,
            "internalName": "zDesertNightA",
            "name": new GameText("The Ring"),
            "world": "Yum-Yum Desert",
            "enemy": "steak",
            "portalRequirements": [
                1000
            ],
            "maxOnScreen": 17,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("zDesertNightB", <MapModel>{
            "id": 63,
            "internalName": "zDesertNightB",
            "name": new GameText("Up Up Down Down"),
            "world": "Yum-Yum Desert",
            "enemy": "moonman",
            "portalRequirements": [
                2000
            ],
            "maxOnScreen": 15,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("zDesertNightC", <MapModel>{
            "id": 64,
            "internalName": "zDesertNightC",
            "name": new GameText("Sands of Time"),
            "world": "Yum-Yum Desert",
            "enemy": "sandgiant",
            "portalRequirements": [
                3000
            ],
            "maxOnScreen": 27,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("zDesertNightD", <MapModel>{
            "id": 65,
            "internalName": "zDesertNightD",
            "name": new GameText("Djonnuttown"),
            "world": "Yum-Yum Desert",
            "enemy": "snailZ",
            "portalRequirements": [
                1
            ],
            "maxOnScreen": 13,
            "mainNpc": "Djonnut",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 5,
                    "scene": new GameText("zDesertNightC")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("zDesertNightZboss", <MapModel>{
            "id": 66,
            "internalName": "zDesertNightZboss",
            "name": new GameText("Efaunt's Tomb"),
            "world": "Yum-Yum Desert",
            "enemy": "snailZ",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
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
            ],
            "sideRooms": []
        }),
        new MapBase("zDesertCavernA", <MapModel>{
            "id": 67,
            "internalName": "zDesertCavernA",
            "name": new GameText("Bandit Bob's Hideout"),
            "world": "Yum-Yum Desert",
            "enemy": "Bug2",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 2,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("ColosseumB", <MapModel>{
            "id": 68,
            "internalName": "ColosseumB",
            "name": new GameText("Sandstone Colosseum"),
            "world": "Yum-Yum Desert",
            "enemy": "mimicA",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 6,
                    "scene": new GameText("zDesertCalmB")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("zDesertMummy", <MapModel>{
            "id": 69,
            "internalName": "zDesertMummy",
            "name": new GameText("Mummy Memorial"),
            "world": "Yum-Yum Desert",
            "enemy": "sandgiant",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 1,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 2,
                    "scene": new GameText("zDesertNightC")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("zDesertCavernB", <MapModel>{
            "id": 70,
            "internalName": "zDesertCavernB",
            "name": new GameText("Heaty Hole"),
            "world": "Yum-Yum Desert",
            "enemy": "mimicA",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 1,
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
            ],
            "sideRooms": []
        }),
        new MapBase("Dungeon2", <MapModel>{
            "id": 71,
            "internalName": "Dungeon2",
            "name": new GameText("Gravel Tomb"),
            "world": "Yum-Yum Desert",
            "enemy": "mimicA",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 1,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 99,
                    "scene": new GameText("zDesertCavernA")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("zFishingD", <MapModel>{
            "id": 72,
            "internalName": "zFishingD",
            "name": new GameText("YumYum Islands"),
            "world": "Yum-Yum Desert",
            "enemy": "FishMed",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 1,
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
            ],
            "sideRooms": []
        }),
        new MapBase("zDesertCalmD", <MapModel>{
            "id": 73,
            "internalName": "zDesertCalmD",
            "name": new GameText("The Oasis"),
            "world": "Yum-Yum Desert",
            "enemy": "",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 1,
            "mainNpc": "",
            "afkTargetSide": "Z",
            "transitions": [
                {
                    "toMap": 2,
                    "scene": new GameText("zDesertCalmC")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("ySnowaTown", <MapModel>{
            "id": 100,
            "internalName": "ySnowaTown",
            "name": new GameText("Frostbite Towndra"),
            "world": "Frostbite Tundra",
            "enemy": "",
            "portalRequirements": [
                1,
                0
            ],
            "maxOnScreen": 0,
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
            ],
            "sideRooms": []
        }),
        new MapBase("ySnowA1", <MapModel>{
            "id": 101,
            "internalName": "ySnowA1",
            "name": new GameText("Steep Sheep Ledge"),
            "world": "Frostbite Tundra",
            "enemy": "sheep",
            "portalRequirements": [
                1000
            ],
            "maxOnScreen": 16,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("ySnowZ1", <MapModel>{
            "id": 102,
            "internalName": "ySnowZ1",
            "name": new GameText("Trappers Folley"),
            "world": "Frostbite Tundra",
            "enemy": "",
            "portalRequirements": [
                4000
            ],
            "maxOnScreen": 0,
            "mainNpc": "Lord_of_the_Hunt",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 3,
                    "scene": new GameText("ySnowaTown")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("ySnowA2", <MapModel>{
            "id": 103,
            "internalName": "ySnowA2",
            "name": new GameText("Snowfield Outskirts"),
            "world": "Frostbite Tundra",
            "enemy": "flake",
            "portalRequirements": [
                2000
            ],
            "maxOnScreen": 14,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("ySnowA3", <MapModel>{
            "id": 104,
            "internalName": "ySnowA3",
            "name": new GameText("The Stache Split"),
            "world": "Frostbite Tundra",
            "enemy": "stache",
            "portalRequirements": [
                3000,
                100000
            ],
            "maxOnScreen": 21,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("ySnowB1", <MapModel>{
            "id": 105,
            "internalName": "ySnowB1",
            "name": new GameText("Refrigeration Station"),
            "world": "Frostbite Tundra",
            "enemy": "bloque",
            "portalRequirements": [
                4000
            ],
            "maxOnScreen": 19,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("ySnowB2", <MapModel>{
            "id": 106,
            "internalName": "ySnowB2",
            "name": new GameText("Mamooooth Mountain"),
            "world": "Frostbite Tundra",
            "enemy": "mamoth",
            "portalRequirements": [
                6000
            ],
            "maxOnScreen": 21,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("ySnowB3", <MapModel>{
            "id": 107,
            "internalName": "ySnowB3",
            "name": new GameText("Rollin' Tundra"),
            "world": "Frostbite Tundra",
            "enemy": "snowball",
            "portalRequirements": [
                8000
            ],
            "maxOnScreen": 19,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("ySnowB4", <MapModel>{
            "id": 108,
            "internalName": "ySnowB4",
            "name": new GameText("Signature Slopes"),
            "world": "Frostbite Tundra",
            "enemy": "penguin",
            "portalRequirements": [
                11000
            ],
            "maxOnScreen": 13,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("ySnowB5", <MapModel>{
            "id": 109,
            "internalName": "ySnowB5",
            "name": new GameText("Thermonuclear Climb"),
            "world": "Frostbite Tundra",
            "enemy": "thermostat",
            "portalRequirements": [
                15000
            ],
            "maxOnScreen": 18,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("ySnowC1", <MapModel>{
            "id": 110,
            "internalName": "ySnowC1",
            "name": new GameText("Waterlogged Entrance"),
            "world": "Frostbite Tundra",
            "enemy": "glass",
            "portalRequirements": [
                18000
            ],
            "maxOnScreen": 20,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("ySnowC2", <MapModel>{
            "id": 111,
            "internalName": "ySnowC2",
            "name": new GameText("Cryo Catacombs"),
            "world": "Frostbite Tundra",
            "enemy": "snakeB",
            "portalRequirements": [
                22000
            ],
            "maxOnScreen": 20,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("ySnowC3", <MapModel>{
            "id": 112,
            "internalName": "ySnowC3",
            "name": new GameText("Overpass of Sound"),
            "world": "Frostbite Tundra",
            "enemy": "speaker",
            "portalRequirements": [
                35000
            ],
            "maxOnScreen": 18,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("ySnowC4", <MapModel>{
            "id": 113,
            "internalName": "ySnowC4",
            "name": new GameText("Crystal Basecamp"),
            "world": "Frostbite Tundra",
            "enemy": "eye",
            "portalRequirements": [
                120000
            ],
            "maxOnScreen": 22,
            "mainNpc": "Bellows",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 10,
                    "scene": new GameText("ySnowC3")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("ySnowCBOSS", <MapModel>{
            "id": 114,
            "internalName": "ySnowCBOSS",
            "name": new GameText("Chizoar's Cavern"),
            "world": "Frostbite Tundra",
            "enemy": "eye",
            "portalRequirements": [
                1000
            ],
            "maxOnScreen": 0,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 5,
                    "scene": new GameText("ySnowC4")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("ColosseumC", <MapModel>{
            "id": 115,
            "internalName": "ColosseumC",
            "name": new GameText("Coldsnap Colosseum"),
            "world": "Frostbite Tundra",
            "enemy": "flake",
            "portalRequirements": [
                1000
            ],
            "maxOnScreen": 0,
            "mainNpc": "flake",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 6,
                    "scene": new GameText("ySnowA2")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("ySnowD1", <MapModel>{
            "id": 116,
            "internalName": "ySnowD1",
            "name": new GameText("Wam Wonderland"),
            "world": "Frostbite Tundra",
            "enemy": "ram",
            "portalRequirements": [
                250000
            ],
            "maxOnScreen": 20,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("ySnowD2", <MapModel>{
            "id": 117,
            "internalName": "ySnowD2",
            "name": new GameText("Hell Hath Frozen Over"),
            "world": "Frostbite Tundra",
            "enemy": "skele2",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 17,
            "mainNpc": "skele2",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 2,
                    "scene": new GameText("ySnowD1")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("ySnowA4", <MapModel>{
            "id": 118,
            "internalName": "ySnowA4",
            "name": new GameText("Inside the Igloo"),
            "world": "Frostbite Tundra",
            "enemy": "sheep",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 5,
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
            ],
            "sideRooms": []
        }),
        new MapBase("Dungeon3", <MapModel>{
            "id": 119,
            "internalName": "Dungeon3",
            "name": new GameText("Igloo's Basement"),
            "world": "Frostbite Tundra",
            "enemy": "sheep",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 3,
            "mainNpc": "Worldo",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 99,
                    "scene": new GameText("ySnowA4")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("ySnowD3", <MapModel>{
            "id": 120,
            "internalName": "ySnowD3",
            "name": new GameText("Equinox Valley"),
            "world": "Frostbite Tundra",
            "enemy": "ram",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 1,
            "mainNpc": "",
            "afkTargetSide": "Z",
            "transitions": [
                {
                    "toMap": 3,
                    "scene": new GameText("ySnowD2")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("xSpaceaaTown", <MapModel>{
            "id": 150,
            "internalName": "xSpaceaaTown",
            "name": new GameText("Outer World Town"),
            "world": "Hyperion Nebula",
            "enemy": "",
            "portalRequirements": [
                1,
                0
            ],
            "maxOnScreen": 0,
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
            ],
            "sideRooms": []
        }),
        new MapBase("xSpaceA1", <MapModel>{
            "id": 151,
            "internalName": "xSpaceA1",
            "name": new GameText("Spaceway Raceway"),
            "world": "Hyperion Nebula",
            "enemy": "mushP",
            "portalRequirements": [
                5000
            ],
            "maxOnScreen": 13,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("xSpaceA2", <MapModel>{
            "id": 152,
            "internalName": "xSpaceA2",
            "name": new GameText("TV Outpost"),
            "world": "Hyperion Nebula",
            "enemy": "w4a2",
            "portalRequirements": [
                12000
            ],
            "maxOnScreen": 20,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("xSpaceA3", <MapModel>{
            "id": 153,
            "internalName": "xSpaceA3",
            "name": new GameText("Donut Drive-In"),
            "world": "Hyperion Nebula",
            "enemy": "w4a3",
            "portalRequirements": [
                18000
            ],
            "maxOnScreen": 17,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("xSpaceA4", <MapModel>{
            "id": 154,
            "internalName": "xSpaceA4",
            "name": new GameText("Outskirts of Fallstar Isle"),
            "world": "Hyperion Nebula",
            "enemy": "demonP",
            "portalRequirements": [
                25000
            ],
            "maxOnScreen": 16,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("xSpaceB1", <MapModel>{
            "id": 155,
            "internalName": "xSpaceB1",
            "name": new GameText("Mountainous Deugh"),
            "world": "Hyperion Nebula",
            "enemy": "w4b2",
            "portalRequirements": [
                40000
            ],
            "maxOnScreen": 26,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("xSpaceB2", <MapModel>{
            "id": 156,
            "internalName": "xSpaceB2",
            "name": new GameText("Wurm Highway"),
            "world": "Hyperion Nebula",
            "enemy": "w4b1",
            "portalRequirements": [
                60000
            ],
            "maxOnScreen": 22,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("xSpaceB3", <MapModel>{
            "id": 157,
            "internalName": "xSpaceB3",
            "name": new GameText("Jelly Cube Bridge"),
            "world": "Hyperion Nebula",
            "enemy": "w4b3",
            "portalRequirements": [
                90000
            ],
            "maxOnScreen": 20,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("xSpaceB4", <MapModel>{
            "id": 158,
            "internalName": "xSpaceB4",
            "name": new GameText("Cocoa Tunnel"),
            "world": "Hyperion Nebula",
            "enemy": "w4b4",
            "portalRequirements": [
                120000
            ],
            "maxOnScreen": 18,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("xSpaceB5", <MapModel>{
            "id": 159,
            "internalName": "xSpaceB5",
            "name": new GameText("Standstill Plains"),
            "world": "Hyperion Nebula",
            "enemy": "w4b5",
            "portalRequirements": [
                150000
            ],
            "maxOnScreen": 16,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("xSpaceC1", <MapModel>{
            "id": 160,
            "internalName": "xSpaceC1",
            "name": new GameText("Shelled Shores"),
            "world": "Hyperion Nebula",
            "enemy": "w4c1",
            "portalRequirements": [
                190000
            ],
            "maxOnScreen": 22,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("xSpaceC2", <MapModel>{
            "id": 161,
            "internalName": "xSpaceC2",
            "name": new GameText("The Untraveled Octopath"),
            "world": "Hyperion Nebula",
            "enemy": "w4c2",
            "portalRequirements": [
                250000
            ],
            "maxOnScreen": 19,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("xSpaceC3", <MapModel>{
            "id": 162,
            "internalName": "xSpaceC3",
            "name": new GameText("Flamboyant Bayou"),
            "world": "Hyperion Nebula",
            "enemy": "w4c3",
            "portalRequirements": [
                300000
            ],
            "maxOnScreen": 26,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("xSpaceC4", <MapModel>{
            "id": 163,
            "internalName": "xSpaceC4",
            "name": new GameText("Enclave of Eyes"),
            "world": "Hyperion Nebula",
            "enemy": "w4c4",
            "portalRequirements": [
                350000
            ],
            "maxOnScreen": 14,
            "mainNpc": "w4c4",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 8,
                    "scene": new GameText("xSpaceC3")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("ColosseumD", <MapModel>{
            "id": 164,
            "internalName": "ColosseumD",
            "name": new GameText("Astro Colosseum"),
            "world": "Hyperion Nebula",
            "enemy": "mushP",
            "portalRequirements": [
                250
            ],
            "maxOnScreen": 0,
            "mainNpc": "mushP",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 2,
                    "scene": new GameText("xSpaceA2")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("xSpaceCBOSS", <MapModel>{
            "id": 165,
            "internalName": "xSpaceCBOSS",
            "name": new GameText("Enclave a la Troll"),
            "world": "Hyperion Nebula",
            "enemy": "w4c4",
            "portalRequirements": [
                700
            ],
            "maxOnScreen": 0,
            "mainNpc": "w4c4",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 12,
                    "scene": new GameText("xSpaceC4")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("xSpaceRift", <MapModel>{
            "id": 166,
            "internalName": "xSpaceRift",
            "name": new GameText("The Rift"),
            "world": "Hyperion Nebula",
            "enemy": "riftAll",
            "portalRequirements": [
                100
            ],
            "maxOnScreen": 40,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 15,
                    "scene": new GameText("xSpaceC2")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("wLavaaTown", <MapModel>{
            "id": 200,
            "internalName": "wLavaaTown",
            "name": new GameText("Magma Rivertown"),
            "world": "Smolderin' Plateau",
            "enemy": "",
            "portalRequirements": [
                1,
                0
            ],
            "maxOnScreen": 0,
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
            ],
            "sideRooms": []
        }),
        new MapBase("wLavaA1", <MapModel>{
            "id": 201,
            "internalName": "wLavaA1",
            "name": new GameText("Naut Sake Perimeter"),
            "world": "Smolderin' Plateau",
            "enemy": "w5a1",
            "portalRequirements": [
                15000
            ],
            "maxOnScreen": 16,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("wLavaA2", <MapModel>{
            "id": 202,
            "internalName": "wLavaA2",
            "name": new GameText("Niagrilled Falls"),
            "world": "Smolderin' Plateau",
            "enemy": "w5a2",
            "portalRequirements": [
                25000
            ],
            "maxOnScreen": 25,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("wLavaA3", <MapModel>{
            "id": 203,
            "internalName": "wLavaA3",
            "name": new GameText("The Killer Roundabout"),
            "world": "Smolderin' Plateau",
            "enemy": "w5a3",
            "portalRequirements": [
                40000
            ],
            "maxOnScreen": 25,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("wLavaA4", <MapModel>{
            "id": 204,
            "internalName": "wLavaA4",
            "name": new GameText("Cracker Jack Lake"),
            "world": "Smolderin' Plateau",
            "enemy": "w5a4",
            "portalRequirements": [
                50000
            ],
            "maxOnScreen": 25,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("wLavaA5", <MapModel>{
            "id": 205,
            "internalName": "wLavaA5",
            "name": new GameText("The Great Molehill"),
            "world": "Smolderin' Plateau",
            "enemy": "w5a5",
            "portalRequirements": [
                75000
            ],
            "maxOnScreen": 30,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("wLavaB1", <MapModel>{
            "id": 206,
            "internalName": "wLavaB1",
            "name": new GameText("Erruption River"),
            "world": "Smolderin' Plateau",
            "enemy": "w5b1",
            "portalRequirements": [
                100000
            ],
            "maxOnScreen": 21,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("wLavaB2", <MapModel>{
            "id": 207,
            "internalName": "wLavaB2",
            "name": new GameText("Mount Doomish"),
            "world": "Smolderin' Plateau",
            "enemy": "w5b2",
            "portalRequirements": [
                200000
            ],
            "maxOnScreen": 26,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("wLavaB3", <MapModel>{
            "id": 208,
            "internalName": "wLavaB3",
            "name": new GameText("OJ Bay"),
            "world": "Smolderin' Plateau",
            "enemy": "w5b3",
            "portalRequirements": [
                300000
            ],
            "maxOnScreen": 27,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("wLavaB4", <MapModel>{
            "id": 209,
            "internalName": "wLavaB4",
            "name": new GameText("Lampar Lake"),
            "world": "Smolderin' Plateau",
            "enemy": "w5b4",
            "portalRequirements": [
                450000
            ],
            "maxOnScreen": 19,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("wLavaB5", <MapModel>{
            "id": 210,
            "internalName": "wLavaB5",
            "name": new GameText("Spitfire River"),
            "world": "Smolderin' Plateau",
            "enemy": "w5b5",
            "portalRequirements": [
                600000
            ],
            "maxOnScreen": 23,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("wLavaB6", <MapModel>{
            "id": 211,
            "internalName": "wLavaB6",
            "name": new GameText("Miner Mole Outskirts"),
            "world": "Smolderin' Plateau",
            "enemy": "w5b6",
            "portalRequirements": [
                1000000
            ],
            "maxOnScreen": 22,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("wLavaC1", <MapModel>{
            "id": 212,
            "internalName": "wLavaC1",
            "name": new GameText("Crawly Catacombs"),
            "world": "Smolderin' Plateau",
            "enemy": "w5c1",
            "portalRequirements": [
                3000000
            ],
            "maxOnScreen": 27,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("wLavaC2", <MapModel>{
            "id": 213,
            "internalName": "wLavaC2",
            "name": new GameText("The Worm Nest"),
            "world": "Smolderin' Plateau",
            "enemy": "w5c2",
            "portalRequirements": [
                60000
            ],
            "maxOnScreen": 35,
            "mainNpc": "w5c2",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 8,
                    "scene": new GameText("wLavaC1")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("wLavaCBOSS", <MapModel>{
            "id": 214,
            "internalName": "wLavaCBOSS",
            "name": new GameText("KattleKruk's Volcano"),
            "world": "Smolderin' Plateau",
            "enemy": "w5b6",
            "portalRequirements": [
                100
            ],
            "maxOnScreen": 0,
            "mainNpc": "w5a1",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 2,
                    "scene": new GameText("wLavaB6")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("ColosseumE", <MapModel>{
            "id": 215,
            "internalName": "ColosseumE",
            "name": new GameText("Molten Colosseum"),
            "world": "Smolderin' Plateau",
            "enemy": "w5a2",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "mainNpc": "w5b6",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 5,
                    "scene": new GameText("wLavaA2")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("wLavaAhole", <MapModel>{
            "id": 216,
            "internalName": "wLavaAhole",
            "name": new GameText("The Hole"),
            "world": "Smolderin' Plateau",
            "enemy": "",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 30,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 5,
                    "scene": new GameText("wLavaA3")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("vSpiritaTown", <MapModel>{
            "id": 250,
            "internalName": "vSpiritaTown",
            "name": new GameText("Spirit Village"),
            "world": "Spirited Valley",
            "enemy": "",
            "portalRequirements": [
                1,
                0
            ],
            "maxOnScreen": 0,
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
            ],
            "sideRooms": []
        }),
        new MapBase("vSpiritA1", <MapModel>{
            "id": 251,
            "internalName": "vSpiritA1",
            "name": new GameText("Gooble Goop Creek"),
            "world": "Spirited Valley",
            "enemy": "w6a1",
            "portalRequirements": [
                30000
            ],
            "maxOnScreen": 16,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("vSpiritA2", <MapModel>{
            "id": 252,
            "internalName": "vSpiritA2",
            "name": new GameText("Picnic Bridgeways"),
            "world": "Spirited Valley",
            "enemy": "w6a2",
            "portalRequirements": [
                50000
            ],
            "maxOnScreen": 18,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("vSpiritA3", <MapModel>{
            "id": 253,
            "internalName": "vSpiritA3",
            "name": new GameText("Irrigation Station"),
            "world": "Spirited Valley",
            "enemy": "w6a3",
            "portalRequirements": [
                100000
            ],
            "maxOnScreen": 19,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("vSpiritA4", <MapModel>{
            "id": 254,
            "internalName": "vSpiritA4",
            "name": new GameText("Troll Playground"),
            "world": "Spirited Valley",
            "enemy": "w6a4",
            "portalRequirements": [
                250000
            ],
            "maxOnScreen": 21,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("vSpiritA5", <MapModel>{
            "id": 255,
            "internalName": "vSpiritA5",
            "name": new GameText("Edge of the Valley"),
            "world": "Spirited Valley",
            "enemy": "w6a5",
            "portalRequirements": [
                400000
            ],
            "maxOnScreen": 22,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("vSpiritB1", <MapModel>{
            "id": 256,
            "internalName": "vSpiritB1",
            "name": new GameText("Bamboo Laboredge"),
            "world": "Spirited Valley",
            "enemy": "w6b1",
            "portalRequirements": [
                1100000
            ],
            "maxOnScreen": 20,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("vSpiritB2", <MapModel>{
            "id": 257,
            "internalName": "vSpiritB2",
            "name": new GameText("Lightway Path"),
            "world": "Spirited Valley",
            "enemy": "w6b2",
            "portalRequirements": [
                3200000
            ],
            "maxOnScreen": 21,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("vSpiritB3", <MapModel>{
            "id": 258,
            "internalName": "vSpiritB3",
            "name": new GameText("Troll Broodnest"),
            "world": "Spirited Valley",
            "enemy": "w6b3",
            "portalRequirements": [
                8000000
            ],
            "maxOnScreen": 25,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("vSpiritB4", <MapModel>{
            "id": 259,
            "internalName": "vSpiritB4",
            "name": new GameText("Above the Clouds"),
            "world": "Spirited Valley",
            "enemy": "w6b4",
            "portalRequirements": [
                12000000
            ],
            "maxOnScreen": 26,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("vSpiritC1", <MapModel>{
            "id": 260,
            "internalName": "vSpiritC1",
            "name": new GameText("Sleepy Skyline"),
            "world": "Spirited Valley",
            "enemy": "w6c1",
            "portalRequirements": [
                25000000
            ],
            "maxOnScreen": 22,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("vSpiritC2", <MapModel>{
            "id": 261,
            "internalName": "vSpiritC2",
            "name": new GameText("Dozey Dogpark"),
            "world": "Spirited Valley",
            "enemy": "w6c2",
            "portalRequirements": [
                70000000
            ],
            "maxOnScreen": 24,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("vSpiritD1", <MapModel>{
            "id": 262,
            "internalName": "vSpiritD1",
            "name": new GameText("Yolkrock Basin"),
            "world": "Spirited Valley",
            "enemy": "w6d1",
            "portalRequirements": [
                100000000
            ],
            "maxOnScreen": 27,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("vSpiritD2", <MapModel>{
            "id": 263,
            "internalName": "vSpiritD2",
            "name": new GameText("Chieftain Stairway"),
            "world": "Spirited Valley",
            "enemy": "w6d2",
            "portalRequirements": [
                150000000
            ],
            "maxOnScreen": 31,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("vSpiritD3", <MapModel>{
            "id": 264,
            "internalName": "vSpiritD3",
            "name": new GameText("Emperor's Castle Doorstep"),
            "world": "Spirited Valley",
            "enemy": "w6d3",
            "portalRequirements": [
                100
            ],
            "maxOnScreen": 36,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 7,
                    "scene": new GameText("vSpiritD2")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("ColosseumF", <MapModel>{
            "id": 265,
            "internalName": "ColosseumF",
            "name": new GameText("Whimsical Colosseum"),
            "world": "Spirited Valley",
            "enemy": "w6a2",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 4,
                    "scene": new GameText("vSpiritA2")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("vSpiritCBOSS", <MapModel>{
            "id": 266,
            "internalName": "vSpiritCBOSS",
            "name": new GameText("Emperor's Castle"),
            "world": "Spirited Valley",
            "enemy": "w6d3",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 0,
            "mainNpc": "Z",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 5,
                    "scene": new GameText("vSpiritD3")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("uAquaaTown", <MapModel>{
            "id": 300,
            "internalName": "uAquaaTown",
            "name": new GameText("Shimmerfin Grove"),
            "world": "Shimmerfin Deep",
            "enemy": "",
            "portalRequirements": [
                1,
                0
            ],
            "maxOnScreen": 0,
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
            ],
            "sideRooms": []
        }),
        new MapBase("uAquaA1", <MapModel>{
            "id": 301,
            "internalName": "uAquaA1",
            "name": new GameText("Refraction Bend"),
            "world": "Shimmerfin Deep",
            "enemy": "w7a1",
            "portalRequirements": [
                100000
            ],
            "maxOnScreen": 16,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("uAquaA2", <MapModel>{
            "id": 302,
            "internalName": "uAquaA2",
            "name": new GameText("Doodle Reef"),
            "world": "Shimmerfin Deep",
            "enemy": "w7a2",
            "portalRequirements": [
                250000
            ],
            "maxOnScreen": 19,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("uAquaA3", <MapModel>{
            "id": 303,
            "internalName": "uAquaA3",
            "name": new GameText("Seaweed Street"),
            "world": "Shimmerfin Deep",
            "enemy": "w7a3",
            "portalRequirements": [
                10000000,
                1500000
            ],
            "maxOnScreen": 19,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("uAquaA4", <MapModel>{
            "id": 304,
            "internalName": "uAquaA4",
            "name": new GameText("Barnacle Curb"),
            "world": "Shimmerfin Deep",
            "enemy": "w7a4",
            "portalRequirements": [
                5000000
            ],
            "maxOnScreen": 15,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("uAquaA5", <MapModel>{
            "id": 305,
            "internalName": "uAquaA5",
            "name": new GameText("Balloon Bay"),
            "world": "Shimmerfin Deep",
            "enemy": "w7a5",
            "portalRequirements": [
                20000000,
                1000000
            ],
            "maxOnScreen": 29,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("uAquaA6", <MapModel>{
            "id": 306,
            "internalName": "uAquaA6",
            "name": new GameText("The Clamworks"),
            "world": "Shimmerfin Deep",
            "enemy": "w7a6",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 25,
            "mainNpc": "Musselini",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 3,
                    "scene": new GameText("uAquaA5")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("uAquaA7", <MapModel>{
            "id": 307,
            "internalName": "uAquaA7",
            "name": new GameText("Plastic Basin"),
            "world": "Shimmerfin Deep",
            "enemy": "w7a7",
            "portalRequirements": [
                250000000,
                20000000
            ],
            "maxOnScreen": 20,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("uAquaA8", <MapModel>{
            "id": 308,
            "internalName": "uAquaA8",
            "name": new GameText("Puffpuff Overpass"),
            "world": "Shimmerfin Deep",
            "enemy": "w7a8",
            "portalRequirements": [
                60000000
            ],
            "maxOnScreen": 19,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("uAquaA9", <MapModel>{
            "id": 309,
            "internalName": "uAquaA9",
            "name": new GameText("Pinpoint Summit"),
            "world": "Shimmerfin Deep",
            "enemy": "w7a9",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 16,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 16,
                    "scene": new GameText("uAquaA8")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("uAquaA10", <MapModel>{
            "id": 310,
            "internalName": "uAquaA10",
            "name": new GameText("Middle of Nowhere"),
            "world": "Shimmerfin Deep",
            "enemy": "w7a10",
            "portalRequirements": [
                500000000,
                75000000
            ],
            "maxOnScreen": 25,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("uAquaA11", <MapModel>{
            "id": 311,
            "internalName": "uAquaA11",
            "name": new GameText("Coralcave Outskirts"),
            "world": "Shimmerfin Deep",
            "enemy": "w7a11",
            "portalRequirements": [
                1000000000
            ],
            "maxOnScreen": 20,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("uAquaA12", <MapModel>{
            "id": 312,
            "internalName": "uAquaA12",
            "name": new GameText("Coralcave Perimeter"),
            "world": "Shimmerfin Deep",
            "enemy": "w7a12",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 40,
            "mainNpc": "Coralcave_Prince",
            "afkTargetSide": "Spelunking3",
            "transitions": [
                {
                    "toMap": 5,
                    "scene": new GameText("uAquaA11")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("uAquaA13", <MapModel>{
            "id": 313,
            "internalName": "uAquaA13",
            "name": new GameText("Unused"),
            "world": "Shimmerfin Deep",
            "enemy": "",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 19,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 8,
                    "scene": new GameText("uAquaA10")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("uAquaA14", <MapModel>{
            "id": 314,
            "internalName": "uAquaA14",
            "name": new GameText("Unused"),
            "world": "Shimmerfin Deep",
            "enemy": "",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 21,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 8,
                    "scene": new GameText("uAquaA2")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("uAquaB1", <MapModel>{
            "id": 315,
            "internalName": "uAquaB1",
            "name": new GameText("Deep End of the Koipond"),
            "world": "Shimmerfin Deep",
            "enemy": "w7b1",
            "portalRequirements": [
                2000000
            ],
            "maxOnScreen": 17,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("uAquaB2", <MapModel>{
            "id": 316,
            "internalName": "uAquaB2",
            "name": new GameText("Minefield"),
            "world": "Shimmerfin Deep",
            "enemy": "w7b2",
            "portalRequirements": [
                6000000
            ],
            "maxOnScreen": 18,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("uAquaB3", <MapModel>{
            "id": 317,
            "internalName": "uAquaB3",
            "name": new GameText("Pirate Upper Deck"),
            "world": "Shimmerfin Deep",
            "enemy": "w7b3",
            "portalRequirements": [
                1000000000,
                40000000
            ],
            "maxOnScreen": 23,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("uAquaB4", <MapModel>{
            "id": 318,
            "internalName": "uAquaB4",
            "name": new GameText("Sushi Perimeter"),
            "world": "Shimmerfin Deep",
            "enemy": "w7b4",
            "portalRequirements": [
                60000000
            ],
            "maxOnScreen": 16,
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
            ],
            "sideRooms": []
        }),
        new MapBase("uAquaB5", <MapModel>{
            "id": 319,
            "internalName": "uAquaB5",
            "name": new GameText("Jellofish Fields"),
            "world": "Shimmerfin Deep",
            "enemy": "w7b5",
            "portalRequirements": [
                125000000
            ],
            "maxOnScreen": 21,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("uAquaB6", <MapModel>{
            "id": 320,
            "internalName": "uAquaB6",
            "name": new GameText("Where the Kelp Meets Trench"),
            "world": "Shimmerfin Deep",
            "enemy": "w7b6",
            "portalRequirements": [
                250000000
            ],
            "maxOnScreen": 18,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("uAquaB7", <MapModel>{
            "id": 321,
            "internalName": "uAquaB7",
            "name": new GameText("Trench Precipice"),
            "world": "Shimmerfin Deep",
            "enemy": "w7b7",
            "portalRequirements": [
                350000000
            ],
            "maxOnScreen": 19,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("uAquaB8", <MapModel>{
            "id": 322,
            "internalName": "uAquaB8",
            "name": new GameText("The Glowing Underbelly"),
            "world": "Shimmerfin Deep",
            "enemy": "w7b8",
            "portalRequirements": [
                500000000
            ],
            "maxOnScreen": 20,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("uAquaB9", <MapModel>{
            "id": 323,
            "internalName": "uAquaB9",
            "name": new GameText("Ancient Fissure"),
            "world": "Shimmerfin Deep",
            "enemy": "w7b9",
            "portalRequirements": [
                750000000
            ],
            "maxOnScreen": 16,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("uAquaB10", <MapModel>{
            "id": 324,
            "internalName": "uAquaB10",
            "name": new GameText("Molten Edge"),
            "world": "Shimmerfin Deep",
            "enemy": "w7b10",
            "portalRequirements": [
                1000000000
            ],
            "maxOnScreen": 22,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("uAquaB11", <MapModel>{
            "id": 325,
            "internalName": "uAquaB11",
            "name": new GameText("Pirate Mess Hall"),
            "world": "Shimmerfin Deep",
            "enemy": "w7b11",
            "portalRequirements": [
                2000000000
            ],
            "maxOnScreen": 33,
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
            "npcNodes": [],
            "sideRooms": []
        }),
        new MapBase("uAquaB12", <MapModel>{
            "id": 326,
            "internalName": "uAquaB12",
            "name": new GameText("Dreadnaught Chamber"),
            "world": "Shimmerfin Deep",
            "enemy": "w7b12",
            "portalRequirements": [
                0
            ],
            "maxOnScreen": 37,
            "mainNpc": "",
            "afkTargetSide": "",
            "transitions": [
                {
                    "toMap": 6,
                    "scene": new GameText("uAquaB11")
                }
            ],
            "npcNodes": [],
            "sideRooms": []
        })    
]
}
