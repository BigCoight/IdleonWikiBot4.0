import { GameText } from '../model/gameText';
import { MapNameModel } from '../model/mapNameModel';
import { SceneSpawnModel } from '../model/sceneSpawnModel';

export class SceneSpawnBase { constructor(public index: number, public data: SceneSpawnModel) { } }



export const initSceneSpawnFacts = () => {
    return [    
        new SceneSpawnBase(0, <SceneSpawnModel>{
            "enemy": "mushG",
            "scene": 0,
            "world": "Blunder Hills",
            "map": {
                "id": 1,
                "internalName": "GrasslandsA",
                "name": new GameText("Spore_Meadows")
            }
        }),
        new SceneSpawnBase(1, <SceneSpawnModel>{
            "enemy": "OakTree",
            "scene": 0,
            "world": "Blunder Hills",
            "map": {
                "id": 1,
                "internalName": "GrasslandsA",
                "name": new GameText("Spore_Meadows")
            }
        }),
        new SceneSpawnBase(2, <SceneSpawnModel>{
            "enemy": "w5a5",
            "scene": 100,
            "world": "Smolderin' Plateau",
            "map": {
                "id": 205,
                "internalName": "wLavaA5",
                "name": new GameText("The_Great_Molehill")
            }
        }),
        new SceneSpawnBase(3, <SceneSpawnModel>{
            "enemy": "BugNest9",
            "scene": 100,
            "world": "Smolderin' Plateau",
            "map": {
                "id": 205,
                "internalName": "wLavaA5",
                "name": new GameText("The_Great_Molehill")
            }
        }),
        new SceneSpawnBase(4, <SceneSpawnModel>{
            "enemy": "w5b1",
            "scene": 101,
            "world": "Smolderin' Plateau",
            "map": {
                "id": 206,
                "internalName": "wLavaB1",
                "name": new GameText("Erruption_River")
            }
        }),
        new SceneSpawnBase(5, <SceneSpawnModel>{
            "enemy": "Tree10",
            "scene": 101,
            "world": "Smolderin' Plateau",
            "map": {
                "id": 206,
                "internalName": "wLavaB1",
                "name": new GameText("Erruption_River")
            }
        }),
        new SceneSpawnBase(6, <SceneSpawnModel>{
            "enemy": "w5b2",
            "scene": 102,
            "world": "Smolderin' Plateau",
            "map": {
                "id": 207,
                "internalName": "wLavaB2",
                "name": new GameText("Mount_Doomish")
            }
        }),
        new SceneSpawnBase(7, <SceneSpawnModel>{
            "enemy": "BugNest10",
            "scene": 102,
            "world": "Smolderin' Plateau",
            "map": {
                "id": 207,
                "internalName": "wLavaB2",
                "name": new GameText("Mount_Doomish")
            }
        }),
        new SceneSpawnBase(8, <SceneSpawnModel>{
            "enemy": "w5b3",
            "scene": 103,
            "world": "Smolderin' Plateau",
            "map": {
                "id": 208,
                "internalName": "wLavaB3",
                "name": new GameText("OJ_Bay")
            }
        }),
        new SceneSpawnBase(9, <SceneSpawnModel>{
            "enemy": "Tree8",
            "scene": 103,
            "world": "Smolderin' Plateau",
            "map": {
                "id": 208,
                "internalName": "wLavaB3",
                "name": new GameText("OJ_Bay")
            }
        }),
        new SceneSpawnBase(10, <SceneSpawnModel>{
            "enemy": "w5b4",
            "scene": 104,
            "world": "Smolderin' Plateau",
            "map": {
                "id": 209,
                "internalName": "wLavaB4",
                "name": new GameText("Lampar_Lake")
            }
        }),
        new SceneSpawnBase(11, <SceneSpawnModel>{
            "enemy": "w5b5",
            "scene": 105,
            "world": "Smolderin' Plateau",
            "map": {
                "id": 210,
                "internalName": "wLavaB5",
                "name": new GameText("Spitfire_River")
            }
        }),
        new SceneSpawnBase(12, <SceneSpawnModel>{
            "enemy": "w5b6",
            "scene": 106,
            "world": "Smolderin' Plateau",
            "map": {
                "id": 211,
                "internalName": "wLavaB6",
                "name": new GameText("Miner_Mole_Outskirts")
            }
        }),
        new SceneSpawnBase(13, <SceneSpawnModel>{
            "enemy": "w5c1",
            "scene": 107,
            "world": "Smolderin' Plateau",
            "map": {
                "id": 212,
                "internalName": "wLavaC1",
                "name": new GameText("Crawly_Catacombs")
            }
        }),
        new SceneSpawnBase(14, <SceneSpawnModel>{
            "enemy": "w5c2",
            "scene": 108,
            "world": "Smolderin' Plateau",
            "map": {
                "id": 213,
                "internalName": "wLavaC2",
                "name": new GameText("The_Worm_Nest")
            }
        }),
        new SceneSpawnBase(15, <SceneSpawnModel>{
            "enemy": "Starfire",
            "scene": 11,
            "world": "Blunder Hills",
            "map": {
                "id": 12,
                "internalName": "MininggE",
                "name": new GameText("Slip_Slidy_Ledges")
            }
        }),
        new SceneSpawnBase(16, <SceneSpawnModel>{
            "enemy": "Dreadlo",
            "scene": 11,
            "world": "Blunder Hills",
            "map": {
                "id": 12,
                "internalName": "MininggE",
                "name": new GameText("Slip_Slidy_Ledges")
            }
        }),
        new SceneSpawnBase(17, <SceneSpawnModel>{
            "enemy": "FishBig",
            "scene": 113,
            "world": "Yum-Yum Desert",
            "map": {
                "id": 72,
                "internalName": "zFishingD",
                "name": new GameText("YumYum_Islands")
            }
        }),
        new SceneSpawnBase(18, <SceneSpawnModel>{
            "enemy": "FishMed",
            "scene": 113,
            "world": "Yum-Yum Desert",
            "map": {
                "id": 72,
                "internalName": "zFishingD",
                "name": new GameText("YumYum_Islands")
            }
        }),
        new SceneSpawnBase(19, <SceneSpawnModel>{
            "enemy": "ram",
            "scene": 114,
            "world": "Frostbite Tundra",
            "map": {
                "id": 120,
                "internalName": "ySnowD3",
                "name": new GameText("Equinox_Valley")
            }
        }),
        new SceneSpawnBase(20, <SceneSpawnModel>{
            "enemy": "Critter6",
            "scene": 114,
            "world": "Frostbite Tundra",
            "map": {
                "id": 120,
                "internalName": "ySnowD3",
                "name": new GameText("Equinox_Valley")
            }
        }),
        new SceneSpawnBase(21, <SceneSpawnModel>{
            "enemy": "w6a1",
            "scene": 116,
            "world": "Spirited Valley",
            "map": {
                "id": 251,
                "internalName": "vSpiritA1",
                "name": new GameText("Gooble_Goop_Creek")
            }
        }),
        new SceneSpawnBase(22, <SceneSpawnModel>{
            "enemy": "w6a2",
            "scene": 117,
            "world": "Spirited Valley",
            "map": {
                "id": 252,
                "internalName": "vSpiritA2",
                "name": new GameText("Picnic_Bridgeways")
            }
        }),
        new SceneSpawnBase(23, <SceneSpawnModel>{
            "enemy": "w6a3",
            "scene": 118,
            "world": "Spirited Valley",
            "map": {
                "id": 253,
                "internalName": "vSpiritA3",
                "name": new GameText("Irrigation_Station")
            }
        }),
        new SceneSpawnBase(24, <SceneSpawnModel>{
            "enemy": "Tree12",
            "scene": 118,
            "world": "Spirited Valley",
            "map": {
                "id": 253,
                "internalName": "vSpiritA3",
                "name": new GameText("Irrigation_Station")
            }
        }),
        new SceneSpawnBase(25, <SceneSpawnModel>{
            "enemy": "w6a4",
            "scene": 119,
            "world": "Spirited Valley",
            "map": {
                "id": 254,
                "internalName": "vSpiritA4",
                "name": new GameText("Troll_Playground")
            }
        }),
        new SceneSpawnBase(26, <SceneSpawnModel>{
            "enemy": "Bug12",
            "scene": 119,
            "world": "Spirited Valley",
            "map": {
                "id": 254,
                "internalName": "vSpiritA4",
                "name": new GameText("Troll_Playground")
            }
        }),
        new SceneSpawnBase(27, <SceneSpawnModel>{
            "enemy": "branch",
            "scene": 12,
            "world": "Blunder Hills",
            "map": {
                "id": 13,
                "internalName": "TreeInteriorA",
                "name": new GameText("The_Base_Of_The_Bark")
            }
        }),
        new SceneSpawnBase(28, <SceneSpawnModel>{
            "enemy": "w6a5",
            "scene": 120,
            "world": "Spirited Valley",
            "map": {
                "id": 255,
                "internalName": "vSpiritA5",
                "name": new GameText("Edge_of_the_Valley")
            }
        }),
        new SceneSpawnBase(29, <SceneSpawnModel>{
            "enemy": "w6b1",
            "scene": 121,
            "world": "Spirited Valley",
            "map": {
                "id": 256,
                "internalName": "vSpiritB1",
                "name": new GameText("Bamboo_Laboredge")
            }
        }),
        new SceneSpawnBase(30, <SceneSpawnModel>{
            "enemy": "w6b2",
            "scene": 122,
            "world": "Spirited Valley",
            "map": {
                "id": 257,
                "internalName": "vSpiritB2",
                "name": new GameText("Lightway_Path")
            }
        }),
        new SceneSpawnBase(31, <SceneSpawnModel>{
            "enemy": "Bug13",
            "scene": 122,
            "world": "Spirited Valley",
            "map": {
                "id": 257,
                "internalName": "vSpiritB2",
                "name": new GameText("Lightway_Path")
            }
        }),
        new SceneSpawnBase(32, <SceneSpawnModel>{
            "enemy": "w6b3",
            "scene": 123,
            "world": "Spirited Valley",
            "map": {
                "id": 258,
                "internalName": "vSpiritB3",
                "name": new GameText("Troll_Broodnest")
            }
        }),
        new SceneSpawnBase(33, <SceneSpawnModel>{
            "enemy": "w6b4",
            "scene": 124,
            "world": "Spirited Valley",
            "map": {
                "id": 259,
                "internalName": "vSpiritB4",
                "name": new GameText("Above_the_Clouds")
            }
        }),
        new SceneSpawnBase(34, <SceneSpawnModel>{
            "enemy": "w6c1",
            "scene": 125,
            "world": "Spirited Valley",
            "map": {
                "id": 260,
                "internalName": "vSpiritC1",
                "name": new GameText("Sleepy_Skyline")
            }
        }),
        new SceneSpawnBase(35, <SceneSpawnModel>{
            "enemy": "w6c2",
            "scene": 126,
            "world": "Spirited Valley",
            "map": {
                "id": 261,
                "internalName": "vSpiritC2",
                "name": new GameText("Dozey_Dogpark")
            }
        }),
        new SceneSpawnBase(36, <SceneSpawnModel>{
            "enemy": "Tree13",
            "scene": 126,
            "world": "Spirited Valley",
            "map": {
                "id": 261,
                "internalName": "vSpiritC2",
                "name": new GameText("Dozey_Dogpark")
            }
        }),
        new SceneSpawnBase(37, <SceneSpawnModel>{
            "enemy": "w6d1",
            "scene": 127,
            "world": "Spirited Valley",
            "map": {
                "id": 262,
                "internalName": "vSpiritD1",
                "name": new GameText("Yolkrock_Basin")
            }
        }),
        new SceneSpawnBase(38, <SceneSpawnModel>{
            "enemy": "w6d2",
            "scene": 128,
            "world": "Spirited Valley",
            "map": {
                "id": 263,
                "internalName": "vSpiritD2",
                "name": new GameText("Chieftain_Stairway")
            }
        }),
        new SceneSpawnBase(39, <SceneSpawnModel>{
            "enemy": "w6d3",
            "scene": 129,
            "world": "Spirited Valley",
            "map": {
                "id": 264,
                "internalName": "vSpiritD3",
                "name": new GameText("Emperor's_Castle_Doorstep")
            }
        }),
        new SceneSpawnBase(40, <SceneSpawnModel>{
            "enemy": "frogG",
            "scene": 13,
            "world": "Blunder Hills",
            "map": {
                "id": 2,
                "internalName": "GrasslandsB",
                "name": new GameText("Froggy_Fields")
            }
        }),
        new SceneSpawnBase(41, <SceneSpawnModel>{
            "enemy": "Godshard",
            "scene": 130,
            "world": "Blunder Hills",
            "map": {
                "id": 32,
                "internalName": "MininggF",
                "name": new GameText("Motherlode_Pit")
            }
        }),
        new SceneSpawnBase(42, <SceneSpawnModel>{
            "enemy": "mushR",
            "scene": 133,
            "world": "Blunder Hills",
            "map": {
                "id": 42,
                "internalName": "GrasslandsG",
                "name": new GameText("Grand_Owl_Perch")
            }
        }),
        new SceneSpawnBase(43, <SceneSpawnModel>{
            "enemy": "mimicA",
            "scene": 134,
            "world": "Yum-Yum Desert",
            "map": {
                "id": 73,
                "internalName": "zDesertCalmD",
                "name": new GameText("The_Oasis")
            }
        }),
        new SceneSpawnBase(44, <SceneSpawnModel>{
            "enemy": "Motherlode",
            "scene": 135,
            "world": "Smolderin' Plateau",
            "map": {
                "id": 216,
                "internalName": "wLavaAhole",
                "name": new GameText("The_Hole")
            }
        }),
        new SceneSpawnBase(45, <SceneSpawnModel>{
            "enemy": "Bug14",
            "scene": 135,
            "world": "Smolderin' Plateau",
            "map": {
                "id": 216,
                "internalName": "wLavaAhole",
                "name": new GameText("The_Hole")
            }
        }),
        new SceneSpawnBase(46, <SceneSpawnModel>{
            "enemy": "MotherlodeTREE",
            "scene": 135,
            "world": "Smolderin' Plateau",
            "map": {
                "id": 216,
                "internalName": "wLavaAhole",
                "name": new GameText("The_Hole")
            }
        }),
        new SceneSpawnBase(47, <SceneSpawnModel>{
            "enemy": "MotherlodeFISH",
            "scene": 135,
            "world": "Smolderin' Plateau",
            "map": {
                "id": 216,
                "internalName": "wLavaAhole",
                "name": new GameText("The_Hole")
            }
        }),
        new SceneSpawnBase(48, <SceneSpawnModel>{
            "enemy": "caveB",
            "scene": 135,
            "world": "Smolderin' Plateau",
            "map": {
                "id": 216,
                "internalName": "wLavaAhole",
                "name": new GameText("The_Hole")
            }
        }),
        new SceneSpawnBase(49, <SceneSpawnModel>{
            "enemy": "caveC",
            "scene": 135,
            "world": "Smolderin' Plateau",
            "map": {
                "id": 216,
                "internalName": "wLavaAhole",
                "name": new GameText("The_Hole")
            }
        }),
        new SceneSpawnBase(50, <SceneSpawnModel>{
            "enemy": "caveD",
            "scene": 135,
            "world": "Smolderin' Plateau",
            "map": {
                "id": 216,
                "internalName": "wLavaAhole",
                "name": new GameText("The_Hole")
            }
        }),
        new SceneSpawnBase(51, <SceneSpawnModel>{
            "enemy": "mimicA",
            "scene": 135,
            "world": "Smolderin' Plateau",
            "map": {
                "id": 216,
                "internalName": "wLavaAhole",
                "name": new GameText("The_Hole")
            }
        }),
        new SceneSpawnBase(52, <SceneSpawnModel>{
            "enemy": "w7a1",
            "scene": 138,
            "world": "Shimmerfin Deep",
            "map": {
                "id": 301,
                "internalName": "uAquaA1",
                "name": new GameText("Refraction_Bend")
            }
        }),
        new SceneSpawnBase(53, <SceneSpawnModel>{
            "enemy": "w7a2",
            "scene": 139,
            "world": "Shimmerfin Deep",
            "map": {
                "id": 302,
                "internalName": "uAquaA2",
                "name": new GameText("Doodle_Reef")
            }
        }),
        new SceneSpawnBase(54, <SceneSpawnModel>{
            "enemy": "Tree14",
            "scene": 139,
            "world": "Shimmerfin Deep",
            "map": {
                "id": 302,
                "internalName": "uAquaA2",
                "name": new GameText("Doodle_Reef")
            }
        }),
        new SceneSpawnBase(55, <SceneSpawnModel>{
            "enemy": "beanG",
            "scene": 14,
            "world": "Blunder Hills",
            "map": {
                "id": 14,
                "internalName": "GrasslandsC",
                "name": new GameText("Valley_Of_The_Beans")
            }
        }),
        new SceneSpawnBase(56, <SceneSpawnModel>{
            "enemy": "BirchTree",
            "scene": 14,
            "world": "Blunder Hills",
            "map": {
                "id": 14,
                "internalName": "GrasslandsC",
                "name": new GameText("Valley_Of_The_Beans")
            }
        }),
        new SceneSpawnBase(57, <SceneSpawnModel>{
            "enemy": "w7a3",
            "scene": 140,
            "world": "Shimmerfin Deep",
            "map": {
                "id": 303,
                "internalName": "uAquaA3",
                "name": new GameText("Seaweed_Street")
            }
        }),
        new SceneSpawnBase(58, <SceneSpawnModel>{
            "enemy": "w7a4",
            "scene": 141,
            "world": "Shimmerfin Deep",
            "map": {
                "id": 304,
                "internalName": "uAquaA4",
                "name": new GameText("Barnacle_Curb")
            }
        }),
        new SceneSpawnBase(59, <SceneSpawnModel>{
            "enemy": "w7a5",
            "scene": 142,
            "world": "Shimmerfin Deep",
            "map": {
                "id": 305,
                "internalName": "uAquaA5",
                "name": new GameText("Balloon_Bay")
            }
        }),
        new SceneSpawnBase(60, <SceneSpawnModel>{
            "enemy": "Prehistrium",
            "scene": 142,
            "world": "Shimmerfin Deep",
            "map": {
                "id": 305,
                "internalName": "uAquaA5",
                "name": new GameText("Balloon_Bay")
            }
        }),
        new SceneSpawnBase(61, <SceneSpawnModel>{
            "enemy": "w7a6",
            "scene": 143,
            "world": "Shimmerfin Deep",
            "map": {
                "id": 306,
                "internalName": "uAquaA6",
                "name": new GameText("The_Clamworks")
            }
        }),
        new SceneSpawnBase(62, <SceneSpawnModel>{
            "enemy": "w7a7",
            "scene": 144,
            "world": "Shimmerfin Deep",
            "map": {
                "id": 307,
                "internalName": "uAquaA7",
                "name": new GameText("Plastic_Basin")
            }
        }),
        new SceneSpawnBase(63, <SceneSpawnModel>{
            "enemy": "Bug15",
            "scene": 144,
            "world": "Shimmerfin Deep",
            "map": {
                "id": 307,
                "internalName": "uAquaA7",
                "name": new GameText("Plastic_Basin")
            }
        }),
        new SceneSpawnBase(64, <SceneSpawnModel>{
            "enemy": "w7a8",
            "scene": 145,
            "world": "Shimmerfin Deep",
            "map": {
                "id": 308,
                "internalName": "uAquaA8",
                "name": new GameText("Puffpuff_Overpass")
            }
        }),
        new SceneSpawnBase(65, <SceneSpawnModel>{
            "enemy": "w7a9",
            "scene": 146,
            "world": "Shimmerfin Deep",
            "map": {
                "id": 309,
                "internalName": "uAquaA9",
                "name": new GameText("Pinpoint_Summit")
            }
        }),
        new SceneSpawnBase(66, <SceneSpawnModel>{
            "enemy": "w7a10",
            "scene": 147,
            "world": "Shimmerfin Deep",
            "map": {
                "id": 310,
                "internalName": "uAquaA10",
                "name": new GameText("Middle_of_Nowhere")
            }
        }),
        new SceneSpawnBase(67, <SceneSpawnModel>{
            "enemy": "w7a11",
            "scene": 148,
            "world": "Shimmerfin Deep",
            "map": {
                "id": 311,
                "internalName": "uAquaA11",
                "name": new GameText("Coralcave_Outskirts")
            }
        }),
        new SceneSpawnBase(68, <SceneSpawnModel>{
            "enemy": "w7a12",
            "scene": 149,
            "world": "Shimmerfin Deep",
            "map": {
                "id": 312,
                "internalName": "uAquaA12",
                "name": new GameText("Coralcave_Perimeter")
            }
        }),
        new SceneSpawnBase(69, <SceneSpawnModel>{
            "enemy": "ratB",
            "scene": 15,
            "world": "Blunder Hills",
            "map": {
                "id": 15,
                "internalName": "SewerB",
                "name": new GameText("Rats_Nest")
            }
        }),
        new SceneSpawnBase(70, <SceneSpawnModel>{
            "enemy": "w7b1",
            "scene": 150,
            "world": "Shimmerfin Deep",
            "map": {
                "id": 315,
                "internalName": "uAquaB1",
                "name": new GameText("Deep_End_of_the_Koipond")
            }
        }),
        new SceneSpawnBase(71, <SceneSpawnModel>{
            "enemy": "w7b2",
            "scene": 151,
            "world": "Shimmerfin Deep",
            "map": {
                "id": 316,
                "internalName": "uAquaB2",
                "name": new GameText("Minefield")
            }
        }),
        new SceneSpawnBase(72, <SceneSpawnModel>{
            "enemy": "w7b3",
            "scene": 152,
            "world": "Shimmerfin Deep",
            "map": {
                "id": 317,
                "internalName": "uAquaB3",
                "name": new GameText("Pirate_Upper_Deck")
            }
        }),
        new SceneSpawnBase(73, <SceneSpawnModel>{
            "enemy": "w7b4",
            "scene": 153,
            "world": "Shimmerfin Deep",
            "map": {
                "id": 318,
                "internalName": "uAquaB4",
                "name": new GameText("Sushi_Perimeter")
            }
        }),
        new SceneSpawnBase(74, <SceneSpawnModel>{
            "enemy": "w7b5",
            "scene": 154,
            "world": "Shimmerfin Deep",
            "map": {
                "id": 319,
                "internalName": "uAquaB5",
                "name": new GameText("Jellofish_Fields")
            }
        }),
        new SceneSpawnBase(75, <SceneSpawnModel>{
            "enemy": "w7b6",
            "scene": 155,
            "world": "Shimmerfin Deep",
            "map": {
                "id": 320,
                "internalName": "uAquaB6",
                "name": new GameText("Where_the_Kelp_Meets_Trench")
            }
        }),
        new SceneSpawnBase(76, <SceneSpawnModel>{
            "enemy": "w7b1",
            "scene": 155,
            "world": "Shimmerfin Deep",
            "map": {
                "id": 320,
                "internalName": "uAquaB6",
                "name": new GameText("Where_the_Kelp_Meets_Trench")
            }
        }),
        new SceneSpawnBase(77, <SceneSpawnModel>{
            "enemy": "w7b11",
            "scene": 156,
            "world": "Shimmerfin Deep",
            "map": {
                "id": 325,
                "internalName": "uAquaB11",
                "name": new GameText("Pirate_Mess_Hall")
            }
        }),
        new SceneSpawnBase(78, <SceneSpawnModel>{
            "enemy": "w7b7",
            "scene": 157,
            "world": "Shimmerfin Deep",
            "map": {
                "id": 321,
                "internalName": "uAquaB7",
                "name": new GameText("Trench_Precipice")
            }
        }),
        new SceneSpawnBase(79, <SceneSpawnModel>{
            "enemy": "w7b12",
            "scene": 158,
            "world": "Shimmerfin Deep",
            "map": {
                "id": 326,
                "internalName": "uAquaB12",
                "name": new GameText("Dreadnaught_Chamber")
            }
        }),
        new SceneSpawnBase(80, <SceneSpawnModel>{
            "enemy": "w7b8",
            "scene": 159,
            "world": "Shimmerfin Deep",
            "map": {
                "id": 322,
                "internalName": "uAquaB8",
                "name": new GameText("The_Glowing_Underbelly")
            }
        }),
        new SceneSpawnBase(81, <SceneSpawnModel>{
            "enemy": "slimeG",
            "scene": 16,
            "world": "Blunder Hills",
            "map": {
                "id": 16,
                "internalName": "JungleA",
                "name": new GameText("Jungle_Perimeter")
            }
        }),
        new SceneSpawnBase(82, <SceneSpawnModel>{
            "enemy": "slimeB",
            "scene": 16,
            "world": "Blunder Hills",
            "map": {
                "id": 16,
                "internalName": "JungleA",
                "name": new GameText("Jungle_Perimeter")
            }
        }),
        new SceneSpawnBase(83, <SceneSpawnModel>{
            "enemy": "fm_rat",
            "scene": 160,
            "world": "Blunder Hills",
            "map": {
                "id": 43,
                "internalName": "GrasslandsH",
                "name": new GameText("The_Royal_Castle")
            }
        }),
        new SceneSpawnBase(84, <SceneSpawnModel>{
            "enemy": "w7b9",
            "scene": 161,
            "world": "Shimmerfin Deep",
            "map": {
                "id": 323,
                "internalName": "uAquaB9",
                "name": new GameText("Ancient_Fissure")
            }
        }),
        new SceneSpawnBase(85, <SceneSpawnModel>{
            "enemy": "w7b8",
            "scene": 161,
            "world": "Shimmerfin Deep",
            "map": {
                "id": 323,
                "internalName": "uAquaB9",
                "name": new GameText("Ancient_Fissure")
            }
        }),
        new SceneSpawnBase(86, <SceneSpawnModel>{
            "enemy": "w7b10",
            "scene": 162,
            "world": "Shimmerfin Deep",
            "map": {
                "id": 324,
                "internalName": "uAquaB10",
                "name": new GameText("Molten_Edge")
            }
        }),
        new SceneSpawnBase(87, <SceneSpawnModel>{
            "enemy": "w7b8",
            "scene": 162,
            "world": "Shimmerfin Deep",
            "map": {
                "id": 324,
                "internalName": "uAquaB10",
                "name": new GameText("Molten_Edge")
            }
        }),
        new SceneSpawnBase(88, <SceneSpawnModel>{
            "enemy": "Ore1",
            "scene": 163,
            "world": "Blunder Hills",
            "map": {
                "id": 3,
                "internalName": "Miningz1",
                "name": new GameText("Firespark_Gulch")
            }
        }),
        new SceneSpawnBase(89, <SceneSpawnModel>{
            "enemy": "Ore2",
            "scene": 163,
            "world": "Blunder Hills",
            "map": {
                "id": 3,
                "internalName": "Miningz1",
                "name": new GameText("Firespark_Gulch")
            }
        }),
        new SceneSpawnBase(90, <SceneSpawnModel>{
            "enemy": "Ore5",
            "scene": 164,
            "world": "Blunder Hills",
            "map": {
                "id": 33,
                "internalName": "Miningz3",
                "name": new GameText("Dwarven_Upper_Village")
            }
        }),
        new SceneSpawnBase(91, <SceneSpawnModel>{
            "enemy": "Ore6",
            "scene": 164,
            "world": "Blunder Hills",
            "map": {
                "id": 33,
                "internalName": "Miningz3",
                "name": new GameText("Dwarven_Upper_Village")
            }
        }),
        new SceneSpawnBase(92, <SceneSpawnModel>{
            "enemy": "Ore3",
            "scene": 165,
            "world": "Blunder Hills",
            "map": {
                "id": 25,
                "internalName": "Miningz2",
                "name": new GameText("Astronomer_Passageway")
            }
        }),
        new SceneSpawnBase(93, <SceneSpawnModel>{
            "enemy": "Ore4",
            "scene": 165,
            "world": "Blunder Hills",
            "map": {
                "id": 25,
                "internalName": "Miningz2",
                "name": new GameText("Astronomer_Passageway")
            }
        }),
        new SceneSpawnBase(94, <SceneSpawnModel>{
            "enemy": "Ore7",
            "scene": 166,
            "world": "Blunder Hills",
            "map": {
                "id": 34,
                "internalName": "Miningz4",
                "name": new GameText("Dwarven_Lower_Village")
            }
        }),
        new SceneSpawnBase(95, <SceneSpawnModel>{
            "enemy": "Ore8",
            "scene": 166,
            "world": "Blunder Hills",
            "map": {
                "id": 34,
                "internalName": "Miningz4",
                "name": new GameText("Dwarven_Lower_Village")
            }
        }),
        new SceneSpawnBase(96, <SceneSpawnModel>{
            "enemy": "Ore9",
            "scene": 167,
            "world": "Blunder Hills",
            "map": {
                "id": 35,
                "internalName": "Miningz5",
                "name": new GameText("Crimsondrop_Cave")
            }
        }),
        new SceneSpawnBase(97, <SceneSpawnModel>{
            "enemy": "Ore10",
            "scene": 167,
            "world": "Blunder Hills",
            "map": {
                "id": 35,
                "internalName": "Miningz5",
                "name": new GameText("Crimsondrop_Cave")
            }
        }),
        new SceneSpawnBase(98, <SceneSpawnModel>{
            "enemy": "Ore11",
            "scene": 168,
            "world": "Blunder Hills",
            "map": {
                "id": 44,
                "internalName": "Miningz6",
                "name": new GameText("Glistening_Gallows")
            }
        }),
        new SceneSpawnBase(99, <SceneSpawnModel>{
            "enemy": "Ore12",
            "scene": 168,
            "world": "Blunder Hills",
            "map": {
                "id": 44,
                "internalName": "Miningz6",
                "name": new GameText("Glistening_Gallows")
            }
        }),
        new SceneSpawnBase(100, <SceneSpawnModel>{
            "enemy": "Ore13",
            "scene": 169,
            "world": "Blunder Hills",
            "map": {
                "id": 45,
                "internalName": "Miningz7",
                "name": new GameText("Blunder_Mountain_Core")
            }
        }),
        new SceneSpawnBase(101, <SceneSpawnModel>{
            "enemy": "Ore14",
            "scene": 169,
            "world": "Blunder Hills",
            "map": {
                "id": 45,
                "internalName": "Miningz7",
                "name": new GameText("Blunder_Mountain_Core")
            }
        }),
        new SceneSpawnBase(102, <SceneSpawnModel>{
            "enemy": "Ore8",
            "scene": 169,
            "world": "Blunder Hills",
            "map": {
                "id": 45,
                "internalName": "Miningz7",
                "name": new GameText("Blunder_Mountain_Core")
            }
        }),
        new SceneSpawnBase(103, <SceneSpawnModel>{
            "enemy": "babayaga",
            "scene": 17,
            "world": "Blunder Hills",
            "map": {
                "id": 17,
                "internalName": "GrasslandsD",
                "name": new GameText("Birch_Enclave")
            }
        }),
        new SceneSpawnBase(104, <SceneSpawnModel>{
            "enemy": "mushR",
            "scene": 17,
            "world": "Blunder Hills",
            "map": {
                "id": 17,
                "internalName": "GrasslandsD",
                "name": new GameText("Birch_Enclave")
            }
        }),
        new SceneSpawnBase(105, <SceneSpawnModel>{
            "enemy": "acorn",
            "scene": 18,
            "world": "Blunder Hills",
            "map": {
                "id": 18,
                "internalName": "TreeInteriorB",
                "name": new GameText("Hollowed_Trunk")
            }
        }),
        new SceneSpawnBase(106, <SceneSpawnModel>{
            "enemy": "StumpTree",
            "scene": 18,
            "world": "Blunder Hills",
            "map": {
                "id": 18,
                "internalName": "TreeInteriorB",
                "name": new GameText("Hollowed_Trunk")
            }
        }),
        new SceneSpawnBase(107, <SceneSpawnModel>{
            "enemy": "mushPtutorial",
            "scene": 20,
            "world": "Blunder Hills",
            "map": {
                "id": 20,
                "internalName": "TutorialA",
                "name": new GameText("TutorialA")
            }
        }),
        new SceneSpawnBase(108, <SceneSpawnModel>{
            "enemy": "demonPtutorial",
            "scene": 21,
            "world": "Blunder Hills",
            "map": {
                "id": 21,
                "internalName": "TutorialB",
                "name": new GameText("TutorialB")
            }
        }),
        new SceneSpawnBase(109, <SceneSpawnModel>{
            "enemy": "Starlight",
            "scene": 21,
            "world": "Blunder Hills",
            "map": {
                "id": 21,
                "internalName": "TutorialB",
                "name": new GameText("TutorialB")
            }
        }),
        new SceneSpawnBase(110, <SceneSpawnModel>{
            "enemy": "AlienTreetutorial",
            "scene": 21,
            "world": "Blunder Hills",
            "map": {
                "id": 21,
                "internalName": "TutorialB",
                "name": new GameText("TutorialB")
            }
        }),
        new SceneSpawnBase(111, <SceneSpawnModel>{
            "enemy": "behemoth",
            "scene": 22,
            "world": "Blunder Hills",
            "map": {
                "id": 22,
                "internalName": "TutorialC",
                "name": new GameText("TutorialC")
            }
        }),
        new SceneSpawnBase(112, <SceneSpawnModel>{
            "enemy": "thermostat",
            "scene": 23,
            "world": "Blunder Hills",
            "map": {
                "id": 23,
                "internalName": "TutorialD",
                "name": new GameText("TutorialD")
            }
        }),
        new SceneSpawnBase(113, <SceneSpawnModel>{
            "enemy": "potato",
            "scene": 23,
            "world": "Blunder Hills",
            "map": {
                "id": 23,
                "internalName": "TutorialD",
                "name": new GameText("TutorialD")
            }
        }),
        new SceneSpawnBase(114, <SceneSpawnModel>{
            "enemy": "snakeG",
            "scene": 24,
            "world": "Blunder Hills",
            "map": {
                "id": 19,
                "internalName": "JungleB",
                "name": new GameText("Winding_Willows")
            }
        }),
        new SceneSpawnBase(115, <SceneSpawnModel>{
            "enemy": "carrotO",
            "scene": 25,
            "world": "Blunder Hills",
            "map": {
                "id": 24,
                "internalName": "JungleC",
                "name": new GameText("Vegetable_Patch")
            }
        }),
        new SceneSpawnBase(116, <SceneSpawnModel>{
            "enemy": "JungleTree",
            "scene": 25,
            "world": "Blunder Hills",
            "map": {
                "id": 24,
                "internalName": "JungleC",
                "name": new GameText("Vegetable_Patch")
            }
        }),
        new SceneSpawnBase(117, <SceneSpawnModel>{
            "enemy": "goblinG",
            "scene": 26,
            "world": "Blunder Hills",
            "map": {
                "id": 26,
                "internalName": "ForestA",
                "name": new GameText("Forest_Outskirts")
            }
        }),
        new SceneSpawnBase(118, <SceneSpawnModel>{
            "enemy": "plank",
            "scene": 27,
            "world": "Blunder Hills",
            "map": {
                "id": 27,
                "internalName": "ForestB",
                "name": new GameText("Encroaching_Forest_Villas")
            }
        }),
        new SceneSpawnBase(119, <SceneSpawnModel>{
            "enemy": "frogBIG",
            "scene": 28,
            "world": "Blunder Hills",
            "map": {
                "id": 28,
                "internalName": "ForestC",
                "name": new GameText("Tucked_Away")
            }
        }),
        new SceneSpawnBase(120, <SceneSpawnModel>{
            "enemy": "goblinG",
            "scene": 28,
            "world": "Blunder Hills",
            "map": {
                "id": 28,
                "internalName": "ForestC",
                "name": new GameText("Tucked_Away")
            }
        }),
        new SceneSpawnBase(121, <SceneSpawnModel>{
            "enemy": "ForestTree",
            "scene": 28,
            "world": "Blunder Hills",
            "map": {
                "id": 28,
                "internalName": "ForestC",
                "name": new GameText("Tucked_Away")
            }
        }),
        new SceneSpawnBase(122, <SceneSpawnModel>{
            "enemy": "jarSand",
            "scene": 31,
            "world": "Yum-Yum Desert",
            "map": {
                "id": 51,
                "internalName": "zDesertCalmA",
                "name": new GameText("Jar_Bridge")
            }
        }),
        new SceneSpawnBase(123, <SceneSpawnModel>{
            "enemy": "BugNest1",
            "scene": 31,
            "world": "Yum-Yum Desert",
            "map": {
                "id": 51,
                "internalName": "zDesertCalmA",
                "name": new GameText("Jar_Bridge")
            }
        }),
        new SceneSpawnBase(124, <SceneSpawnModel>{
            "enemy": "mimicA",
            "scene": 32,
            "world": "Yum-Yum Desert",
            "map": {
                "id": 52,
                "internalName": "zDesertCalmB",
                "name": new GameText("The_Mimic_Hole")
            }
        }),
        new SceneSpawnBase(125, <SceneSpawnModel>{
            "enemy": "crabcake",
            "scene": 33,
            "world": "Yum-Yum Desert",
            "map": {
                "id": 53,
                "internalName": "zDesertCalmC",
                "name": new GameText("Dessert_Dunes")
            }
        }),
        new SceneSpawnBase(126, <SceneSpawnModel>{
            "enemy": "PalmTree",
            "scene": 33,
            "world": "Yum-Yum Desert",
            "map": {
                "id": 53,
                "internalName": "zDesertCalmC",
                "name": new GameText("Dessert_Dunes")
            }
        }),
        new SceneSpawnBase(127, <SceneSpawnModel>{
            "enemy": "FishSmall",
            "scene": 35,
            "world": "Yum-Yum Desert",
            "map": {
                "id": 54,
                "internalName": "zFishingA",
                "name": new GameText("Salty_Shores")
            }
        }),
        new SceneSpawnBase(128, <SceneSpawnModel>{
            "enemy": "FishSmall",
            "scene": 36,
            "world": "Yum-Yum Desert",
            "map": {
                "id": 55,
                "internalName": "zFishingB",
                "name": new GameText("Faraway_Piers")
            }
        }),
        new SceneSpawnBase(129, <SceneSpawnModel>{
            "enemy": "coconut",
            "scene": 37,
            "world": "Yum-Yum Desert",
            "map": {
                "id": 57,
                "internalName": "zDesertMildA",
                "name": new GameText("The_Grandioso_Canyon")
            }
        }),
        new SceneSpawnBase(130, <SceneSpawnModel>{
            "enemy": "sandcastle",
            "scene": 38,
            "world": "Yum-Yum Desert",
            "map": {
                "id": 58,
                "internalName": "zDesertMildB",
                "name": new GameText("Shifty_Sandbox")
            }
        }),
        new SceneSpawnBase(131, <SceneSpawnModel>{
            "enemy": "pincermin",
            "scene": 39,
            "world": "Yum-Yum Desert",
            "map": {
                "id": 59,
                "internalName": "zDesertMildC",
                "name": new GameText("Pincer_Plateau")
            }
        }),
        new SceneSpawnBase(132, <SceneSpawnModel>{
            "enemy": "BugNest3",
            "scene": 39,
            "world": "Yum-Yum Desert",
            "map": {
                "id": 59,
                "internalName": "zDesertMildC",
                "name": new GameText("Pincer_Plateau")
            }
        }),
        new SceneSpawnBase(133, <SceneSpawnModel>{
            "enemy": "Copper",
            "scene": 4,
            "world": "Blunder Hills",
            "map": {
                "id": 6,
                "internalName": "MininggA",
                "name": new GameText("Tunnels_Entrance")
            }
        }),
        new SceneSpawnBase(134, <SceneSpawnModel>{
            "enemy": "potato",
            "scene": 40,
            "world": "Yum-Yum Desert",
            "map": {
                "id": 60,
                "internalName": "zDesertMildD",
                "name": new GameText("Slamabam_Straightaway")
            }
        }),
        new SceneSpawnBase(135, <SceneSpawnModel>{
            "enemy": "steak",
            "scene": 41,
            "world": "Yum-Yum Desert",
            "map": {
                "id": 62,
                "internalName": "zDesertNightA",
                "name": new GameText("The_Ring")
            }
        }),
        new SceneSpawnBase(136, <SceneSpawnModel>{
            "enemy": "sandgiant",
            "scene": 42,
            "world": "Yum-Yum Desert",
            "map": {
                "id": 64,
                "internalName": "zDesertNightC",
                "name": new GameText("Sands_of_Time")
            }
        }),
        new SceneSpawnBase(137, <SceneSpawnModel>{
            "enemy": "moonman",
            "scene": 43,
            "world": "Yum-Yum Desert",
            "map": {
                "id": 63,
                "internalName": "zDesertNightB",
                "name": new GameText("Up_Up_Down_Down")
            }
        }),
        new SceneSpawnBase(138, <SceneSpawnModel>{
            "enemy": "BugNest4",
            "scene": 43,
            "world": "Yum-Yum Desert",
            "map": {
                "id": 63,
                "internalName": "zDesertNightB",
                "name": new GameText("Up_Up_Down_Down")
            }
        }),
        new SceneSpawnBase(139, <SceneSpawnModel>{
            "enemy": "snailZ",
            "scene": 44,
            "world": "Yum-Yum Desert",
            "map": {
                "id": 65,
                "internalName": "zDesertNightD",
                "name": new GameText("Djonnuttown")
            }
        }),
        new SceneSpawnBase(140, <SceneSpawnModel>{
            "enemy": "mimicA",
            "scene": 45,
            "world": "Yum-Yum Desert",
            "map": {
                "id": 67,
                "internalName": "zDesertCavernA",
                "name": new GameText("Bandit_Bob's_Hideout")
            }
        }),
        new SceneSpawnBase(141, <SceneSpawnModel>{
            "enemy": "BugNest2",
            "scene": 45,
            "world": "Yum-Yum Desert",
            "map": {
                "id": 67,
                "internalName": "zDesertCavernA",
                "name": new GameText("Bandit_Bob's_Hideout")
            }
        }),
        new SceneSpawnBase(142, <SceneSpawnModel>{
            "enemy": "Gold",
            "scene": 5,
            "world": "Blunder Hills",
            "map": {
                "id": 7,
                "internalName": "MininggB",
                "name": new GameText("Freefall_Caverns")
            }
        }),
        new SceneSpawnBase(143, <SceneSpawnModel>{
            "enemy": "Iron",
            "scene": 5,
            "world": "Blunder Hills",
            "map": {
                "id": 7,
                "internalName": "MininggB",
                "name": new GameText("Freefall_Caverns")
            }
        }),
        new SceneSpawnBase(144, <SceneSpawnModel>{
            "enemy": "poopD",
            "scene": 50,
            "world": "Blunder Hills",
            "map": {
                "id": 38,
                "internalName": "SewerD",
                "name": new GameText("Meel's_Crypt")
            }
        }),
        new SceneSpawnBase(145, <SceneSpawnModel>{
            "enemy": "mushG",
            "scene": 51,
            "world": "Yum-Yum Desert",
            "map": {
                "id": 69,
                "internalName": "zDesertMummy",
                "name": new GameText("Mummy_Memorial")
            }
        }),
        new SceneSpawnBase(146, <SceneSpawnModel>{
            "enemy": "mushW",
            "scene": 52,
            "world": "Blunder Hills",
            "map": {
                "id": 31,
                "internalName": "TreeInteriorC",
                "name": new GameText("Where_the_Branches_End")
            }
        }),
        new SceneSpawnBase(147, <SceneSpawnModel>{
            "enemy": "sheep",
            "scene": 54,
            "world": "Frostbite Tundra",
            "map": {
                "id": 101,
                "internalName": "ySnowA1",
                "name": new GameText("Steep_Sheep_Ledge")
            }
        }),
        new SceneSpawnBase(148, <SceneSpawnModel>{
            "enemy": "SaharanFoal",
            "scene": 54,
            "world": "Frostbite Tundra",
            "map": {
                "id": 101,
                "internalName": "ySnowA1",
                "name": new GameText("Steep_Sheep_Ledge")
            }
        }),
        new SceneSpawnBase(149, <SceneSpawnModel>{
            "enemy": "flake",
            "scene": 55,
            "world": "Frostbite Tundra",
            "map": {
                "id": 103,
                "internalName": "ySnowA2",
                "name": new GameText("Snowfield_Outskirts")
            }
        }),
        new SceneSpawnBase(150, <SceneSpawnModel>{
            "enemy": "stache",
            "scene": 56,
            "world": "Frostbite Tundra",
            "map": {
                "id": 104,
                "internalName": "ySnowA3",
                "name": new GameText("The_Stache_Split")
            }
        }),
        new SceneSpawnBase(151, <SceneSpawnModel>{
            "enemy": "bloque",
            "scene": 57,
            "world": "Frostbite Tundra",
            "map": {
                "id": 105,
                "internalName": "ySnowB1",
                "name": new GameText("Refrigeration_Station")
            }
        }),
        new SceneSpawnBase(152, <SceneSpawnModel>{
            "enemy": "mamoth",
            "scene": 58,
            "world": "Frostbite Tundra",
            "map": {
                "id": 106,
                "internalName": "ySnowB2",
                "name": new GameText("Mamooooth_Mountain")
            }
        }),
        new SceneSpawnBase(153, <SceneSpawnModel>{
            "enemy": "BugNest5",
            "scene": 58,
            "world": "Frostbite Tundra",
            "map": {
                "id": 106,
                "internalName": "ySnowB2",
                "name": new GameText("Mamooooth_Mountain")
            }
        }),
        new SceneSpawnBase(154, <SceneSpawnModel>{
            "enemy": "snowball",
            "scene": 59,
            "world": "Frostbite Tundra",
            "map": {
                "id": 107,
                "internalName": "ySnowB3",
                "name": new GameText("Rollin'_Tundra")
            }
        }),
        new SceneSpawnBase(155, <SceneSpawnModel>{
            "enemy": "poopSmall",
            "scene": 6,
            "world": "Blunder Hills",
            "map": {
                "id": 8,
                "internalName": "SewerA",
                "name": new GameText("Ploppy_Sewers")
            }
        }),
        new SceneSpawnBase(156, <SceneSpawnModel>{
            "enemy": "ToiletTree",
            "scene": 6,
            "world": "Blunder Hills",
            "map": {
                "id": 8,
                "internalName": "SewerA",
                "name": new GameText("Ploppy_Sewers")
            }
        }),
        new SceneSpawnBase(157, <SceneSpawnModel>{
            "enemy": "penguin",
            "scene": 60,
            "world": "Frostbite Tundra",
            "map": {
                "id": 108,
                "internalName": "ySnowB4",
                "name": new GameText("Signature_Slopes")
            }
        }),
        new SceneSpawnBase(158, <SceneSpawnModel>{
            "enemy": "thermostat",
            "scene": 61,
            "world": "Frostbite Tundra",
            "map": {
                "id": 109,
                "internalName": "ySnowB5",
                "name": new GameText("Thermonuclear_Climb")
            }
        }),
        new SceneSpawnBase(159, <SceneSpawnModel>{
            "enemy": "glass",
            "scene": 62,
            "world": "Frostbite Tundra",
            "map": {
                "id": 110,
                "internalName": "ySnowC1",
                "name": new GameText("Waterlogged_Entrance")
            }
        }),
        new SceneSpawnBase(160, <SceneSpawnModel>{
            "enemy": "Tree7",
            "scene": 62,
            "world": "Frostbite Tundra",
            "map": {
                "id": 110,
                "internalName": "ySnowC1",
                "name": new GameText("Waterlogged_Entrance")
            }
        }),
        new SceneSpawnBase(161, <SceneSpawnModel>{
            "enemy": "snakeB",
            "scene": 63,
            "world": "Frostbite Tundra",
            "map": {
                "id": 111,
                "internalName": "ySnowC2",
                "name": new GameText("Cryo_Catacombs")
            }
        }),
        new SceneSpawnBase(162, <SceneSpawnModel>{
            "enemy": "speaker",
            "scene": 64,
            "world": "Frostbite Tundra",
            "map": {
                "id": 112,
                "internalName": "ySnowC3",
                "name": new GameText("Overpass_of_Sound")
            }
        }),
        new SceneSpawnBase(163, <SceneSpawnModel>{
            "enemy": "BugNest6",
            "scene": 64,
            "world": "Frostbite Tundra",
            "map": {
                "id": 112,
                "internalName": "ySnowC3",
                "name": new GameText("Overpass_of_Sound")
            }
        }),
        new SceneSpawnBase(164, <SceneSpawnModel>{
            "enemy": "eye",
            "scene": 65,
            "world": "Frostbite Tundra",
            "map": {
                "id": 113,
                "internalName": "ySnowC4",
                "name": new GameText("Crystal_Basecamp")
            }
        }),
        new SceneSpawnBase(165, <SceneSpawnModel>{
            "enemy": "ram",
            "scene": 68,
            "world": "Frostbite Tundra",
            "map": {
                "id": 116,
                "internalName": "ySnowD1",
                "name": new GameText("Wam_Wonderland")
            }
        }),
        new SceneSpawnBase(166, <SceneSpawnModel>{
            "enemy": "acorn",
            "scene": 69,
            "world": "Blunder Hills",
            "map": {
                "id": 30,
                "internalName": "TreeInteriorD",
                "name": new GameText("The_Roots")
            }
        }),
        new SceneSpawnBase(167, <SceneSpawnModel>{
            "enemy": "poopSmall",
            "scene": 7,
            "world": "Blunder Hills",
            "map": {
                "id": 9,
                "internalName": "SewerC",
                "name": new GameText("The_Office")
            }
        }),
        new SceneSpawnBase(168, <SceneSpawnModel>{
            "enemy": "poopBig",
            "scene": 7,
            "world": "Blunder Hills",
            "map": {
                "id": 9,
                "internalName": "SewerC",
                "name": new GameText("The_Office")
            }
        }),
        new SceneSpawnBase(169, <SceneSpawnModel>{
            "enemy": "skele2",
            "scene": 70,
            "world": "Frostbite Tundra",
            "map": {
                "id": 117,
                "internalName": "ySnowD2",
                "name": new GameText("Hell_Hath_Frozen_Over")
            }
        }),
        new SceneSpawnBase(170, <SceneSpawnModel>{
            "enemy": "frogG",
            "scene": 71,
            "world": "Blunder Hills",
            "map": {
                "id": 39,
                "internalName": "GrasslandsE",
                "name": new GameText("Grandfrog's_Backyard")
            }
        }),
        new SceneSpawnBase(171, <SceneSpawnModel>{
            "enemy": "Critter1",
            "scene": 71,
            "world": "Blunder Hills",
            "map": {
                "id": 39,
                "internalName": "GrasslandsE",
                "name": new GameText("Grandfrog's_Backyard")
            }
        }),
        new SceneSpawnBase(172, <SceneSpawnModel>{
            "enemy": "JungleTree",
            "scene": 72,
            "world": "Blunder Hills",
            "map": {
                "id": 40,
                "internalName": "Dungeon1",
                "name": new GameText("Grandfrog's_Gazebo")
            }
        }),
        new SceneSpawnBase(173, <SceneSpawnModel>{
            "enemy": "mimicA",
            "scene": 73,
            "world": "Yum-Yum Desert",
            "map": {
                "id": 70,
                "internalName": "zDesertCavernB",
                "name": new GameText("Heaty_Hole")
            }
        }),
        new SceneSpawnBase(174, <SceneSpawnModel>{
            "enemy": "Critter3",
            "scene": 73,
            "world": "Yum-Yum Desert",
            "map": {
                "id": 70,
                "internalName": "zDesertCavernB",
                "name": new GameText("Heaty_Hole")
            }
        }),
        new SceneSpawnBase(175, <SceneSpawnModel>{
            "enemy": "rockS",
            "scene": 74,
            "world": "Yum-Yum Desert",
            "map": {
                "id": 71,
                "internalName": "Dungeon2",
                "name": new GameText("Gravel_Tomb")
            }
        }),
        new SceneSpawnBase(176, <SceneSpawnModel>{
            "enemy": "Tree7",
            "scene": 76,
            "world": "Frostbite Tundra",
            "map": {
                "id": 119,
                "internalName": "Dungeon3",
                "name": new GameText("Igloo's_Basement")
            }
        }),
        new SceneSpawnBase(177, <SceneSpawnModel>{
            "enemy": "Plat",
            "scene": 76,
            "world": "Frostbite Tundra",
            "map": {
                "id": 119,
                "internalName": "Dungeon3",
                "name": new GameText("Igloo's_Basement")
            }
        }),
        new SceneSpawnBase(178, <SceneSpawnModel>{
            "enemy": "FishSmall",
            "scene": 76,
            "world": "Frostbite Tundra",
            "map": {
                "id": 119,
                "internalName": "Dungeon3",
                "name": new GameText("Igloo's_Basement")
            }
        }),
        new SceneSpawnBase(179, <SceneSpawnModel>{
            "enemy": "sheep",
            "scene": 77,
            "world": "Frostbite Tundra",
            "map": {
                "id": 118,
                "internalName": "ySnowA4",
                "name": new GameText("Inside_the_Igloo")
            }
        }),
        new SceneSpawnBase(180, <SceneSpawnModel>{
            "enemy": "Critter6",
            "scene": 77,
            "world": "Frostbite Tundra",
            "map": {
                "id": 118,
                "internalName": "ySnowA4",
                "name": new GameText("Inside_the_Igloo")
            }
        }),
        new SceneSpawnBase(181, <SceneSpawnModel>{
            "enemy": "mushP",
            "scene": 79,
            "world": "Hyperion Nebula",
            "map": {
                "id": 151,
                "internalName": "xSpaceA1",
                "name": new GameText("Spaceway_Raceway")
            }
        }),
        new SceneSpawnBase(182, <SceneSpawnModel>{
            "enemy": "Plat",
            "scene": 8,
            "world": "Blunder Hills",
            "map": {
                "id": 10,
                "internalName": "MininggC",
                "name": new GameText("The_Ol'_Straightaway")
            }
        }),
        new SceneSpawnBase(183, <SceneSpawnModel>{
            "enemy": "Dementia",
            "scene": 8,
            "world": "Blunder Hills",
            "map": {
                "id": 10,
                "internalName": "MininggC",
                "name": new GameText("The_Ol'_Straightaway")
            }
        }),
        new SceneSpawnBase(184, <SceneSpawnModel>{
            "enemy": "w4a2",
            "scene": 80,
            "world": "Hyperion Nebula",
            "map": {
                "id": 152,
                "internalName": "xSpaceA2",
                "name": new GameText("TV_Outpost")
            }
        }),
        new SceneSpawnBase(185, <SceneSpawnModel>{
            "enemy": "w4a3",
            "scene": 81,
            "world": "Hyperion Nebula",
            "map": {
                "id": 153,
                "internalName": "xSpaceA3",
                "name": new GameText("Donut_Drive-In")
            }
        }),
        new SceneSpawnBase(186, <SceneSpawnModel>{
            "enemy": "demonP",
            "scene": 82,
            "world": "Hyperion Nebula",
            "map": {
                "id": 154,
                "internalName": "xSpaceA4",
                "name": new GameText("Outskirts_of_Fallstar_Isle")
            }
        }),
        new SceneSpawnBase(187, <SceneSpawnModel>{
            "enemy": "AlienTree",
            "scene": 82,
            "world": "Hyperion Nebula",
            "map": {
                "id": 154,
                "internalName": "xSpaceA4",
                "name": new GameText("Outskirts_of_Fallstar_Isle")
            }
        }),
        new SceneSpawnBase(188, <SceneSpawnModel>{
            "enemy": "w4b2",
            "scene": 83,
            "world": "Hyperion Nebula",
            "map": {
                "id": 155,
                "internalName": "xSpaceB1",
                "name": new GameText("Mountainous_Deugh")
            }
        }),
        new SceneSpawnBase(189, <SceneSpawnModel>{
            "enemy": "w4b1",
            "scene": 84,
            "world": "Hyperion Nebula",
            "map": {
                "id": 156,
                "internalName": "xSpaceB2",
                "name": new GameText("Wurm_Highway")
            }
        }),
        new SceneSpawnBase(190, <SceneSpawnModel>{
            "enemy": "w4b3",
            "scene": 85,
            "world": "Hyperion Nebula",
            "map": {
                "id": 157,
                "internalName": "xSpaceB3",
                "name": new GameText("Jelly_Cube_Bridge")
            }
        }),
        new SceneSpawnBase(191, <SceneSpawnModel>{
            "enemy": "BugNest7",
            "scene": 85,
            "world": "Hyperion Nebula",
            "map": {
                "id": 157,
                "internalName": "xSpaceB3",
                "name": new GameText("Jelly_Cube_Bridge")
            }
        }),
        new SceneSpawnBase(192, <SceneSpawnModel>{
            "enemy": "Critter10",
            "scene": 86,
            "world": "Hyperion Nebula",
            "map": {
                "id": 158,
                "internalName": "xSpaceB4",
                "name": new GameText("Cocoa_Tunnel")
            }
        }),
        new SceneSpawnBase(193, <SceneSpawnModel>{
            "enemy": "w4b4",
            "scene": 86,
            "world": "Hyperion Nebula",
            "map": {
                "id": 158,
                "internalName": "xSpaceB4",
                "name": new GameText("Cocoa_Tunnel")
            }
        }),
        new SceneSpawnBase(194, <SceneSpawnModel>{
            "enemy": "w4b5",
            "scene": 88,
            "world": "Hyperion Nebula",
            "map": {
                "id": 159,
                "internalName": "xSpaceB5",
                "name": new GameText("Standstill_Plains")
            }
        }),
        new SceneSpawnBase(195, <SceneSpawnModel>{
            "enemy": "Tree8",
            "scene": 88,
            "world": "Hyperion Nebula",
            "map": {
                "id": 159,
                "internalName": "xSpaceB5",
                "name": new GameText("Standstill_Plains")
            }
        }),
        new SceneSpawnBase(196, <SceneSpawnModel>{
            "enemy": "w4c1",
            "scene": 89,
            "world": "Hyperion Nebula",
            "map": {
                "id": 160,
                "internalName": "xSpaceC1",
                "name": new GameText("Shelled_Shores")
            }
        }),
        new SceneSpawnBase(197, <SceneSpawnModel>{
            "enemy": "BugNest8",
            "scene": 89,
            "world": "Hyperion Nebula",
            "map": {
                "id": 160,
                "internalName": "xSpaceC1",
                "name": new GameText("Shelled_Shores")
            }
        }),
        new SceneSpawnBase(198, <SceneSpawnModel>{
            "enemy": "Void",
            "scene": 9,
            "world": "Blunder Hills",
            "map": {
                "id": 11,
                "internalName": "MininggD",
                "name": new GameText("Echoing_Egress")
            }
        }),
        new SceneSpawnBase(199, <SceneSpawnModel>{
            "enemy": "Lustre",
            "scene": 9,
            "world": "Blunder Hills",
            "map": {
                "id": 11,
                "internalName": "MininggD",
                "name": new GameText("Echoing_Egress")
            }
        }),
        new SceneSpawnBase(200, <SceneSpawnModel>{
            "enemy": "w4c2",
            "scene": 90,
            "world": "Hyperion Nebula",
            "map": {
                "id": 161,
                "internalName": "xSpaceC2",
                "name": new GameText("The_Untraveled_Octopath")
            }
        }),
        new SceneSpawnBase(201, <SceneSpawnModel>{
            "enemy": "w4c3",
            "scene": 91,
            "world": "Hyperion Nebula",
            "map": {
                "id": 162,
                "internalName": "xSpaceC3",
                "name": new GameText("Flamboyant_Bayou")
            }
        }),
        new SceneSpawnBase(202, <SceneSpawnModel>{
            "enemy": "w4c4",
            "scene": 92,
            "world": "Hyperion Nebula",
            "map": {
                "id": 163,
                "internalName": "xSpaceC4",
                "name": new GameText("Enclave_of_Eyes")
            }
        }),
        new SceneSpawnBase(203, <SceneSpawnModel>{
            "enemy": "FishMed",
            "scene": 93,
            "world": "Yum-Yum Desert",
            "map": {
                "id": 61,
                "internalName": "zFishingC",
                "name": new GameText("Deepwater_Docks")
            }
        }),
        new SceneSpawnBase(204, <SceneSpawnModel>{
            "enemy": "w5a1",
            "scene": 96,
            "world": "Smolderin' Plateau",
            "map": {
                "id": 201,
                "internalName": "wLavaA1",
                "name": new GameText("Naut_Sake_Perimeter")
            }
        }),
        new SceneSpawnBase(205, <SceneSpawnModel>{
            "enemy": "w5a2",
            "scene": 97,
            "world": "Smolderin' Plateau",
            "map": {
                "id": 202,
                "internalName": "wLavaA2",
                "name": new GameText("Niagrilled_Falls")
            }
        }),
        new SceneSpawnBase(206, <SceneSpawnModel>{
            "enemy": "w5a3",
            "scene": 98,
            "world": "Smolderin' Plateau",
            "map": {
                "id": 203,
                "internalName": "wLavaA3",
                "name": new GameText("The_Killer_Roundabout")
            }
        }),
        new SceneSpawnBase(207, <SceneSpawnModel>{
            "enemy": "Tree9",
            "scene": 98,
            "world": "Smolderin' Plateau",
            "map": {
                "id": 203,
                "internalName": "wLavaA3",
                "name": new GameText("The_Killer_Roundabout")
            }
        }),
        new SceneSpawnBase(208, <SceneSpawnModel>{
            "enemy": "w5a4",
            "scene": 99,
            "world": "Smolderin' Plateau",
            "map": {
                "id": 204,
                "internalName": "wLavaA4",
                "name": new GameText("Cracker_Jack_Lake")
            }
        })    
]
}
