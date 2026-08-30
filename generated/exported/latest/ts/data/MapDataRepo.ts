import { MapDataModel } from '../model/mapDataModel';
import { MapNameModel } from '../model/mapNameModel';

export class MapDataBase { constructor(public index: number, public data: MapDataModel) { } }



export const initMapDataRepo = () => {
    return [    
        new MapDataBase(0, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Blunder Hills",
            "map": {
                "id": 0,
                "internalName": "GrasslandaTown",
                "name": "Blunder Hills"
            },
            "portalRequirements": [
                1,
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(1, <MapDataModel>{
            "enemy": "mushG",
            "world": "Blunder Hills",
            "map": {
                "id": 1,
                "internalName": "GrasslandsA",
                "name": "Spore Meadows"
            },
            "portalRequirements": [
                21
            ],
            "displayName": "Green Mushroom"
        }),
        new MapDataBase(2, <MapDataModel>{
            "enemy": "frogG",
            "world": "Blunder Hills",
            "map": {
                "id": 2,
                "internalName": "GrasslandsB",
                "name": "Froggy Fields"
            },
            "portalRequirements": [
                25
            ],
            "displayName": "Frog"
        }),
        new MapDataBase(3, <MapDataModel>{
            "enemy": "JungleZ",
            "world": "Blunder Hills",
            "map": {
                "id": 3,
                "internalName": "JungleZ",
                "name": "JungleZ"
            },
            "portalRequirements": [
                150,
                10
            ],
            "displayName": undefined
        }),
        new MapDataBase(4, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Blunder Hills",
            "map": {
                "id": 4,
                "internalName": "PlayerSelect",
                "name": "PlayerSelect"
            },
            "portalRequirements": [
                150
            ],
            "displayName": undefined
        }),
        new MapDataBase(5, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Blunder Hills",
            "map": {
                "id": 5,
                "internalName": "PlayerSelect",
                "name": "PlayerSelect"
            },
            "portalRequirements": [
                150
            ],
            "displayName": undefined
        }),
        new MapDataBase(6, <MapDataModel>{
            "enemy": "Copper",
            "world": "Blunder Hills",
            "map": {
                "id": 6,
                "internalName": "MininggA",
                "name": "Tunnels Entrance"
            },
            "portalRequirements": [
                10
            ],
            "displayName": "Copper"
        }),
        new MapDataBase(7, <MapDataModel>{
            "enemy": "Iron",
            "world": "Blunder Hills",
            "map": {
                "id": 7,
                "internalName": "MininggB",
                "name": "Freefall Caverns"
            },
            "portalRequirements": [
                25,
                81
            ],
            "displayName": "Iron"
        }),
        new MapDataBase(8, <MapDataModel>{
            "enemy": "poopSmall",
            "world": "Blunder Hills",
            "map": {
                "id": 8,
                "internalName": "SewerA",
                "name": "Poopy Sewers"
            },
            "portalRequirements": [
                20000
            ],
            "displayName": "Poop"
        }),
        new MapDataBase(9, <MapDataModel>{
            "enemy": "poopSmall",
            "world": "Blunder Hills",
            "map": {
                "id": 9,
                "internalName": "SewerC",
                "name": "The Office"
            },
            "portalRequirements": [
                0
            ],
            "displayName": "Poop"
        }),
        new MapDataBase(10, <MapDataModel>{
            "enemy": "Plat",
            "world": "Blunder Hills",
            "map": {
                "id": 10,
                "internalName": "MininggC",
                "name": "The Ol' Straightaway"
            },
            "portalRequirements": [
                40
            ],
            "displayName": "Plat"
        }),
        new MapDataBase(11, <MapDataModel>{
            "enemy": "Void",
            "world": "Blunder Hills",
            "map": {
                "id": 11,
                "internalName": "MininggD",
                "name": "Echoing Egress"
            },
            "portalRequirements": [
                50,
                60
            ],
            "displayName": "Void"
        }),
        new MapDataBase(12, <MapDataModel>{
            "enemy": "Starfire",
            "world": "Blunder Hills",
            "map": {
                "id": 12,
                "internalName": "MininggE",
                "name": "Slip Slidy Ledges"
            },
            "portalRequirements": [
                60
            ],
            "displayName": "Starfire"
        }),
        new MapDataBase(13, <MapDataModel>{
            "enemy": "branch",
            "world": "Blunder Hills",
            "map": {
                "id": 13,
                "internalName": "TreeInteriorA",
                "name": "The Base Of The Bark"
            },
            "portalRequirements": [
                2500,
                50000
            ],
            "displayName": "Walking Stick"
        }),
        new MapDataBase(14, <MapDataModel>{
            "enemy": "beanG",
            "world": "Blunder Hills",
            "map": {
                "id": 14,
                "internalName": "GrasslandsC",
                "name": "Valley Of The Beans"
            },
            "portalRequirements": [
                50,
                2000
            ],
            "displayName": "Bored Bean"
        }),
        new MapDataBase(15, <MapDataModel>{
            "enemy": "ratB",
            "world": "Blunder Hills",
            "map": {
                "id": 15,
                "internalName": "SewerB",
                "name": "Rats Nest"
            },
            "portalRequirements": [
                35000
            ],
            "displayName": "Rat"
        }),
        new MapDataBase(16, <MapDataModel>{
            "enemy": "slimeG",
            "world": "Blunder Hills",
            "map": {
                "id": 16,
                "internalName": "JungleA",
                "name": "Jungle Perimeter"
            },
            "portalRequirements": [
                60,
                3000
            ],
            "displayName": "Slime"
        }),
        new MapDataBase(17, <MapDataModel>{
            "enemy": "mushR",
            "world": "Blunder Hills",
            "map": {
                "id": 17,
                "internalName": "GrasslandsD",
                "name": "Birch Enclave"
            },
            "portalRequirements": [
                0
            ],
            "displayName": "Red Mushroom"
        }),
        new MapDataBase(18, <MapDataModel>{
            "enemy": "acorn",
            "world": "Blunder Hills",
            "map": {
                "id": 18,
                "internalName": "TreeInteriorB",
                "name": "Hollowed Trunk"
            },
            "portalRequirements": [
                5000
            ],
            "displayName": "Nutto"
        }),
        new MapDataBase(19, <MapDataModel>{
            "enemy": "snakeG",
            "world": "Blunder Hills",
            "map": {
                "id": 19,
                "internalName": "JungleB",
                "name": "Winding Willows"
            },
            "portalRequirements": [
                90
            ],
            "displayName": "Baby Boa"
        }),
        new MapDataBase(20, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Blunder Hills",
            "map": {
                "id": 20,
                "internalName": "TutorialA",
                "name": "TutorialA"
            },
            "portalRequirements": [
                7
            ],
            "displayName": undefined
        }),
        new MapDataBase(21, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Blunder Hills",
            "map": {
                "id": 21,
                "internalName": "TutorialB",
                "name": "TutorialB"
            },
            "portalRequirements": [
                5
            ],
            "displayName": undefined
        }),
        new MapDataBase(22, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Blunder Hills",
            "map": {
                "id": 22,
                "internalName": "TutorialC",
                "name": "TutorialC"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(23, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Blunder Hills",
            "map": {
                "id": 23,
                "internalName": "TutorialD",
                "name": "TutorialD"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(24, <MapDataModel>{
            "enemy": "carrotO",
            "world": "Blunder Hills",
            "map": {
                "id": 24,
                "internalName": "JungleC",
                "name": "Vegetable Patch"
            },
            "portalRequirements": [
                120,
                2000
            ],
            "displayName": "Carrotman"
        }),
        new MapDataBase(25, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Blunder Hills",
            "map": {
                "id": 25,
                "internalName": "JungleX",
                "name": "JungleX"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(26, <MapDataModel>{
            "enemy": "goblinG",
            "world": "Blunder Hills",
            "map": {
                "id": 26,
                "internalName": "ForestA",
                "name": "Forest Outskirts"
            },
            "portalRequirements": [
                130
            ],
            "displayName": "Glublin"
        }),
        new MapDataBase(27, <MapDataModel>{
            "enemy": "plank",
            "world": "Blunder Hills",
            "map": {
                "id": 27,
                "internalName": "ForestB",
                "name": "Encroaching Forest Villas"
            },
            "portalRequirements": [
                30,
                4200
            ],
            "displayName": "Wode Board"
        }),
        new MapDataBase(28, <MapDataModel>{
            "enemy": "frogBIG",
            "world": "Blunder Hills",
            "map": {
                "id": 28,
                "internalName": "ForestC",
                "name": "Tucked Away"
            },
            "portalRequirements": [
                0
            ],
            "displayName": "Gigafrog"
        }),
        new MapDataBase(29, <MapDataModel>{
            "enemy": "plank",
            "world": "Blunder Hills",
            "map": {
                "id": 29,
                "internalName": "ForestBOSS",
                "name": "End Of The Road"
            },
            "portalRequirements": [
                0
            ],
            "displayName": "Wode Board"
        }),
        new MapDataBase(30, <MapDataModel>{
            "enemy": "acorn",
            "world": "Blunder Hills",
            "map": {
                "id": 30,
                "internalName": "TreeInteriorD",
                "name": "The Roots"
            },
            "portalRequirements": [
                0
            ],
            "displayName": "Nutto"
        }),
        new MapDataBase(31, <MapDataModel>{
            "enemy": "mushW",
            "world": "Blunder Hills",
            "map": {
                "id": 31,
                "internalName": "TreeInteriorC",
                "name": "Where the Branches End"
            },
            "portalRequirements": [
                0
            ],
            "displayName": "Wood Mushroom"
        }),
        new MapDataBase(32, <MapDataModel>{
            "enemy": "Godshard",
            "world": "Blunder Hills",
            "map": {
                "id": 32,
                "internalName": "MininggF",
                "name": "Motherlode Pit"
            },
            "portalRequirements": [
                0
            ],
            "displayName": "Godshard"
        }),
        new MapDataBase(33, <MapDataModel>{
            "enemy": "Z",
            "world": "Blunder Hills",
            "map": {
                "id": 33,
                "internalName": "NOTHINGLOL",
                "name": "How Did u get here"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(34, <MapDataModel>{
            "enemy": "Z",
            "world": "Blunder Hills",
            "map": {
                "id": 34,
                "internalName": "Miningg1",
                "name": "Miningg1"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(35, <MapDataModel>{
            "enemy": "Z",
            "world": "Blunder Hills",
            "map": {
                "id": 35,
                "internalName": "Miningg2",
                "name": "Miningg2"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(36, <MapDataModel>{
            "enemy": "frogG",
            "world": "Blunder Hills",
            "map": {
                "id": 36,
                "internalName": "ColosseumA",
                "name": "Dewdrop Colosseum"
            },
            "portalRequirements": [
                0
            ],
            "displayName": "Frog"
        }),
        new MapDataBase(37, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Blunder Hills",
            "map": {
                "id": 37,
                "internalName": "JungleGAME",
                "name": "Spike Surprise"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(38, <MapDataModel>{
            "enemy": "poopD",
            "world": "Blunder Hills",
            "map": {
                "id": 38,
                "internalName": "SewerD",
                "name": "Meel's Crypt"
            },
            "portalRequirements": [
                0
            ],
            "displayName": "Boop"
        }),
        new MapDataBase(39, <MapDataModel>{
            "enemy": "frogG",
            "world": "Blunder Hills",
            "map": {
                "id": 39,
                "internalName": "GrasslandsE",
                "name": "Grandfrog's Backyard"
            },
            "portalRequirements": [
                0
            ],
            "displayName": "Frog"
        }),
        new MapDataBase(40, <MapDataModel>{
            "enemy": "frogG",
            "world": "Blunder Hills",
            "map": {
                "id": 40,
                "internalName": "Dungeon1",
                "name": "Grandfrog's Gazebo"
            },
            "portalRequirements": [
                0
            ],
            "displayName": "Frog"
        }),
        new MapDataBase(41, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Blunder Hills",
            "map": {
                "id": 41,
                "internalName": "GrasslandsF",
                "name": "Pet Park"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(42, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Blunder Hills",
            "map": {
                "id": 42,
                "internalName": "GrasslandsG",
                "name": "Grand Owl Perch"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(43, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Blunder Hills",
            "map": {
                "id": 43,
                "internalName": "GrasslandsH",
                "name": "The Royal Castle"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(44, <MapDataModel>{
            "enemy": "Z",
            "world": "Blunder Hills",
            "map": {
                "id": 44,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(45, <MapDataModel>{
            "enemy": "Z",
            "world": "Blunder Hills",
            "map": {
                "id": 45,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(46, <MapDataModel>{
            "enemy": "Z",
            "world": "Blunder Hills",
            "map": {
                "id": 46,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(47, <MapDataModel>{
            "enemy": "Z",
            "world": "Blunder Hills",
            "map": {
                "id": 47,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(48, <MapDataModel>{
            "enemy": "Z",
            "world": "Blunder Hills",
            "map": {
                "id": 48,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(49, <MapDataModel>{
            "enemy": "Z",
            "world": "Blunder Hills",
            "map": {
                "id": 49,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(50, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 50,
                "internalName": "zDesertaTown",
                "name": "YumYum Grotto"
            },
            "portalRequirements": [
                1,
                0,
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(51, <MapDataModel>{
            "enemy": "jarSand",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 51,
                "internalName": "zDesertCalmA",
                "name": "Jar Bridge"
            },
            "portalRequirements": [
                100
            ],
            "displayName": "Sandy Pot"
        }),
        new MapDataBase(52, <MapDataModel>{
            "enemy": "mimicA",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 52,
                "internalName": "zDesertCalmB",
                "name": "The Mimic Hole"
            },
            "portalRequirements": [
                120,
                1000
            ],
            "displayName": "Mimic"
        }),
        new MapDataBase(53, <MapDataModel>{
            "enemy": "crabcake",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 53,
                "internalName": "zDesertCalmC",
                "name": "Dessert Dunes"
            },
            "portalRequirements": [
                150
            ],
            "displayName": "Crabcake"
        }),
        new MapDataBase(54, <MapDataModel>{
            "enemy": "FishSmall",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 54,
                "internalName": "zFishingA",
                "name": "Salty Shores"
            },
            "portalRequirements": [
                15
            ],
            "displayName": "Small Fish"
        }),
        new MapDataBase(55, <MapDataModel>{
            "enemy": "FishSmall",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 55,
                "internalName": "zFishingB",
                "name": "Faraway Piers"
            },
            "portalRequirements": [
                30
            ],
            "displayName": "Small Fish"
        }),
        new MapDataBase(56, <MapDataModel>{
            "enemy": "Filler",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 56,
                "internalName": "Filler",
                "name": "Filler"
            },
            "portalRequirements": [
                30
            ],
            "displayName": undefined
        }),
        new MapDataBase(57, <MapDataModel>{
            "enemy": "coconut",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 57,
                "internalName": "zDesertMildA",
                "name": "The Grandioso Canyon"
            },
            "portalRequirements": [
                200
            ],
            "displayName": "Mafioso"
        }),
        new MapDataBase(58, <MapDataModel>{
            "enemy": "sandcastle",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 58,
                "internalName": "zDesertMildB",
                "name": "Shifty Sandbox"
            },
            "portalRequirements": [
                250
            ],
            "displayName": "Sand Castle"
        }),
        new MapDataBase(59, <MapDataModel>{
            "enemy": "pincermin",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 59,
                "internalName": "zDesertMildC",
                "name": "Pincer Plateau"
            },
            "portalRequirements": [
                300
            ],
            "displayName": "Pincermin"
        }),
        new MapDataBase(60, <MapDataModel>{
            "enemy": "potato",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 60,
                "internalName": "zDesertMildD",
                "name": "Slamabam Straightaway"
            },
            "portalRequirements": [
                500,
                0
            ],
            "displayName": "Mashed Potato"
        }),
        new MapDataBase(61, <MapDataModel>{
            "enemy": "FishMed",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 61,
                "internalName": "zFishingC",
                "name": "Deepwater Docks"
            },
            "portalRequirements": [
                30
            ],
            "displayName": "Medium Fish"
        }),
        new MapDataBase(62, <MapDataModel>{
            "enemy": "steak",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 62,
                "internalName": "zDesertNightA",
                "name": "The Ring"
            },
            "portalRequirements": [
                1000
            ],
            "displayName": "Tyson"
        }),
        new MapDataBase(63, <MapDataModel>{
            "enemy": "moonman",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 63,
                "internalName": "zDesertNightB",
                "name": "Up Up Down Down"
            },
            "portalRequirements": [
                2000
            ],
            "displayName": "Moonmoon"
        }),
        new MapDataBase(64, <MapDataModel>{
            "enemy": "sandgiant",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 64,
                "internalName": "zDesertNightC",
                "name": "Sands of Time"
            },
            "portalRequirements": [
                3000
            ],
            "displayName": "Sand Giant"
        }),
        new MapDataBase(65, <MapDataModel>{
            "enemy": "snailZ",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 65,
                "internalName": "zDesertNightD",
                "name": "Djonnuttown"
            },
            "portalRequirements": [
                1
            ],
            "displayName": "Snelbie"
        }),
        new MapDataBase(66, <MapDataModel>{
            "enemy": "snailZ",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 66,
                "internalName": "zDesertNightZboss",
                "name": "Efaunt's Tomb"
            },
            "portalRequirements": [
                0
            ],
            "displayName": "Snelbie"
        }),
        new MapDataBase(67, <MapDataModel>{
            "enemy": "Bug2",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 67,
                "internalName": "zDesertCavernA",
                "name": "Bandit Bob's Hideout"
            },
            "portalRequirements": [
                0
            ],
            "displayName": "Butterflies"
        }),
        new MapDataBase(68, <MapDataModel>{
            "enemy": "mimicA",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 68,
                "internalName": "ColosseumB",
                "name": "Sandstone Colosseum"
            },
            "portalRequirements": [
                0
            ],
            "displayName": "Mimic"
        }),
        new MapDataBase(69, <MapDataModel>{
            "enemy": "sandgiant",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 69,
                "internalName": "zDesertMummy",
                "name": "Mummy Memorial"
            },
            "portalRequirements": [
                0
            ],
            "displayName": "Sand Giant"
        }),
        new MapDataBase(70, <MapDataModel>{
            "enemy": "mimicA",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 70,
                "internalName": "zDesertCavernB",
                "name": "Heaty Hole"
            },
            "portalRequirements": [
                0
            ],
            "displayName": "Mimic"
        }),
        new MapDataBase(71, <MapDataModel>{
            "enemy": "mimicA",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 71,
                "internalName": "Dungeon2",
                "name": "Gravel Tomb"
            },
            "portalRequirements": [
                0
            ],
            "displayName": "Mimic"
        }),
        new MapDataBase(72, <MapDataModel>{
            "enemy": "FishMed",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 72,
                "internalName": "zFishingD",
                "name": "YumYum Islands"
            },
            "portalRequirements": [
                0
            ],
            "displayName": "Medium Fish"
        }),
        new MapDataBase(73, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 73,
                "internalName": "zDesertCalmD",
                "name": "The Oasis"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(74, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 74,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(75, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 75,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(76, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 76,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(77, <MapDataModel>{
            "enemy": "Z",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 77,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(78, <MapDataModel>{
            "enemy": "Z",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 78,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(79, <MapDataModel>{
            "enemy": "Z",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 79,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(80, <MapDataModel>{
            "enemy": "Z",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 80,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(81, <MapDataModel>{
            "enemy": "Z",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 81,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(82, <MapDataModel>{
            "enemy": "Z",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 82,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(83, <MapDataModel>{
            "enemy": "Z",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 83,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(84, <MapDataModel>{
            "enemy": "Z",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 84,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(85, <MapDataModel>{
            "enemy": "Z",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 85,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(86, <MapDataModel>{
            "enemy": "Z",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 86,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(87, <MapDataModel>{
            "enemy": "Z",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 87,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(88, <MapDataModel>{
            "enemy": "Z",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 88,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(89, <MapDataModel>{
            "enemy": "Z",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 89,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(90, <MapDataModel>{
            "enemy": "Z",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 90,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(91, <MapDataModel>{
            "enemy": "Z",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 91,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(92, <MapDataModel>{
            "enemy": "Z",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 92,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(93, <MapDataModel>{
            "enemy": "Z",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 93,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(94, <MapDataModel>{
            "enemy": "Z",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 94,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(95, <MapDataModel>{
            "enemy": "Z",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 95,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(96, <MapDataModel>{
            "enemy": "Z",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 96,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(97, <MapDataModel>{
            "enemy": "Z",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 97,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(98, <MapDataModel>{
            "enemy": "Z",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 98,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(99, <MapDataModel>{
            "enemy": "Z",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 99,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(100, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Frostbite Tundra",
            "map": {
                "id": 100,
                "internalName": "ySnowaTown",
                "name": "Frostbite Towndra"
            },
            "portalRequirements": [
                1,
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(101, <MapDataModel>{
            "enemy": "sheep",
            "world": "Frostbite Tundra",
            "map": {
                "id": 101,
                "internalName": "ySnowA1",
                "name": "Steep Sheep Ledge"
            },
            "portalRequirements": [
                1000
            ],
            "displayName": "Sheepie"
        }),
        new MapDataBase(102, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Frostbite Tundra",
            "map": {
                "id": 102,
                "internalName": "ySnowZ1",
                "name": "Trappers Folley"
            },
            "portalRequirements": [
                4000
            ],
            "displayName": undefined
        }),
        new MapDataBase(103, <MapDataModel>{
            "enemy": "flake",
            "world": "Frostbite Tundra",
            "map": {
                "id": 103,
                "internalName": "ySnowA2",
                "name": "Snowfield Outskirts"
            },
            "portalRequirements": [
                2000
            ],
            "displayName": "Frost Flake"
        }),
        new MapDataBase(104, <MapDataModel>{
            "enemy": "stache",
            "world": "Frostbite Tundra",
            "map": {
                "id": 104,
                "internalName": "ySnowA3",
                "name": "The Stache Split"
            },
            "portalRequirements": [
                3000,
                100000
            ],
            "displayName": "Sir Stache"
        }),
        new MapDataBase(105, <MapDataModel>{
            "enemy": "bloque",
            "world": "Frostbite Tundra",
            "map": {
                "id": 105,
                "internalName": "ySnowB1",
                "name": "Refrigeration Station"
            },
            "portalRequirements": [
                4000
            ],
            "displayName": "Bloque"
        }),
        new MapDataBase(106, <MapDataModel>{
            "enemy": "mamoth",
            "world": "Frostbite Tundra",
            "map": {
                "id": 106,
                "internalName": "ySnowB2",
                "name": "Mamooooth Mountain"
            },
            "portalRequirements": [
                6000
            ],
            "displayName": "Mamooth"
        }),
        new MapDataBase(107, <MapDataModel>{
            "enemy": "snowball",
            "world": "Frostbite Tundra",
            "map": {
                "id": 107,
                "internalName": "ySnowB3",
                "name": "Rollin' Tundra"
            },
            "portalRequirements": [
                8000
            ],
            "displayName": "Snowman"
        }),
        new MapDataBase(108, <MapDataModel>{
            "enemy": "penguin",
            "world": "Frostbite Tundra",
            "map": {
                "id": 108,
                "internalName": "ySnowB4",
                "name": "Signature Slopes"
            },
            "portalRequirements": [
                11000
            ],
            "displayName": "Penguin"
        }),
        new MapDataBase(109, <MapDataModel>{
            "enemy": "thermostat",
            "world": "Frostbite Tundra",
            "map": {
                "id": 109,
                "internalName": "ySnowB5",
                "name": "Thermonuclear Climb"
            },
            "portalRequirements": [
                15000
            ],
            "displayName": "Thermister"
        }),
        new MapDataBase(110, <MapDataModel>{
            "enemy": "glass",
            "world": "Frostbite Tundra",
            "map": {
                "id": 110,
                "internalName": "ySnowC1",
                "name": "Waterlogged Entrance"
            },
            "portalRequirements": [
                18000
            ],
            "displayName": "Quenchie"
        }),
        new MapDataBase(111, <MapDataModel>{
            "enemy": "snakeB",
            "world": "Frostbite Tundra",
            "map": {
                "id": 111,
                "internalName": "ySnowC2",
                "name": "Cryo Catacombs"
            },
            "portalRequirements": [
                22000
            ],
            "displayName": "Cryosnake"
        }),
        new MapDataBase(112, <MapDataModel>{
            "enemy": "speaker",
            "world": "Frostbite Tundra",
            "map": {
                "id": 112,
                "internalName": "ySnowC3",
                "name": "Overpass of Sound"
            },
            "portalRequirements": [
                35000
            ],
            "displayName": "Bop Box"
        }),
        new MapDataBase(113, <MapDataModel>{
            "enemy": "eye",
            "world": "Frostbite Tundra",
            "map": {
                "id": 113,
                "internalName": "ySnowC4",
                "name": "Crystal Basecamp"
            },
            "portalRequirements": [
                120000
            ],
            "displayName": "Neyeptune"
        }),
        new MapDataBase(114, <MapDataModel>{
            "enemy": "eye",
            "world": "Frostbite Tundra",
            "map": {
                "id": 114,
                "internalName": "ySnowCBOSS",
                "name": "Chizoar's Cavern"
            },
            "portalRequirements": [
                1000
            ],
            "displayName": "Neyeptune"
        }),
        new MapDataBase(115, <MapDataModel>{
            "enemy": "flake",
            "world": "Frostbite Tundra",
            "map": {
                "id": 115,
                "internalName": "ColosseumC",
                "name": "Coldsnap Colosseum"
            },
            "portalRequirements": [
                1000
            ],
            "displayName": "Frost Flake"
        }),
        new MapDataBase(116, <MapDataModel>{
            "enemy": "ram",
            "world": "Frostbite Tundra",
            "map": {
                "id": 116,
                "internalName": "ySnowD1",
                "name": "Wam Wonderland"
            },
            "portalRequirements": [
                250000
            ],
            "displayName": "Dedotated Ram"
        }),
        new MapDataBase(117, <MapDataModel>{
            "enemy": "skele2",
            "world": "Frostbite Tundra",
            "map": {
                "id": 117,
                "internalName": "ySnowD2",
                "name": "Hell Hath Frozen Over"
            },
            "portalRequirements": [
                0
            ],
            "displayName": "Bloodbone"
        }),
        new MapDataBase(118, <MapDataModel>{
            "enemy": "sheep",
            "world": "Frostbite Tundra",
            "map": {
                "id": 118,
                "internalName": "ySnowA4",
                "name": "Inside the Igloo"
            },
            "portalRequirements": [
                0
            ],
            "displayName": "Sheepie"
        }),
        new MapDataBase(119, <MapDataModel>{
            "enemy": "sheep",
            "world": "Frostbite Tundra",
            "map": {
                "id": 119,
                "internalName": "Dungeon3",
                "name": "Igloo's Basement"
            },
            "portalRequirements": [
                0
            ],
            "displayName": "Sheepie"
        }),
        new MapDataBase(120, <MapDataModel>{
            "enemy": "ram",
            "world": "Frostbite Tundra",
            "map": {
                "id": 120,
                "internalName": "ySnowD3",
                "name": "Equinox Valley"
            },
            "portalRequirements": [
                0
            ],
            "displayName": "Dedotated Ram"
        }),
        new MapDataBase(121, <MapDataModel>{
            "enemy": "Z",
            "world": "Frostbite Tundra",
            "map": {
                "id": 121,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(122, <MapDataModel>{
            "enemy": "Z",
            "world": "Frostbite Tundra",
            "map": {
                "id": 122,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(123, <MapDataModel>{
            "enemy": "Z",
            "world": "Frostbite Tundra",
            "map": {
                "id": 123,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(124, <MapDataModel>{
            "enemy": "Z",
            "world": "Frostbite Tundra",
            "map": {
                "id": 124,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(125, <MapDataModel>{
            "enemy": "Z",
            "world": "Frostbite Tundra",
            "map": {
                "id": 125,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(126, <MapDataModel>{
            "enemy": "Z",
            "world": "Frostbite Tundra",
            "map": {
                "id": 126,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(127, <MapDataModel>{
            "enemy": "Z",
            "world": "Frostbite Tundra",
            "map": {
                "id": 127,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(128, <MapDataModel>{
            "enemy": "Z",
            "world": "Frostbite Tundra",
            "map": {
                "id": 128,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(129, <MapDataModel>{
            "enemy": "Z",
            "world": "Frostbite Tundra",
            "map": {
                "id": 129,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(130, <MapDataModel>{
            "enemy": "Z",
            "world": "Frostbite Tundra",
            "map": {
                "id": 130,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(131, <MapDataModel>{
            "enemy": "Z",
            "world": "Frostbite Tundra",
            "map": {
                "id": 131,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(132, <MapDataModel>{
            "enemy": "Z",
            "world": "Frostbite Tundra",
            "map": {
                "id": 132,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(133, <MapDataModel>{
            "enemy": "Z",
            "world": "Frostbite Tundra",
            "map": {
                "id": 133,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(134, <MapDataModel>{
            "enemy": "Z",
            "world": "Frostbite Tundra",
            "map": {
                "id": 134,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(135, <MapDataModel>{
            "enemy": "Z",
            "world": "Frostbite Tundra",
            "map": {
                "id": 135,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(136, <MapDataModel>{
            "enemy": "Z",
            "world": "Frostbite Tundra",
            "map": {
                "id": 136,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(137, <MapDataModel>{
            "enemy": "Z",
            "world": "Frostbite Tundra",
            "map": {
                "id": 137,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(138, <MapDataModel>{
            "enemy": "Z",
            "world": "Frostbite Tundra",
            "map": {
                "id": 138,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(139, <MapDataModel>{
            "enemy": "Z",
            "world": "Frostbite Tundra",
            "map": {
                "id": 139,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(140, <MapDataModel>{
            "enemy": "Z",
            "world": "Frostbite Tundra",
            "map": {
                "id": 140,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(141, <MapDataModel>{
            "enemy": "Z",
            "world": "Frostbite Tundra",
            "map": {
                "id": 141,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(142, <MapDataModel>{
            "enemy": "Z",
            "world": "Frostbite Tundra",
            "map": {
                "id": 142,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(143, <MapDataModel>{
            "enemy": "Z",
            "world": "Frostbite Tundra",
            "map": {
                "id": 143,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(144, <MapDataModel>{
            "enemy": "Z",
            "world": "Frostbite Tundra",
            "map": {
                "id": 144,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(145, <MapDataModel>{
            "enemy": "Z",
            "world": "Frostbite Tundra",
            "map": {
                "id": 145,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(146, <MapDataModel>{
            "enemy": "Z",
            "world": "Frostbite Tundra",
            "map": {
                "id": 146,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(147, <MapDataModel>{
            "enemy": "Z",
            "world": "Frostbite Tundra",
            "map": {
                "id": 147,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(148, <MapDataModel>{
            "enemy": "Z",
            "world": "Frostbite Tundra",
            "map": {
                "id": 148,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(149, <MapDataModel>{
            "enemy": "Z",
            "world": "Frostbite Tundra",
            "map": {
                "id": 149,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(150, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Hyperion Nebula",
            "map": {
                "id": 150,
                "internalName": "xSpaceaaTown",
                "name": "Outer World Town"
            },
            "portalRequirements": [
                1,
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(151, <MapDataModel>{
            "enemy": "mushP",
            "world": "Hyperion Nebula",
            "map": {
                "id": 151,
                "internalName": "xSpaceA1",
                "name": "Spaceway Raceway"
            },
            "portalRequirements": [
                5000
            ],
            "displayName": "Purp Mushroom"
        }),
        new MapDataBase(152, <MapDataModel>{
            "enemy": "w4a2",
            "world": "Hyperion Nebula",
            "map": {
                "id": 152,
                "internalName": "xSpaceA2",
                "name": "TV Outpost"
            },
            "portalRequirements": [
                12000
            ],
            "displayName": "TV"
        }),
        new MapDataBase(153, <MapDataModel>{
            "enemy": "w4a3",
            "world": "Hyperion Nebula",
            "map": {
                "id": 153,
                "internalName": "xSpaceA3",
                "name": "Donut Drive-In"
            },
            "portalRequirements": [
                18000
            ],
            "displayName": "Donut"
        }),
        new MapDataBase(154, <MapDataModel>{
            "enemy": "demonP",
            "world": "Hyperion Nebula",
            "map": {
                "id": 154,
                "internalName": "xSpaceA4",
                "name": "Outskirts of Fallstar Isle"
            },
            "portalRequirements": [
                25000
            ],
            "displayName": "Demon Genie"
        }),
        new MapDataBase(155, <MapDataModel>{
            "enemy": "w4b2",
            "world": "Hyperion Nebula",
            "map": {
                "id": 155,
                "internalName": "xSpaceB1",
                "name": "Mountainous Deugh"
            },
            "portalRequirements": [
                40000
            ],
            "displayName": "Soda Can"
        }),
        new MapDataBase(156, <MapDataModel>{
            "enemy": "w4b1",
            "world": "Hyperion Nebula",
            "map": {
                "id": 156,
                "internalName": "xSpaceB2",
                "name": "Wurm Highway"
            },
            "portalRequirements": [
                60000
            ],
            "displayName": "Flying Worm"
        }),
        new MapDataBase(157, <MapDataModel>{
            "enemy": "w4b3",
            "world": "Hyperion Nebula",
            "map": {
                "id": 157,
                "internalName": "xSpaceB3",
                "name": "Jelly Cube Bridge"
            },
            "portalRequirements": [
                90000
            ],
            "displayName": "Gelatinous Cuboid"
        }),
        new MapDataBase(158, <MapDataModel>{
            "enemy": "w4b4",
            "world": "Hyperion Nebula",
            "map": {
                "id": 158,
                "internalName": "xSpaceB4",
                "name": "Cocoa Tunnel"
            },
            "portalRequirements": [
                120000
            ],
            "displayName": "Choccie"
        }),
        new MapDataBase(159, <MapDataModel>{
            "enemy": "w4b5",
            "world": "Hyperion Nebula",
            "map": {
                "id": 159,
                "internalName": "xSpaceB5",
                "name": "Standstill Plains"
            },
            "portalRequirements": [
                150000
            ],
            "displayName": "Biggole Wurm"
        }),
        new MapDataBase(160, <MapDataModel>{
            "enemy": "w4c1",
            "world": "Hyperion Nebula",
            "map": {
                "id": 160,
                "internalName": "xSpaceC1",
                "name": "Shelled Shores"
            },
            "portalRequirements": [
                190000
            ],
            "displayName": "Clammie"
        }),
        new MapDataBase(161, <MapDataModel>{
            "enemy": "w4c2",
            "world": "Hyperion Nebula",
            "map": {
                "id": 161,
                "internalName": "xSpaceC2",
                "name": "The Untraveled Octopath"
            },
            "portalRequirements": [
                250000
            ],
            "displayName": "Octodar"
        }),
        new MapDataBase(162, <MapDataModel>{
            "enemy": "w4c3",
            "world": "Hyperion Nebula",
            "map": {
                "id": 162,
                "internalName": "xSpaceC3",
                "name": "Flamboyant Bayou"
            },
            "portalRequirements": [
                300000
            ],
            "displayName": "Flombeige"
        }),
        new MapDataBase(163, <MapDataModel>{
            "enemy": "w4c4",
            "world": "Hyperion Nebula",
            "map": {
                "id": 163,
                "internalName": "xSpaceC4",
                "name": "Enclave of Eyes"
            },
            "portalRequirements": [
                350000
            ],
            "displayName": "Stilted Seeker"
        }),
        new MapDataBase(164, <MapDataModel>{
            "enemy": "mushP",
            "world": "Hyperion Nebula",
            "map": {
                "id": 164,
                "internalName": "ColosseumD",
                "name": "Astro Colosseum"
            },
            "portalRequirements": [
                250
            ],
            "displayName": "Purp Mushroom"
        }),
        new MapDataBase(165, <MapDataModel>{
            "enemy": "w4c4",
            "world": "Hyperion Nebula",
            "map": {
                "id": 165,
                "internalName": "xSpaceCBOSS",
                "name": "Enclave a la Troll"
            },
            "portalRequirements": [
                700
            ],
            "displayName": "Stilted Seeker"
        }),
        new MapDataBase(166, <MapDataModel>{
            "enemy": "riftAll",
            "world": "Hyperion Nebula",
            "map": {
                "id": 166,
                "internalName": "xSpaceRift",
                "name": "The Rift"
            },
            "portalRequirements": [
                100
            ],
            "displayName": "The Rift"
        }),
        new MapDataBase(167, <MapDataModel>{
            "enemy": "Z",
            "world": "Hyperion Nebula",
            "map": {
                "id": 167,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(168, <MapDataModel>{
            "enemy": "Z",
            "world": "Hyperion Nebula",
            "map": {
                "id": 168,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(169, <MapDataModel>{
            "enemy": "Z",
            "world": "Hyperion Nebula",
            "map": {
                "id": 169,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(170, <MapDataModel>{
            "enemy": "Z",
            "world": "Hyperion Nebula",
            "map": {
                "id": 170,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(171, <MapDataModel>{
            "enemy": "Z",
            "world": "Hyperion Nebula",
            "map": {
                "id": 171,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(172, <MapDataModel>{
            "enemy": "Z",
            "world": "Hyperion Nebula",
            "map": {
                "id": 172,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(173, <MapDataModel>{
            "enemy": "Z",
            "world": "Hyperion Nebula",
            "map": {
                "id": 173,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(174, <MapDataModel>{
            "enemy": "Z",
            "world": "Hyperion Nebula",
            "map": {
                "id": 174,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(175, <MapDataModel>{
            "enemy": "Z",
            "world": "Hyperion Nebula",
            "map": {
                "id": 175,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(176, <MapDataModel>{
            "enemy": "Z",
            "world": "Hyperion Nebula",
            "map": {
                "id": 176,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(177, <MapDataModel>{
            "enemy": "Z",
            "world": "Hyperion Nebula",
            "map": {
                "id": 177,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(178, <MapDataModel>{
            "enemy": "Z",
            "world": "Hyperion Nebula",
            "map": {
                "id": 178,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(179, <MapDataModel>{
            "enemy": "Z",
            "world": "Hyperion Nebula",
            "map": {
                "id": 179,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(180, <MapDataModel>{
            "enemy": "Z",
            "world": "Hyperion Nebula",
            "map": {
                "id": 180,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(181, <MapDataModel>{
            "enemy": "Z",
            "world": "Hyperion Nebula",
            "map": {
                "id": 181,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(182, <MapDataModel>{
            "enemy": "Z",
            "world": "Hyperion Nebula",
            "map": {
                "id": 182,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(183, <MapDataModel>{
            "enemy": "Z",
            "world": "Hyperion Nebula",
            "map": {
                "id": 183,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(184, <MapDataModel>{
            "enemy": "Z",
            "world": "Hyperion Nebula",
            "map": {
                "id": 184,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(185, <MapDataModel>{
            "enemy": "Z",
            "world": "Hyperion Nebula",
            "map": {
                "id": 185,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(186, <MapDataModel>{
            "enemy": "Z",
            "world": "Hyperion Nebula",
            "map": {
                "id": 186,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(187, <MapDataModel>{
            "enemy": "Z",
            "world": "Hyperion Nebula",
            "map": {
                "id": 187,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(188, <MapDataModel>{
            "enemy": "Z",
            "world": "Hyperion Nebula",
            "map": {
                "id": 188,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(189, <MapDataModel>{
            "enemy": "Z",
            "world": "Hyperion Nebula",
            "map": {
                "id": 189,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(190, <MapDataModel>{
            "enemy": "Z",
            "world": "Hyperion Nebula",
            "map": {
                "id": 190,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(191, <MapDataModel>{
            "enemy": "Z",
            "world": "Hyperion Nebula",
            "map": {
                "id": 191,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(192, <MapDataModel>{
            "enemy": "Z",
            "world": "Hyperion Nebula",
            "map": {
                "id": 192,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(193, <MapDataModel>{
            "enemy": "Z",
            "world": "Hyperion Nebula",
            "map": {
                "id": 193,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(194, <MapDataModel>{
            "enemy": "Z",
            "world": "Hyperion Nebula",
            "map": {
                "id": 194,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(195, <MapDataModel>{
            "enemy": "Z",
            "world": "Hyperion Nebula",
            "map": {
                "id": 195,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(196, <MapDataModel>{
            "enemy": "Z",
            "world": "Hyperion Nebula",
            "map": {
                "id": 196,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(197, <MapDataModel>{
            "enemy": "Z",
            "world": "Hyperion Nebula",
            "map": {
                "id": 197,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(198, <MapDataModel>{
            "enemy": "Z",
            "world": "Hyperion Nebula",
            "map": {
                "id": 198,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(199, <MapDataModel>{
            "enemy": "Z",
            "world": "Hyperion Nebula",
            "map": {
                "id": 199,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(200, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 200,
                "internalName": "wLavaaTown",
                "name": "Magma Rivertown"
            },
            "portalRequirements": [
                1,
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(201, <MapDataModel>{
            "enemy": "w5a1",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 201,
                "internalName": "wLavaA1",
                "name": "Naut Sake Perimeter"
            },
            "portalRequirements": [
                15000
            ],
            "displayName": "Suggma"
        }),
        new MapDataBase(202, <MapDataModel>{
            "enemy": "w5a2",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 202,
                "internalName": "wLavaA2",
                "name": "Niagrilled Falls"
            },
            "portalRequirements": [
                25000
            ],
            "displayName": "Maccie"
        }),
        new MapDataBase(203, <MapDataModel>{
            "enemy": "w5a3",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 203,
                "internalName": "wLavaA3",
                "name": "The Killer Roundabout"
            },
            "portalRequirements": [
                40000
            ],
            "displayName": "Mister Brightside"
        }),
        new MapDataBase(204, <MapDataModel>{
            "enemy": "w5a4",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 204,
                "internalName": "wLavaA4",
                "name": "Cracker Jack Lake"
            },
            "portalRequirements": [
                50000
            ],
            "displayName": "Cheese Nub"
        }),
        new MapDataBase(205, <MapDataModel>{
            "enemy": "w5a5",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 205,
                "internalName": "wLavaA5",
                "name": "The Great Molehill"
            },
            "portalRequirements": [
                75000
            ],
            "displayName": "Stiltmole"
        }),
        new MapDataBase(206, <MapDataModel>{
            "enemy": "w5b1",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 206,
                "internalName": "wLavaB1",
                "name": "Erruption River"
            },
            "portalRequirements": [
                100000
            ],
            "displayName": "Molti"
        }),
        new MapDataBase(207, <MapDataModel>{
            "enemy": "w5b2",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 207,
                "internalName": "wLavaB2",
                "name": "Mount Doomish"
            },
            "portalRequirements": [
                200000
            ],
            "displayName": "Purgatory Stalker"
        }),
        new MapDataBase(208, <MapDataModel>{
            "enemy": "w5b3",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 208,
                "internalName": "wLavaB3",
                "name": "OJ Bay"
            },
            "portalRequirements": [
                300000
            ],
            "displayName": "Citringe"
        }),
        new MapDataBase(209, <MapDataModel>{
            "enemy": "w5b4",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 209,
                "internalName": "wLavaB4",
                "name": "Lampar Lake"
            },
            "portalRequirements": [
                450000
            ],
            "displayName": "Lampar"
        }),
        new MapDataBase(210, <MapDataModel>{
            "enemy": "w5b5",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 210,
                "internalName": "wLavaB5",
                "name": "Spitfire River"
            },
            "portalRequirements": [
                600000
            ],
            "displayName": "Fire Spirit"
        }),
        new MapDataBase(211, <MapDataModel>{
            "enemy": "w5b6",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 211,
                "internalName": "wLavaB6",
                "name": "Miner Mole Outskirts"
            },
            "portalRequirements": [
                1000000
            ],
            "displayName": "Biggole Mole"
        }),
        new MapDataBase(212, <MapDataModel>{
            "enemy": "w5c1",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 212,
                "internalName": "wLavaC1",
                "name": "Crawly Catacombs"
            },
            "portalRequirements": [
                3000000
            ],
            "displayName": "Crawler"
        }),
        new MapDataBase(213, <MapDataModel>{
            "enemy": "w5c2",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 213,
                "internalName": "wLavaC2",
                "name": "The Worm Nest"
            },
            "portalRequirements": [
                60000
            ],
            "displayName": "Tremor Wurm"
        }),
        new MapDataBase(214, <MapDataModel>{
            "enemy": "w5b6",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 214,
                "internalName": "wLavaCBOSS",
                "name": "KattleKruk's Volcano"
            },
            "portalRequirements": [
                100
            ],
            "displayName": "Biggole Mole"
        }),
        new MapDataBase(215, <MapDataModel>{
            "enemy": "w5a2",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 215,
                "internalName": "ColosseumE",
                "name": "Molten Colosseum"
            },
            "portalRequirements": [
                0
            ],
            "displayName": "Maccie"
        }),
        new MapDataBase(216, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 216,
                "internalName": "wLavaAhole",
                "name": "The Hole"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(217, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 217,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(218, <MapDataModel>{
            "enemy": "Z",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 218,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(219, <MapDataModel>{
            "enemy": "Z",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 219,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(220, <MapDataModel>{
            "enemy": "Z",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 220,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(221, <MapDataModel>{
            "enemy": "Z",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 221,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(222, <MapDataModel>{
            "enemy": "Z",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 222,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(223, <MapDataModel>{
            "enemy": "Z",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 223,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(224, <MapDataModel>{
            "enemy": "Z",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 224,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(225, <MapDataModel>{
            "enemy": "Z",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 225,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(226, <MapDataModel>{
            "enemy": "Z",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 226,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(227, <MapDataModel>{
            "enemy": "Z",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 227,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(228, <MapDataModel>{
            "enemy": "Z",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 228,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(229, <MapDataModel>{
            "enemy": "Z",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 229,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(230, <MapDataModel>{
            "enemy": "Z",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 230,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(231, <MapDataModel>{
            "enemy": "Z",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 231,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(232, <MapDataModel>{
            "enemy": "Z",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 232,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(233, <MapDataModel>{
            "enemy": "Z",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 233,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(234, <MapDataModel>{
            "enemy": "Z",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 234,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(235, <MapDataModel>{
            "enemy": "Z",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 235,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(236, <MapDataModel>{
            "enemy": "Z",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 236,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(237, <MapDataModel>{
            "enemy": "Z",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 237,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(238, <MapDataModel>{
            "enemy": "Z",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 238,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(239, <MapDataModel>{
            "enemy": "Z",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 239,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(240, <MapDataModel>{
            "enemy": "Z",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 240,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(241, <MapDataModel>{
            "enemy": "Z",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 241,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(242, <MapDataModel>{
            "enemy": "Z",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 242,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(243, <MapDataModel>{
            "enemy": "Z",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 243,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(244, <MapDataModel>{
            "enemy": "Z",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 244,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(245, <MapDataModel>{
            "enemy": "Z",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 245,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(246, <MapDataModel>{
            "enemy": "Z",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 246,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(247, <MapDataModel>{
            "enemy": "Z",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 247,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(248, <MapDataModel>{
            "enemy": "Z",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 248,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(249, <MapDataModel>{
            "enemy": "Z",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 249,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(250, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Spirited Valley",
            "map": {
                "id": 250,
                "internalName": "vSpiritaTown",
                "name": "Spirit Village"
            },
            "portalRequirements": [
                1,
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(251, <MapDataModel>{
            "enemy": "w6a1",
            "world": "Spirited Valley",
            "map": {
                "id": 251,
                "internalName": "vSpiritA1",
                "name": "Gooble Goop Creek"
            },
            "portalRequirements": [
                30000
            ],
            "displayName": "Sprout Spirit"
        }),
        new MapDataBase(252, <MapDataModel>{
            "enemy": "w6a2",
            "world": "Spirited Valley",
            "map": {
                "id": 252,
                "internalName": "vSpiritA2",
                "name": "Picnic Bridgeways"
            },
            "portalRequirements": [
                50000
            ],
            "displayName": "Ricecake"
        }),
        new MapDataBase(253, <MapDataModel>{
            "enemy": "w6a3",
            "world": "Spirited Valley",
            "map": {
                "id": 253,
                "internalName": "vSpiritA3",
                "name": "Irrigation Station"
            },
            "portalRequirements": [
                100000
            ],
            "displayName": "River Spirit"
        }),
        new MapDataBase(254, <MapDataModel>{
            "enemy": "w6a4",
            "world": "Spirited Valley",
            "map": {
                "id": 254,
                "internalName": "vSpiritA4",
                "name": "Troll Playground"
            },
            "portalRequirements": [
                250000
            ],
            "displayName": "Baby Troll"
        }),
        new MapDataBase(255, <MapDataModel>{
            "enemy": "w6a5",
            "world": "Spirited Valley",
            "map": {
                "id": 255,
                "internalName": "vSpiritA5",
                "name": "Edge of the Valley"
            },
            "portalRequirements": [
                400000
            ],
            "displayName": "Woodlin Spirit"
        }),
        new MapDataBase(256, <MapDataModel>{
            "enemy": "w6b1",
            "world": "Spirited Valley",
            "map": {
                "id": 256,
                "internalName": "vSpiritB1",
                "name": "Bamboo Laboredge"
            },
            "portalRequirements": [
                1100000
            ],
            "displayName": "Bamboo Spirit"
        }),
        new MapDataBase(257, <MapDataModel>{
            "enemy": "w6b2",
            "world": "Spirited Valley",
            "map": {
                "id": 257,
                "internalName": "vSpiritB2",
                "name": "Lightway Path"
            },
            "portalRequirements": [
                3200000
            ],
            "displayName": "Lantern Spirit"
        }),
        new MapDataBase(258, <MapDataModel>{
            "enemy": "w6b3",
            "world": "Spirited Valley",
            "map": {
                "id": 258,
                "internalName": "vSpiritB3",
                "name": "Troll Broodnest"
            },
            "portalRequirements": [
                8000000
            ],
            "displayName": "Mama Troll"
        }),
        new MapDataBase(259, <MapDataModel>{
            "enemy": "w6b4",
            "world": "Spirited Valley",
            "map": {
                "id": 259,
                "internalName": "vSpiritB4",
                "name": "Above the Clouds"
            },
            "portalRequirements": [
                12000000
            ],
            "displayName": "Leek Spirit"
        }),
        new MapDataBase(260, <MapDataModel>{
            "enemy": "w6c1",
            "world": "Spirited Valley",
            "map": {
                "id": 260,
                "internalName": "vSpiritC1",
                "name": "Sleepy Skyline"
            },
            "portalRequirements": [
                25000000
            ],
            "displayName": "Ceramic Spirit"
        }),
        new MapDataBase(261, <MapDataModel>{
            "enemy": "w6c2",
            "world": "Spirited Valley",
            "map": {
                "id": 261,
                "internalName": "vSpiritC2",
                "name": "Dozey Dogpark"
            },
            "portalRequirements": [
                70000000
            ],
            "displayName": "Skydoggie Spirit"
        }),
        new MapDataBase(262, <MapDataModel>{
            "enemy": "w6d1",
            "world": "Spirited Valley",
            "map": {
                "id": 262,
                "internalName": "vSpiritD1",
                "name": "Yolkrock Basin"
            },
            "portalRequirements": [
                100000000
            ],
            "displayName": "Royal Egg"
        }),
        new MapDataBase(263, <MapDataModel>{
            "enemy": "w6d2",
            "world": "Spirited Valley",
            "map": {
                "id": 263,
                "internalName": "vSpiritD2",
                "name": "Chieftain Stairway"
            },
            "portalRequirements": [
                150000000
            ],
            "displayName": "Minichief Spirit"
        }),
        new MapDataBase(264, <MapDataModel>{
            "enemy": "w6d3",
            "world": "Spirited Valley",
            "map": {
                "id": 264,
                "internalName": "vSpiritD3",
                "name": "Emperor's Castle Doorstep"
            },
            "portalRequirements": [
                100
            ],
            "displayName": "Samurai Guardian"
        }),
        new MapDataBase(265, <MapDataModel>{
            "enemy": "w6a2",
            "world": "Spirited Valley",
            "map": {
                "id": 265,
                "internalName": "ColosseumF",
                "name": "Whimsical Colosseum"
            },
            "portalRequirements": [
                0
            ],
            "displayName": "Ricecake"
        }),
        new MapDataBase(266, <MapDataModel>{
            "enemy": "w6d3",
            "world": "Spirited Valley",
            "map": {
                "id": 266,
                "internalName": "vSpiritCBOSS",
                "name": "Emperor's Castle"
            },
            "portalRequirements": [
                0
            ],
            "displayName": "Samurai Guardian"
        }),
        new MapDataBase(267, <MapDataModel>{
            "enemy": "Z",
            "world": "Spirited Valley",
            "map": {
                "id": 267,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(268, <MapDataModel>{
            "enemy": "Z",
            "world": "Spirited Valley",
            "map": {
                "id": 268,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(269, <MapDataModel>{
            "enemy": "Z",
            "world": "Spirited Valley",
            "map": {
                "id": 269,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(270, <MapDataModel>{
            "enemy": "Z",
            "world": "Spirited Valley",
            "map": {
                "id": 270,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(271, <MapDataModel>{
            "enemy": "Z",
            "world": "Spirited Valley",
            "map": {
                "id": 271,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(272, <MapDataModel>{
            "enemy": "Z",
            "world": "Spirited Valley",
            "map": {
                "id": 272,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(273, <MapDataModel>{
            "enemy": "Z",
            "world": "Spirited Valley",
            "map": {
                "id": 273,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(274, <MapDataModel>{
            "enemy": "Z",
            "world": "Spirited Valley",
            "map": {
                "id": 274,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(275, <MapDataModel>{
            "enemy": "Z",
            "world": "Spirited Valley",
            "map": {
                "id": 275,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(276, <MapDataModel>{
            "enemy": "Z",
            "world": "Spirited Valley",
            "map": {
                "id": 276,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(277, <MapDataModel>{
            "enemy": "Z",
            "world": "Spirited Valley",
            "map": {
                "id": 277,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(278, <MapDataModel>{
            "enemy": "Z",
            "world": "Spirited Valley",
            "map": {
                "id": 278,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(279, <MapDataModel>{
            "enemy": "Z",
            "world": "Spirited Valley",
            "map": {
                "id": 279,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(280, <MapDataModel>{
            "enemy": "Z",
            "world": "Spirited Valley",
            "map": {
                "id": 280,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(281, <MapDataModel>{
            "enemy": "Z",
            "world": "Spirited Valley",
            "map": {
                "id": 281,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(282, <MapDataModel>{
            "enemy": "Z",
            "world": "Spirited Valley",
            "map": {
                "id": 282,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(283, <MapDataModel>{
            "enemy": "Z",
            "world": "Spirited Valley",
            "map": {
                "id": 283,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(284, <MapDataModel>{
            "enemy": "Z",
            "world": "Spirited Valley",
            "map": {
                "id": 284,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(285, <MapDataModel>{
            "enemy": "Z",
            "world": "Spirited Valley",
            "map": {
                "id": 285,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(286, <MapDataModel>{
            "enemy": "Z",
            "world": "Spirited Valley",
            "map": {
                "id": 286,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(287, <MapDataModel>{
            "enemy": "Z",
            "world": "Spirited Valley",
            "map": {
                "id": 287,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(288, <MapDataModel>{
            "enemy": "Z",
            "world": "Spirited Valley",
            "map": {
                "id": 288,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(289, <MapDataModel>{
            "enemy": "Z",
            "world": "Spirited Valley",
            "map": {
                "id": 289,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(290, <MapDataModel>{
            "enemy": "Z",
            "world": "Spirited Valley",
            "map": {
                "id": 290,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(291, <MapDataModel>{
            "enemy": "Z",
            "world": "Spirited Valley",
            "map": {
                "id": 291,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(292, <MapDataModel>{
            "enemy": "Z",
            "world": "Spirited Valley",
            "map": {
                "id": 292,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(293, <MapDataModel>{
            "enemy": "Z",
            "world": "Spirited Valley",
            "map": {
                "id": 293,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(294, <MapDataModel>{
            "enemy": "Z",
            "world": "Spirited Valley",
            "map": {
                "id": 294,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(295, <MapDataModel>{
            "enemy": "Z",
            "world": "Spirited Valley",
            "map": {
                "id": 295,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(296, <MapDataModel>{
            "enemy": "Z",
            "world": "Spirited Valley",
            "map": {
                "id": 296,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(297, <MapDataModel>{
            "enemy": "Z",
            "world": "Spirited Valley",
            "map": {
                "id": 297,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(298, <MapDataModel>{
            "enemy": "Z",
            "world": "Spirited Valley",
            "map": {
                "id": 298,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(299, <MapDataModel>{
            "enemy": "Z",
            "world": "Spirited Valley",
            "map": {
                "id": 299,
                "internalName": "Z",
                "name": "Z"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(300, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 300,
                "internalName": "uAquaaTown",
                "name": "Shimmerfin Grove"
            },
            "portalRequirements": [
                1,
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(301, <MapDataModel>{
            "enemy": "w7a1",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 301,
                "internalName": "uAquaA1",
                "name": "Refraction Bend"
            },
            "portalRequirements": [
                100000
            ],
            "displayName": "Equinox Broadbass"
        }),
        new MapDataBase(302, <MapDataModel>{
            "enemy": "w7a2",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 302,
                "internalName": "uAquaA2",
                "name": "Doodle Reef"
            },
            "portalRequirements": [
                250000
            ],
            "displayName": "Doodlefish"
        }),
        new MapDataBase(303, <MapDataModel>{
            "enemy": "w7a3",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 303,
                "internalName": "uAquaA3",
                "name": "Seaweed Street"
            },
            "portalRequirements": [
                10000000,
                1500000
            ],
            "displayName": "Eamsy Earl"
        }),
        new MapDataBase(304, <MapDataModel>{
            "enemy": "w7a4",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 304,
                "internalName": "uAquaA4",
                "name": "Barnacle Curb"
            },
            "portalRequirements": [
                5000000
            ],
            "displayName": "Shellslug"
        }),
        new MapDataBase(305, <MapDataModel>{
            "enemy": "w7a5",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 305,
                "internalName": "uAquaA5",
                "name": "Balloon Bay"
            },
            "portalRequirements": [
                20000000,
                1000000
            ],
            "displayName": "Balloonfish"
        }),
        new MapDataBase(306, <MapDataModel>{
            "enemy": "w7a6",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 306,
                "internalName": "uAquaA6",
                "name": "The Clamworks"
            },
            "portalRequirements": [
                0
            ],
            "displayName": "Noble Clam"
        }),
        new MapDataBase(307, <MapDataModel>{
            "enemy": "w7a7",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 307,
                "internalName": "uAquaA7",
                "name": "Plastic Basin"
            },
            "portalRequirements": [
                250000000,
                20000000
            ],
            "displayName": "Litterfish"
        }),
        new MapDataBase(308, <MapDataModel>{
            "enemy": "w7a8",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 308,
                "internalName": "uAquaA8",
                "name": "Puffpuff Overpass"
            },
            "portalRequirements": [
                60000000
            ],
            "displayName": "Pufferblob"
        }),
        new MapDataBase(309, <MapDataModel>{
            "enemy": "w7a9",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 309,
                "internalName": "uAquaA9",
                "name": "Pinpoint Summit"
            },
            "portalRequirements": [
                0
            ],
            "displayName": "Demonblub"
        }),
        new MapDataBase(310, <MapDataModel>{
            "enemy": "w7a10",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 310,
                "internalName": "uAquaA10",
                "name": "Middle of Nowhere"
            },
            "portalRequirements": [
                500000000,
                75000000
            ],
            "displayName": "Spearfish"
        }),
        new MapDataBase(311, <MapDataModel>{
            "enemy": "w7a11",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 311,
                "internalName": "uAquaA11",
                "name": "Coralcave Outskirts"
            },
            "portalRequirements": [
                1000000000
            ],
            "displayName": "Coralcave Crab"
        }),
        new MapDataBase(312, <MapDataModel>{
            "enemy": "w7a12",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 312,
                "internalName": "uAquaA12",
                "name": "Coralcave Perimeter"
            },
            "portalRequirements": [
                0
            ],
            "displayName": "Coralcave Guardian"
        }),
        new MapDataBase(313, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 313,
                "internalName": "uAquaA13",
                "name": "Unused"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(314, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 314,
                "internalName": "uAquaA14",
                "name": "Unused"
            },
            "portalRequirements": [
                0
            ],
            "displayName": undefined
        }),
        new MapDataBase(315, <MapDataModel>{
            "enemy": "w7b1",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 315,
                "internalName": "uAquaB1",
                "name": "Deep End of the Koipond"
            },
            "portalRequirements": [
                2000000
            ],
            "displayName": "Trench Fish"
        }),
        new MapDataBase(316, <MapDataModel>{
            "enemy": "w7b2",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 316,
                "internalName": "uAquaB2",
                "name": "Minefield"
            },
            "portalRequirements": [
                6000000
            ],
            "displayName": "Boomy Mine"
        }),
        new MapDataBase(317, <MapDataModel>{
            "enemy": "w7b3",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 317,
                "internalName": "uAquaB3",
                "name": "Pirate Upper Deck"
            },
            "portalRequirements": [
                1000000000,
                40000000
            ],
            "displayName": "Pirate Underling"
        }),
        new MapDataBase(318, <MapDataModel>{
            "enemy": "w7b4",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 318,
                "internalName": "uAquaB4",
                "name": "Sushi Perimeter"
            },
            "portalRequirements": [
                60000000
            ],
            "displayName": "Eggroll"
        }),
        new MapDataBase(319, <MapDataModel>{
            "enemy": "w7b5",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 319,
                "internalName": "uAquaB5",
                "name": "Jellofish Fields"
            },
            "portalRequirements": [
                125000000
            ],
            "displayName": "Jellofish"
        }),
        new MapDataBase(320, <MapDataModel>{
            "enemy": "w7b6",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 320,
                "internalName": "uAquaB6",
                "name": "Where the Kelp Meets Trench"
            },
            "portalRequirements": [
                250000000
            ],
            "displayName": "Kelpfish"
        }),
        new MapDataBase(321, <MapDataModel>{
            "enemy": "w7b7",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 321,
                "internalName": "uAquaB7",
                "name": "Trench Precipice"
            },
            "portalRequirements": [
                350000000
            ],
            "displayName": "Mantaray"
        }),
        new MapDataBase(322, <MapDataModel>{
            "enemy": "w7b8",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 322,
                "internalName": "uAquaB8",
                "name": "The Glowing Underbelly"
            },
            "portalRequirements": [
                500000000
            ],
            "displayName": "Glowfish"
        }),
        new MapDataBase(323, <MapDataModel>{
            "enemy": "w7b9",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 323,
                "internalName": "uAquaB9",
                "name": "Ancient Fissure"
            },
            "portalRequirements": [
                750000000
            ],
            "displayName": "Ancientfish"
        }),
        new MapDataBase(324, <MapDataModel>{
            "enemy": "w7b10",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 324,
                "internalName": "uAquaB10",
                "name": "fillername"
            },
            "portalRequirements": [
                1000000000
            ],
            "displayName": "Magni Pufferfin"
        }),
        new MapDataBase(325, <MapDataModel>{
            "enemy": "w7b11",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 325,
                "internalName": "uAquaB11",
                "name": "Pirate Mess Hall"
            },
            "portalRequirements": [
                2000000000
            ],
            "displayName": "Pirate Deckhand"
        }),
        new MapDataBase(326, <MapDataModel>{
            "enemy": "w7b12",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 326,
                "internalName": "uAquaB12",
                "name": "Dreadnaught Chamber"
            },
            "portalRequirements": [
                0
            ],
            "displayName": "Dreadnaught Captain"
        })    
]
}
