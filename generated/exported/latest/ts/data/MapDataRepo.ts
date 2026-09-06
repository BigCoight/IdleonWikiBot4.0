import { GameText } from '../model/gameText';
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
                "name": new GameText("Blunder_Hills")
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
                "name": new GameText("Spore_Meadows")
            },
            "portalRequirements": [
                21
            ],
            "displayName": new GameText("Green_Mushroom")
        }),
        new MapDataBase(2, <MapDataModel>{
            "enemy": "frogG",
            "world": "Blunder Hills",
            "map": {
                "id": 2,
                "internalName": "GrasslandsB",
                "name": new GameText("Froggy_Fields")
            },
            "portalRequirements": [
                25
            ],
            "displayName": new GameText("Frog")
        }),
        new MapDataBase(3, <MapDataModel>{
            "enemy": "JungleZ",
            "world": "Blunder Hills",
            "map": {
                "id": 3,
                "internalName": "JungleZ",
                "name": new GameText("JungleZ")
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
                "name": new GameText("PlayerSelect")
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
                "name": new GameText("PlayerSelect")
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
                "name": new GameText("Tunnels_Entrance")
            },
            "portalRequirements": [
                10
            ],
            "displayName": new GameText("Copper")
        }),
        new MapDataBase(7, <MapDataModel>{
            "enemy": "Iron",
            "world": "Blunder Hills",
            "map": {
                "id": 7,
                "internalName": "MininggB",
                "name": new GameText("Freefall_Caverns")
            },
            "portalRequirements": [
                25,
                81
            ],
            "displayName": new GameText("Iron")
        }),
        new MapDataBase(8, <MapDataModel>{
            "enemy": "poopSmall",
            "world": "Blunder Hills",
            "map": {
                "id": 8,
                "internalName": "SewerA",
                "name": new GameText("Poopy_Sewers")
            },
            "portalRequirements": [
                20000
            ],
            "displayName": new GameText("Poop")
        }),
        new MapDataBase(9, <MapDataModel>{
            "enemy": "poopSmall",
            "world": "Blunder Hills",
            "map": {
                "id": 9,
                "internalName": "SewerC",
                "name": new GameText("The_Office")
            },
            "portalRequirements": [
                0
            ],
            "displayName": new GameText("Poop")
        }),
        new MapDataBase(10, <MapDataModel>{
            "enemy": "Plat",
            "world": "Blunder Hills",
            "map": {
                "id": 10,
                "internalName": "MininggC",
                "name": new GameText("The_Ol'_Straightaway")
            },
            "portalRequirements": [
                40
            ],
            "displayName": new GameText("Plat")
        }),
        new MapDataBase(11, <MapDataModel>{
            "enemy": "Void",
            "world": "Blunder Hills",
            "map": {
                "id": 11,
                "internalName": "MininggD",
                "name": new GameText("Echoing_Egress")
            },
            "portalRequirements": [
                50,
                60
            ],
            "displayName": new GameText("Void")
        }),
        new MapDataBase(12, <MapDataModel>{
            "enemy": "Starfire",
            "world": "Blunder Hills",
            "map": {
                "id": 12,
                "internalName": "MininggE",
                "name": new GameText("Slip_Slidy_Ledges")
            },
            "portalRequirements": [
                60
            ],
            "displayName": new GameText("Starfire")
        }),
        new MapDataBase(13, <MapDataModel>{
            "enemy": "branch",
            "world": "Blunder Hills",
            "map": {
                "id": 13,
                "internalName": "TreeInteriorA",
                "name": new GameText("The_Base_Of_The_Bark")
            },
            "portalRequirements": [
                2500,
                50000
            ],
            "displayName": new GameText("Walking_Stick")
        }),
        new MapDataBase(14, <MapDataModel>{
            "enemy": "beanG",
            "world": "Blunder Hills",
            "map": {
                "id": 14,
                "internalName": "GrasslandsC",
                "name": new GameText("Valley_Of_The_Beans")
            },
            "portalRequirements": [
                50,
                2000
            ],
            "displayName": new GameText("Bored_Bean")
        }),
        new MapDataBase(15, <MapDataModel>{
            "enemy": "ratB",
            "world": "Blunder Hills",
            "map": {
                "id": 15,
                "internalName": "SewerB",
                "name": new GameText("Rats_Nest")
            },
            "portalRequirements": [
                35000
            ],
            "displayName": new GameText("Rat")
        }),
        new MapDataBase(16, <MapDataModel>{
            "enemy": "slimeG",
            "world": "Blunder Hills",
            "map": {
                "id": 16,
                "internalName": "JungleA",
                "name": new GameText("Jungle_Perimeter")
            },
            "portalRequirements": [
                60,
                3000
            ],
            "displayName": new GameText("Slime")
        }),
        new MapDataBase(17, <MapDataModel>{
            "enemy": "mushR",
            "world": "Blunder Hills",
            "map": {
                "id": 17,
                "internalName": "GrasslandsD",
                "name": new GameText("Birch_Enclave")
            },
            "portalRequirements": [
                0
            ],
            "displayName": new GameText("Red_Mushroom")
        }),
        new MapDataBase(18, <MapDataModel>{
            "enemy": "acorn",
            "world": "Blunder Hills",
            "map": {
                "id": 18,
                "internalName": "TreeInteriorB",
                "name": new GameText("Hollowed_Trunk")
            },
            "portalRequirements": [
                5000
            ],
            "displayName": new GameText("Nutto")
        }),
        new MapDataBase(19, <MapDataModel>{
            "enemy": "snakeG",
            "world": "Blunder Hills",
            "map": {
                "id": 19,
                "internalName": "JungleB",
                "name": new GameText("Winding_Willows")
            },
            "portalRequirements": [
                90
            ],
            "displayName": new GameText("Baby_Boa")
        }),
        new MapDataBase(20, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Blunder Hills",
            "map": {
                "id": 20,
                "internalName": "TutorialA",
                "name": new GameText("TutorialA")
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
                "name": new GameText("TutorialB")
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
                "name": new GameText("TutorialC")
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
                "name": new GameText("TutorialD")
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
                "name": new GameText("Vegetable_Patch")
            },
            "portalRequirements": [
                120,
                2000
            ],
            "displayName": new GameText("Carrotman")
        }),
        new MapDataBase(25, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Blunder Hills",
            "map": {
                "id": 25,
                "internalName": "JungleX",
                "name": new GameText("JungleX")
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
                "name": new GameText("Forest_Outskirts")
            },
            "portalRequirements": [
                130
            ],
            "displayName": new GameText("Glublin")
        }),
        new MapDataBase(27, <MapDataModel>{
            "enemy": "plank",
            "world": "Blunder Hills",
            "map": {
                "id": 27,
                "internalName": "ForestB",
                "name": new GameText("Encroaching_Forest_Villas")
            },
            "portalRequirements": [
                30,
                4200
            ],
            "displayName": new GameText("Wode_Board")
        }),
        new MapDataBase(28, <MapDataModel>{
            "enemy": "frogBIG",
            "world": "Blunder Hills",
            "map": {
                "id": 28,
                "internalName": "ForestC",
                "name": new GameText("Tucked_Away")
            },
            "portalRequirements": [
                0
            ],
            "displayName": new GameText("Gigafrog")
        }),
        new MapDataBase(29, <MapDataModel>{
            "enemy": "plank",
            "world": "Blunder Hills",
            "map": {
                "id": 29,
                "internalName": "ForestBOSS",
                "name": new GameText("End_Of_The_Road")
            },
            "portalRequirements": [
                0
            ],
            "displayName": new GameText("Wode_Board")
        }),
        new MapDataBase(30, <MapDataModel>{
            "enemy": "acorn",
            "world": "Blunder Hills",
            "map": {
                "id": 30,
                "internalName": "TreeInteriorD",
                "name": new GameText("The_Roots")
            },
            "portalRequirements": [
                0
            ],
            "displayName": new GameText("Nutto")
        }),
        new MapDataBase(31, <MapDataModel>{
            "enemy": "mushW",
            "world": "Blunder Hills",
            "map": {
                "id": 31,
                "internalName": "TreeInteriorC",
                "name": new GameText("Where_the_Branches_End")
            },
            "portalRequirements": [
                0
            ],
            "displayName": new GameText("Wood_Mushroom")
        }),
        new MapDataBase(32, <MapDataModel>{
            "enemy": "Godshard",
            "world": "Blunder Hills",
            "map": {
                "id": 32,
                "internalName": "MininggF",
                "name": new GameText("Motherlode_Pit")
            },
            "portalRequirements": [
                0
            ],
            "displayName": new GameText("Godshard")
        }),
        new MapDataBase(33, <MapDataModel>{
            "enemy": "Z",
            "world": "Blunder Hills",
            "map": {
                "id": 33,
                "internalName": "NOTHINGLOL",
                "name": new GameText("How_Did_u_get_here")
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
                "name": new GameText("Miningg1")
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
                "name": new GameText("Miningg2")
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
                "name": new GameText("Dewdrop_Colosseum")
            },
            "portalRequirements": [
                0
            ],
            "displayName": new GameText("Frog")
        }),
        new MapDataBase(37, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Blunder Hills",
            "map": {
                "id": 37,
                "internalName": "JungleGAME",
                "name": new GameText("Spike_Surprise")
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
                "name": new GameText("Meel's_Crypt")
            },
            "portalRequirements": [
                0
            ],
            "displayName": new GameText("Boop")
        }),
        new MapDataBase(39, <MapDataModel>{
            "enemy": "frogG",
            "world": "Blunder Hills",
            "map": {
                "id": 39,
                "internalName": "GrasslandsE",
                "name": new GameText("Grandfrog's_Backyard")
            },
            "portalRequirements": [
                0
            ],
            "displayName": new GameText("Frog")
        }),
        new MapDataBase(40, <MapDataModel>{
            "enemy": "frogG",
            "world": "Blunder Hills",
            "map": {
                "id": 40,
                "internalName": "Dungeon1",
                "name": new GameText("Grandfrog's_Gazebo")
            },
            "portalRequirements": [
                0
            ],
            "displayName": new GameText("Frog")
        }),
        new MapDataBase(41, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Blunder Hills",
            "map": {
                "id": 41,
                "internalName": "GrasslandsF",
                "name": new GameText("Pet_Park")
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
                "name": new GameText("Grand_Owl_Perch")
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
                "name": new GameText("The_Royal_Castle")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("YumYum_Grotto")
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
                "name": new GameText("Jar_Bridge")
            },
            "portalRequirements": [
                100
            ],
            "displayName": new GameText("Sandy_Pot")
        }),
        new MapDataBase(52, <MapDataModel>{
            "enemy": "mimicA",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 52,
                "internalName": "zDesertCalmB",
                "name": new GameText("The_Mimic_Hole")
            },
            "portalRequirements": [
                120,
                1000
            ],
            "displayName": new GameText("Mimic")
        }),
        new MapDataBase(53, <MapDataModel>{
            "enemy": "crabcake",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 53,
                "internalName": "zDesertCalmC",
                "name": new GameText("Dessert_Dunes")
            },
            "portalRequirements": [
                150
            ],
            "displayName": new GameText("Crabcake")
        }),
        new MapDataBase(54, <MapDataModel>{
            "enemy": "FishSmall",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 54,
                "internalName": "zFishingA",
                "name": new GameText("Salty_Shores")
            },
            "portalRequirements": [
                15
            ],
            "displayName": new GameText("Small_Fish")
        }),
        new MapDataBase(55, <MapDataModel>{
            "enemy": "FishSmall",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 55,
                "internalName": "zFishingB",
                "name": new GameText("Faraway_Piers")
            },
            "portalRequirements": [
                30
            ],
            "displayName": new GameText("Small_Fish")
        }),
        new MapDataBase(56, <MapDataModel>{
            "enemy": "Filler",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 56,
                "internalName": "Filler",
                "name": new GameText("Filler")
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
                "name": new GameText("The_Grandioso_Canyon")
            },
            "portalRequirements": [
                200
            ],
            "displayName": new GameText("Mafioso")
        }),
        new MapDataBase(58, <MapDataModel>{
            "enemy": "sandcastle",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 58,
                "internalName": "zDesertMildB",
                "name": new GameText("Shifty_Sandbox")
            },
            "portalRequirements": [
                250
            ],
            "displayName": new GameText("Sand_Castle")
        }),
        new MapDataBase(59, <MapDataModel>{
            "enemy": "pincermin",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 59,
                "internalName": "zDesertMildC",
                "name": new GameText("Pincer_Plateau")
            },
            "portalRequirements": [
                300
            ],
            "displayName": new GameText("Pincermin")
        }),
        new MapDataBase(60, <MapDataModel>{
            "enemy": "potato",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 60,
                "internalName": "zDesertMildD",
                "name": new GameText("Slamabam_Straightaway")
            },
            "portalRequirements": [
                500,
                0
            ],
            "displayName": new GameText("Mashed_Potato")
        }),
        new MapDataBase(61, <MapDataModel>{
            "enemy": "FishMed",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 61,
                "internalName": "zFishingC",
                "name": new GameText("Deepwater_Docks")
            },
            "portalRequirements": [
                30
            ],
            "displayName": new GameText("Medium_Fish")
        }),
        new MapDataBase(62, <MapDataModel>{
            "enemy": "steak",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 62,
                "internalName": "zDesertNightA",
                "name": new GameText("The_Ring")
            },
            "portalRequirements": [
                1000
            ],
            "displayName": new GameText("Tyson")
        }),
        new MapDataBase(63, <MapDataModel>{
            "enemy": "moonman",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 63,
                "internalName": "zDesertNightB",
                "name": new GameText("Up_Up_Down_Down")
            },
            "portalRequirements": [
                2000
            ],
            "displayName": new GameText("Moonmoon")
        }),
        new MapDataBase(64, <MapDataModel>{
            "enemy": "sandgiant",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 64,
                "internalName": "zDesertNightC",
                "name": new GameText("Sands_of_Time")
            },
            "portalRequirements": [
                3000
            ],
            "displayName": new GameText("Sand_Giant")
        }),
        new MapDataBase(65, <MapDataModel>{
            "enemy": "snailZ",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 65,
                "internalName": "zDesertNightD",
                "name": new GameText("Djonnuttown")
            },
            "portalRequirements": [
                1
            ],
            "displayName": new GameText("Snelbie")
        }),
        new MapDataBase(66, <MapDataModel>{
            "enemy": "snailZ",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 66,
                "internalName": "zDesertNightZboss",
                "name": new GameText("Efaunt's_Tomb")
            },
            "portalRequirements": [
                0
            ],
            "displayName": new GameText("Snelbie")
        }),
        new MapDataBase(67, <MapDataModel>{
            "enemy": "Bug2",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 67,
                "internalName": "zDesertCavernA",
                "name": new GameText("Bandit_Bob's_Hideout")
            },
            "portalRequirements": [
                0
            ],
            "displayName": new GameText("Butterflies")
        }),
        new MapDataBase(68, <MapDataModel>{
            "enemy": "mimicA",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 68,
                "internalName": "ColosseumB",
                "name": new GameText("Sandstone_Colosseum")
            },
            "portalRequirements": [
                0
            ],
            "displayName": new GameText("Mimic")
        }),
        new MapDataBase(69, <MapDataModel>{
            "enemy": "sandgiant",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 69,
                "internalName": "zDesertMummy",
                "name": new GameText("Mummy_Memorial")
            },
            "portalRequirements": [
                0
            ],
            "displayName": new GameText("Sand_Giant")
        }),
        new MapDataBase(70, <MapDataModel>{
            "enemy": "mimicA",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 70,
                "internalName": "zDesertCavernB",
                "name": new GameText("Heaty_Hole")
            },
            "portalRequirements": [
                0
            ],
            "displayName": new GameText("Mimic")
        }),
        new MapDataBase(71, <MapDataModel>{
            "enemy": "mimicA",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 71,
                "internalName": "Dungeon2",
                "name": new GameText("Gravel_Tomb")
            },
            "portalRequirements": [
                0
            ],
            "displayName": new GameText("Mimic")
        }),
        new MapDataBase(72, <MapDataModel>{
            "enemy": "FishMed",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 72,
                "internalName": "zFishingD",
                "name": new GameText("YumYum_Islands")
            },
            "portalRequirements": [
                0
            ],
            "displayName": new GameText("Medium_Fish")
        }),
        new MapDataBase(73, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Yum-Yum Desert",
            "map": {
                "id": 73,
                "internalName": "zDesertCalmD",
                "name": new GameText("The_Oasis")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Frostbite_Towndra")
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
                "name": new GameText("Steep_Sheep_Ledge")
            },
            "portalRequirements": [
                1000
            ],
            "displayName": new GameText("Sheepie")
        }),
        new MapDataBase(102, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Frostbite Tundra",
            "map": {
                "id": 102,
                "internalName": "ySnowZ1",
                "name": new GameText("Trappers_Folley")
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
                "name": new GameText("Snowfield_Outskirts")
            },
            "portalRequirements": [
                2000
            ],
            "displayName": new GameText("Frost_Flake")
        }),
        new MapDataBase(104, <MapDataModel>{
            "enemy": "stache",
            "world": "Frostbite Tundra",
            "map": {
                "id": 104,
                "internalName": "ySnowA3",
                "name": new GameText("The_Stache_Split")
            },
            "portalRequirements": [
                3000,
                100000
            ],
            "displayName": new GameText("Sir_Stache")
        }),
        new MapDataBase(105, <MapDataModel>{
            "enemy": "bloque",
            "world": "Frostbite Tundra",
            "map": {
                "id": 105,
                "internalName": "ySnowB1",
                "name": new GameText("Refrigeration_Station")
            },
            "portalRequirements": [
                4000
            ],
            "displayName": new GameText("Bloque")
        }),
        new MapDataBase(106, <MapDataModel>{
            "enemy": "mamoth",
            "world": "Frostbite Tundra",
            "map": {
                "id": 106,
                "internalName": "ySnowB2",
                "name": new GameText("Mamooooth_Mountain")
            },
            "portalRequirements": [
                6000
            ],
            "displayName": new GameText("Mamooth")
        }),
        new MapDataBase(107, <MapDataModel>{
            "enemy": "snowball",
            "world": "Frostbite Tundra",
            "map": {
                "id": 107,
                "internalName": "ySnowB3",
                "name": new GameText("Rollin'_Tundra")
            },
            "portalRequirements": [
                8000
            ],
            "displayName": new GameText("Snowman")
        }),
        new MapDataBase(108, <MapDataModel>{
            "enemy": "penguin",
            "world": "Frostbite Tundra",
            "map": {
                "id": 108,
                "internalName": "ySnowB4",
                "name": new GameText("Signature_Slopes")
            },
            "portalRequirements": [
                11000
            ],
            "displayName": new GameText("Penguin")
        }),
        new MapDataBase(109, <MapDataModel>{
            "enemy": "thermostat",
            "world": "Frostbite Tundra",
            "map": {
                "id": 109,
                "internalName": "ySnowB5",
                "name": new GameText("Thermonuclear_Climb")
            },
            "portalRequirements": [
                15000
            ],
            "displayName": new GameText("Thermister")
        }),
        new MapDataBase(110, <MapDataModel>{
            "enemy": "glass",
            "world": "Frostbite Tundra",
            "map": {
                "id": 110,
                "internalName": "ySnowC1",
                "name": new GameText("Waterlogged_Entrance")
            },
            "portalRequirements": [
                18000
            ],
            "displayName": new GameText("Quenchie")
        }),
        new MapDataBase(111, <MapDataModel>{
            "enemy": "snakeB",
            "world": "Frostbite Tundra",
            "map": {
                "id": 111,
                "internalName": "ySnowC2",
                "name": new GameText("Cryo_Catacombs")
            },
            "portalRequirements": [
                22000
            ],
            "displayName": new GameText("Cryosnake")
        }),
        new MapDataBase(112, <MapDataModel>{
            "enemy": "speaker",
            "world": "Frostbite Tundra",
            "map": {
                "id": 112,
                "internalName": "ySnowC3",
                "name": new GameText("Overpass_of_Sound")
            },
            "portalRequirements": [
                35000
            ],
            "displayName": new GameText("Bop_Box")
        }),
        new MapDataBase(113, <MapDataModel>{
            "enemy": "eye",
            "world": "Frostbite Tundra",
            "map": {
                "id": 113,
                "internalName": "ySnowC4",
                "name": new GameText("Crystal_Basecamp")
            },
            "portalRequirements": [
                120000
            ],
            "displayName": new GameText("Neyeptune")
        }),
        new MapDataBase(114, <MapDataModel>{
            "enemy": "eye",
            "world": "Frostbite Tundra",
            "map": {
                "id": 114,
                "internalName": "ySnowCBOSS",
                "name": new GameText("Chizoar's_Cavern")
            },
            "portalRequirements": [
                1000
            ],
            "displayName": new GameText("Neyeptune")
        }),
        new MapDataBase(115, <MapDataModel>{
            "enemy": "flake",
            "world": "Frostbite Tundra",
            "map": {
                "id": 115,
                "internalName": "ColosseumC",
                "name": new GameText("Coldsnap_Colosseum")
            },
            "portalRequirements": [
                1000
            ],
            "displayName": new GameText("Frost_Flake")
        }),
        new MapDataBase(116, <MapDataModel>{
            "enemy": "ram",
            "world": "Frostbite Tundra",
            "map": {
                "id": 116,
                "internalName": "ySnowD1",
                "name": new GameText("Wam_Wonderland")
            },
            "portalRequirements": [
                250000
            ],
            "displayName": new GameText("Dedotated_Ram")
        }),
        new MapDataBase(117, <MapDataModel>{
            "enemy": "skele2",
            "world": "Frostbite Tundra",
            "map": {
                "id": 117,
                "internalName": "ySnowD2",
                "name": new GameText("Hell_Hath_Frozen_Over")
            },
            "portalRequirements": [
                0
            ],
            "displayName": new GameText("Bloodbone")
        }),
        new MapDataBase(118, <MapDataModel>{
            "enemy": "sheep",
            "world": "Frostbite Tundra",
            "map": {
                "id": 118,
                "internalName": "ySnowA4",
                "name": new GameText("Inside_the_Igloo")
            },
            "portalRequirements": [
                0
            ],
            "displayName": new GameText("Sheepie")
        }),
        new MapDataBase(119, <MapDataModel>{
            "enemy": "sheep",
            "world": "Frostbite Tundra",
            "map": {
                "id": 119,
                "internalName": "Dungeon3",
                "name": new GameText("Igloo's_Basement")
            },
            "portalRequirements": [
                0
            ],
            "displayName": new GameText("Sheepie")
        }),
        new MapDataBase(120, <MapDataModel>{
            "enemy": "ram",
            "world": "Frostbite Tundra",
            "map": {
                "id": 120,
                "internalName": "ySnowD3",
                "name": new GameText("Equinox_Valley")
            },
            "portalRequirements": [
                0
            ],
            "displayName": new GameText("Dedotated_Ram")
        }),
        new MapDataBase(121, <MapDataModel>{
            "enemy": "Z",
            "world": "Frostbite Tundra",
            "map": {
                "id": 121,
                "internalName": "Z",
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Outer_World_Town")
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
                "name": new GameText("Spaceway_Raceway")
            },
            "portalRequirements": [
                5000
            ],
            "displayName": new GameText("Purp_Mushroom")
        }),
        new MapDataBase(152, <MapDataModel>{
            "enemy": "w4a2",
            "world": "Hyperion Nebula",
            "map": {
                "id": 152,
                "internalName": "xSpaceA2",
                "name": new GameText("TV_Outpost")
            },
            "portalRequirements": [
                12000
            ],
            "displayName": new GameText("TV")
        }),
        new MapDataBase(153, <MapDataModel>{
            "enemy": "w4a3",
            "world": "Hyperion Nebula",
            "map": {
                "id": 153,
                "internalName": "xSpaceA3",
                "name": new GameText("Donut_Drive-In")
            },
            "portalRequirements": [
                18000
            ],
            "displayName": new GameText("Donut")
        }),
        new MapDataBase(154, <MapDataModel>{
            "enemy": "demonP",
            "world": "Hyperion Nebula",
            "map": {
                "id": 154,
                "internalName": "xSpaceA4",
                "name": new GameText("Outskirts_of_Fallstar_Isle")
            },
            "portalRequirements": [
                25000
            ],
            "displayName": new GameText("Demon_Genie")
        }),
        new MapDataBase(155, <MapDataModel>{
            "enemy": "w4b2",
            "world": "Hyperion Nebula",
            "map": {
                "id": 155,
                "internalName": "xSpaceB1",
                "name": new GameText("Mountainous_Deugh")
            },
            "portalRequirements": [
                40000
            ],
            "displayName": new GameText("Soda_Can")
        }),
        new MapDataBase(156, <MapDataModel>{
            "enemy": "w4b1",
            "world": "Hyperion Nebula",
            "map": {
                "id": 156,
                "internalName": "xSpaceB2",
                "name": new GameText("Wurm_Highway")
            },
            "portalRequirements": [
                60000
            ],
            "displayName": new GameText("Flying_Worm")
        }),
        new MapDataBase(157, <MapDataModel>{
            "enemy": "w4b3",
            "world": "Hyperion Nebula",
            "map": {
                "id": 157,
                "internalName": "xSpaceB3",
                "name": new GameText("Jelly_Cube_Bridge")
            },
            "portalRequirements": [
                90000
            ],
            "displayName": new GameText("Gelatinous_Cuboid")
        }),
        new MapDataBase(158, <MapDataModel>{
            "enemy": "w4b4",
            "world": "Hyperion Nebula",
            "map": {
                "id": 158,
                "internalName": "xSpaceB4",
                "name": new GameText("Cocoa_Tunnel")
            },
            "portalRequirements": [
                120000
            ],
            "displayName": new GameText("Choccie")
        }),
        new MapDataBase(159, <MapDataModel>{
            "enemy": "w4b5",
            "world": "Hyperion Nebula",
            "map": {
                "id": 159,
                "internalName": "xSpaceB5",
                "name": new GameText("Standstill_Plains")
            },
            "portalRequirements": [
                150000
            ],
            "displayName": new GameText("Biggole_Wurm")
        }),
        new MapDataBase(160, <MapDataModel>{
            "enemy": "w4c1",
            "world": "Hyperion Nebula",
            "map": {
                "id": 160,
                "internalName": "xSpaceC1",
                "name": new GameText("Shelled_Shores")
            },
            "portalRequirements": [
                190000
            ],
            "displayName": new GameText("Clammie")
        }),
        new MapDataBase(161, <MapDataModel>{
            "enemy": "w4c2",
            "world": "Hyperion Nebula",
            "map": {
                "id": 161,
                "internalName": "xSpaceC2",
                "name": new GameText("The_Untraveled_Octopath")
            },
            "portalRequirements": [
                250000
            ],
            "displayName": new GameText("Octodar")
        }),
        new MapDataBase(162, <MapDataModel>{
            "enemy": "w4c3",
            "world": "Hyperion Nebula",
            "map": {
                "id": 162,
                "internalName": "xSpaceC3",
                "name": new GameText("Flamboyant_Bayou")
            },
            "portalRequirements": [
                300000
            ],
            "displayName": new GameText("Flombeige")
        }),
        new MapDataBase(163, <MapDataModel>{
            "enemy": "w4c4",
            "world": "Hyperion Nebula",
            "map": {
                "id": 163,
                "internalName": "xSpaceC4",
                "name": new GameText("Enclave_of_Eyes")
            },
            "portalRequirements": [
                350000
            ],
            "displayName": new GameText("Stilted_Seeker")
        }),
        new MapDataBase(164, <MapDataModel>{
            "enemy": "mushP",
            "world": "Hyperion Nebula",
            "map": {
                "id": 164,
                "internalName": "ColosseumD",
                "name": new GameText("Astro_Colosseum")
            },
            "portalRequirements": [
                250
            ],
            "displayName": new GameText("Purp_Mushroom")
        }),
        new MapDataBase(165, <MapDataModel>{
            "enemy": "w4c4",
            "world": "Hyperion Nebula",
            "map": {
                "id": 165,
                "internalName": "xSpaceCBOSS",
                "name": new GameText("Enclave_a_la_Troll")
            },
            "portalRequirements": [
                700
            ],
            "displayName": new GameText("Stilted_Seeker")
        }),
        new MapDataBase(166, <MapDataModel>{
            "enemy": "riftAll",
            "world": "Hyperion Nebula",
            "map": {
                "id": 166,
                "internalName": "xSpaceRift",
                "name": new GameText("The_Rift")
            },
            "portalRequirements": [
                100
            ],
            "displayName": new GameText("The_Rift")
        }),
        new MapDataBase(167, <MapDataModel>{
            "enemy": "Z",
            "world": "Hyperion Nebula",
            "map": {
                "id": 167,
                "internalName": "Z",
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Magma_Rivertown")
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
                "name": new GameText("Naut_Sake_Perimeter")
            },
            "portalRequirements": [
                15000
            ],
            "displayName": new GameText("Suggma")
        }),
        new MapDataBase(202, <MapDataModel>{
            "enemy": "w5a2",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 202,
                "internalName": "wLavaA2",
                "name": new GameText("Niagrilled_Falls")
            },
            "portalRequirements": [
                25000
            ],
            "displayName": new GameText("Maccie")
        }),
        new MapDataBase(203, <MapDataModel>{
            "enemy": "w5a3",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 203,
                "internalName": "wLavaA3",
                "name": new GameText("The_Killer_Roundabout")
            },
            "portalRequirements": [
                40000
            ],
            "displayName": new GameText("Mister_Brightside")
        }),
        new MapDataBase(204, <MapDataModel>{
            "enemy": "w5a4",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 204,
                "internalName": "wLavaA4",
                "name": new GameText("Cracker_Jack_Lake")
            },
            "portalRequirements": [
                50000
            ],
            "displayName": new GameText("Cheese_Nub")
        }),
        new MapDataBase(205, <MapDataModel>{
            "enemy": "w5a5",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 205,
                "internalName": "wLavaA5",
                "name": new GameText("The_Great_Molehill")
            },
            "portalRequirements": [
                75000
            ],
            "displayName": new GameText("Stiltmole")
        }),
        new MapDataBase(206, <MapDataModel>{
            "enemy": "w5b1",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 206,
                "internalName": "wLavaB1",
                "name": new GameText("Erruption_River")
            },
            "portalRequirements": [
                100000
            ],
            "displayName": new GameText("Molti")
        }),
        new MapDataBase(207, <MapDataModel>{
            "enemy": "w5b2",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 207,
                "internalName": "wLavaB2",
                "name": new GameText("Mount_Doomish")
            },
            "portalRequirements": [
                200000
            ],
            "displayName": new GameText("Purgatory_Stalker")
        }),
        new MapDataBase(208, <MapDataModel>{
            "enemy": "w5b3",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 208,
                "internalName": "wLavaB3",
                "name": new GameText("OJ_Bay")
            },
            "portalRequirements": [
                300000
            ],
            "displayName": new GameText("Citringe")
        }),
        new MapDataBase(209, <MapDataModel>{
            "enemy": "w5b4",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 209,
                "internalName": "wLavaB4",
                "name": new GameText("Lampar_Lake")
            },
            "portalRequirements": [
                450000
            ],
            "displayName": new GameText("Lampar")
        }),
        new MapDataBase(210, <MapDataModel>{
            "enemy": "w5b5",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 210,
                "internalName": "wLavaB5",
                "name": new GameText("Spitfire_River")
            },
            "portalRequirements": [
                600000
            ],
            "displayName": new GameText("Fire_Spirit")
        }),
        new MapDataBase(211, <MapDataModel>{
            "enemy": "w5b6",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 211,
                "internalName": "wLavaB6",
                "name": new GameText("Miner_Mole_Outskirts")
            },
            "portalRequirements": [
                1000000
            ],
            "displayName": new GameText("Biggole_Mole")
        }),
        new MapDataBase(212, <MapDataModel>{
            "enemy": "w5c1",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 212,
                "internalName": "wLavaC1",
                "name": new GameText("Crawly_Catacombs")
            },
            "portalRequirements": [
                3000000
            ],
            "displayName": new GameText("Crawler")
        }),
        new MapDataBase(213, <MapDataModel>{
            "enemy": "w5c2",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 213,
                "internalName": "wLavaC2",
                "name": new GameText("The_Worm_Nest")
            },
            "portalRequirements": [
                60000
            ],
            "displayName": new GameText("Tremor_Wurm")
        }),
        new MapDataBase(214, <MapDataModel>{
            "enemy": "w5b6",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 214,
                "internalName": "wLavaCBOSS",
                "name": new GameText("KattleKruk's_Volcano")
            },
            "portalRequirements": [
                100
            ],
            "displayName": new GameText("Biggole_Mole")
        }),
        new MapDataBase(215, <MapDataModel>{
            "enemy": "w5a2",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 215,
                "internalName": "ColosseumE",
                "name": new GameText("Molten_Colosseum")
            },
            "portalRequirements": [
                0
            ],
            "displayName": new GameText("Maccie")
        }),
        new MapDataBase(216, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Smolderin' Plateau",
            "map": {
                "id": 216,
                "internalName": "wLavaAhole",
                "name": new GameText("The_Hole")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Spirit_Village")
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
                "name": new GameText("Gooble_Goop_Creek")
            },
            "portalRequirements": [
                30000
            ],
            "displayName": new GameText("Sprout_Spirit")
        }),
        new MapDataBase(252, <MapDataModel>{
            "enemy": "w6a2",
            "world": "Spirited Valley",
            "map": {
                "id": 252,
                "internalName": "vSpiritA2",
                "name": new GameText("Picnic_Bridgeways")
            },
            "portalRequirements": [
                50000
            ],
            "displayName": new GameText("Ricecake")
        }),
        new MapDataBase(253, <MapDataModel>{
            "enemy": "w6a3",
            "world": "Spirited Valley",
            "map": {
                "id": 253,
                "internalName": "vSpiritA3",
                "name": new GameText("Irrigation_Station")
            },
            "portalRequirements": [
                100000
            ],
            "displayName": new GameText("River_Spirit")
        }),
        new MapDataBase(254, <MapDataModel>{
            "enemy": "w6a4",
            "world": "Spirited Valley",
            "map": {
                "id": 254,
                "internalName": "vSpiritA4",
                "name": new GameText("Troll_Playground")
            },
            "portalRequirements": [
                250000
            ],
            "displayName": new GameText("Baby_Troll")
        }),
        new MapDataBase(255, <MapDataModel>{
            "enemy": "w6a5",
            "world": "Spirited Valley",
            "map": {
                "id": 255,
                "internalName": "vSpiritA5",
                "name": new GameText("Edge_of_the_Valley")
            },
            "portalRequirements": [
                400000
            ],
            "displayName": new GameText("Woodlin_Spirit")
        }),
        new MapDataBase(256, <MapDataModel>{
            "enemy": "w6b1",
            "world": "Spirited Valley",
            "map": {
                "id": 256,
                "internalName": "vSpiritB1",
                "name": new GameText("Bamboo_Laboredge")
            },
            "portalRequirements": [
                1100000
            ],
            "displayName": new GameText("Bamboo_Spirit")
        }),
        new MapDataBase(257, <MapDataModel>{
            "enemy": "w6b2",
            "world": "Spirited Valley",
            "map": {
                "id": 257,
                "internalName": "vSpiritB2",
                "name": new GameText("Lightway_Path")
            },
            "portalRequirements": [
                3200000
            ],
            "displayName": new GameText("Lantern_Spirit")
        }),
        new MapDataBase(258, <MapDataModel>{
            "enemy": "w6b3",
            "world": "Spirited Valley",
            "map": {
                "id": 258,
                "internalName": "vSpiritB3",
                "name": new GameText("Troll_Broodnest")
            },
            "portalRequirements": [
                8000000
            ],
            "displayName": new GameText("Mama_Troll")
        }),
        new MapDataBase(259, <MapDataModel>{
            "enemy": "w6b4",
            "world": "Spirited Valley",
            "map": {
                "id": 259,
                "internalName": "vSpiritB4",
                "name": new GameText("Above_the_Clouds")
            },
            "portalRequirements": [
                12000000
            ],
            "displayName": new GameText("Leek_Spirit")
        }),
        new MapDataBase(260, <MapDataModel>{
            "enemy": "w6c1",
            "world": "Spirited Valley",
            "map": {
                "id": 260,
                "internalName": "vSpiritC1",
                "name": new GameText("Sleepy_Skyline")
            },
            "portalRequirements": [
                25000000
            ],
            "displayName": new GameText("Ceramic_Spirit")
        }),
        new MapDataBase(261, <MapDataModel>{
            "enemy": "w6c2",
            "world": "Spirited Valley",
            "map": {
                "id": 261,
                "internalName": "vSpiritC2",
                "name": new GameText("Dozey_Dogpark")
            },
            "portalRequirements": [
                70000000
            ],
            "displayName": new GameText("Skydoggie_Spirit")
        }),
        new MapDataBase(262, <MapDataModel>{
            "enemy": "w6d1",
            "world": "Spirited Valley",
            "map": {
                "id": 262,
                "internalName": "vSpiritD1",
                "name": new GameText("Yolkrock_Basin")
            },
            "portalRequirements": [
                100000000
            ],
            "displayName": new GameText("Royal_Egg")
        }),
        new MapDataBase(263, <MapDataModel>{
            "enemy": "w6d2",
            "world": "Spirited Valley",
            "map": {
                "id": 263,
                "internalName": "vSpiritD2",
                "name": new GameText("Chieftain_Stairway")
            },
            "portalRequirements": [
                150000000
            ],
            "displayName": new GameText("Minichief_Spirit")
        }),
        new MapDataBase(264, <MapDataModel>{
            "enemy": "w6d3",
            "world": "Spirited Valley",
            "map": {
                "id": 264,
                "internalName": "vSpiritD3",
                "name": new GameText("Emperor's_Castle_Doorstep")
            },
            "portalRequirements": [
                100
            ],
            "displayName": new GameText("Samurai_Guardian")
        }),
        new MapDataBase(265, <MapDataModel>{
            "enemy": "w6a2",
            "world": "Spirited Valley",
            "map": {
                "id": 265,
                "internalName": "ColosseumF",
                "name": new GameText("Whimsical_Colosseum")
            },
            "portalRequirements": [
                0
            ],
            "displayName": new GameText("Ricecake")
        }),
        new MapDataBase(266, <MapDataModel>{
            "enemy": "w6d3",
            "world": "Spirited Valley",
            "map": {
                "id": 266,
                "internalName": "vSpiritCBOSS",
                "name": new GameText("Emperor's_Castle")
            },
            "portalRequirements": [
                0
            ],
            "displayName": new GameText("Samurai_Guardian")
        }),
        new MapDataBase(267, <MapDataModel>{
            "enemy": "Z",
            "world": "Spirited Valley",
            "map": {
                "id": 267,
                "internalName": "Z",
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Z")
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
                "name": new GameText("Shimmerfin_Grove")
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
                "name": new GameText("Refraction_Bend")
            },
            "portalRequirements": [
                100000
            ],
            "displayName": new GameText("Equinox_Broadbass")
        }),
        new MapDataBase(302, <MapDataModel>{
            "enemy": "w7a2",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 302,
                "internalName": "uAquaA2",
                "name": new GameText("Doodle_Reef")
            },
            "portalRequirements": [
                250000
            ],
            "displayName": new GameText("Doodlefish")
        }),
        new MapDataBase(303, <MapDataModel>{
            "enemy": "w7a3",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 303,
                "internalName": "uAquaA3",
                "name": new GameText("Seaweed_Street")
            },
            "portalRequirements": [
                10000000,
                1500000
            ],
            "displayName": new GameText("Eamsy_Earl")
        }),
        new MapDataBase(304, <MapDataModel>{
            "enemy": "w7a4",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 304,
                "internalName": "uAquaA4",
                "name": new GameText("Barnacle_Curb")
            },
            "portalRequirements": [
                5000000
            ],
            "displayName": new GameText("Shellslug")
        }),
        new MapDataBase(305, <MapDataModel>{
            "enemy": "w7a5",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 305,
                "internalName": "uAquaA5",
                "name": new GameText("Balloon_Bay")
            },
            "portalRequirements": [
                20000000,
                1000000
            ],
            "displayName": new GameText("Balloonfish")
        }),
        new MapDataBase(306, <MapDataModel>{
            "enemy": "w7a6",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 306,
                "internalName": "uAquaA6",
                "name": new GameText("The_Clamworks")
            },
            "portalRequirements": [
                0
            ],
            "displayName": new GameText("Noble_Clam")
        }),
        new MapDataBase(307, <MapDataModel>{
            "enemy": "w7a7",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 307,
                "internalName": "uAquaA7",
                "name": new GameText("Plastic_Basin")
            },
            "portalRequirements": [
                250000000,
                20000000
            ],
            "displayName": new GameText("Litterfish")
        }),
        new MapDataBase(308, <MapDataModel>{
            "enemy": "w7a8",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 308,
                "internalName": "uAquaA8",
                "name": new GameText("Puffpuff_Overpass")
            },
            "portalRequirements": [
                60000000
            ],
            "displayName": new GameText("Pufferblob")
        }),
        new MapDataBase(309, <MapDataModel>{
            "enemy": "w7a9",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 309,
                "internalName": "uAquaA9",
                "name": new GameText("Pinpoint_Summit")
            },
            "portalRequirements": [
                0
            ],
            "displayName": new GameText("Demonblub")
        }),
        new MapDataBase(310, <MapDataModel>{
            "enemy": "w7a10",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 310,
                "internalName": "uAquaA10",
                "name": new GameText("Middle_of_Nowhere")
            },
            "portalRequirements": [
                500000000,
                75000000
            ],
            "displayName": new GameText("Spearfish")
        }),
        new MapDataBase(311, <MapDataModel>{
            "enemy": "w7a11",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 311,
                "internalName": "uAquaA11",
                "name": new GameText("Coralcave_Outskirts")
            },
            "portalRequirements": [
                1000000000
            ],
            "displayName": new GameText("Coralcave_Crab")
        }),
        new MapDataBase(312, <MapDataModel>{
            "enemy": "w7a12",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 312,
                "internalName": "uAquaA12",
                "name": new GameText("Coralcave_Perimeter")
            },
            "portalRequirements": [
                0
            ],
            "displayName": new GameText("Coralcave_Guardian")
        }),
        new MapDataBase(313, <MapDataModel>{
            "enemy": "Nothing",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 313,
                "internalName": "uAquaA13",
                "name": new GameText("Unused")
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
                "name": new GameText("Unused")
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
                "name": new GameText("Deep_End_of_the_Koipond")
            },
            "portalRequirements": [
                2000000
            ],
            "displayName": new GameText("Trench_Fish")
        }),
        new MapDataBase(316, <MapDataModel>{
            "enemy": "w7b2",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 316,
                "internalName": "uAquaB2",
                "name": new GameText("Minefield")
            },
            "portalRequirements": [
                6000000
            ],
            "displayName": new GameText("Boomy_Mine")
        }),
        new MapDataBase(317, <MapDataModel>{
            "enemy": "w7b3",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 317,
                "internalName": "uAquaB3",
                "name": new GameText("Pirate_Upper_Deck")
            },
            "portalRequirements": [
                1000000000,
                40000000
            ],
            "displayName": new GameText("Pirate_Underling")
        }),
        new MapDataBase(318, <MapDataModel>{
            "enemy": "w7b4",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 318,
                "internalName": "uAquaB4",
                "name": new GameText("Sushi_Perimeter")
            },
            "portalRequirements": [
                60000000
            ],
            "displayName": new GameText("Eggroll")
        }),
        new MapDataBase(319, <MapDataModel>{
            "enemy": "w7b5",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 319,
                "internalName": "uAquaB5",
                "name": new GameText("Jellofish_Fields")
            },
            "portalRequirements": [
                125000000
            ],
            "displayName": new GameText("Jellofish")
        }),
        new MapDataBase(320, <MapDataModel>{
            "enemy": "w7b6",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 320,
                "internalName": "uAquaB6",
                "name": new GameText("Where_the_Kelp_Meets_Trench")
            },
            "portalRequirements": [
                250000000
            ],
            "displayName": new GameText("Kelpfish")
        }),
        new MapDataBase(321, <MapDataModel>{
            "enemy": "w7b7",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 321,
                "internalName": "uAquaB7",
                "name": new GameText("Trench_Precipice")
            },
            "portalRequirements": [
                350000000
            ],
            "displayName": new GameText("Mantaray")
        }),
        new MapDataBase(322, <MapDataModel>{
            "enemy": "w7b8",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 322,
                "internalName": "uAquaB8",
                "name": new GameText("The_Glowing_Underbelly")
            },
            "portalRequirements": [
                500000000
            ],
            "displayName": new GameText("Glowfish")
        }),
        new MapDataBase(323, <MapDataModel>{
            "enemy": "w7b9",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 323,
                "internalName": "uAquaB9",
                "name": new GameText("Ancient_Fissure")
            },
            "portalRequirements": [
                750000000
            ],
            "displayName": new GameText("Ancientfish")
        }),
        new MapDataBase(324, <MapDataModel>{
            "enemy": "w7b10",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 324,
                "internalName": "uAquaB10",
                "name": new GameText("fillername")
            },
            "portalRequirements": [
                1000000000
            ],
            "displayName": new GameText("Magni_Pufferfin")
        }),
        new MapDataBase(325, <MapDataModel>{
            "enemy": "w7b11",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 325,
                "internalName": "uAquaB11",
                "name": new GameText("Pirate_Mess_Hall")
            },
            "portalRequirements": [
                2000000000
            ],
            "displayName": new GameText("Pirate_Deckhand")
        }),
        new MapDataBase(326, <MapDataModel>{
            "enemy": "w7b12",
            "world": "Shimmerfin Deep",
            "map": {
                "id": 326,
                "internalName": "uAquaB12",
                "name": new GameText("Dreadnaught_Chamber")
            },
            "portalRequirements": [
                0
            ],
            "displayName": new GameText("Dreadnaught_Captain")
        })    
]
}
