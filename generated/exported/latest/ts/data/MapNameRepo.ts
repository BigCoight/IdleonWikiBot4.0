import { GameText } from '../model/gameText';
import { MapNameModel } from '../model/mapNameModel';

export class MapNameBase { constructor(public id: string, public data: MapNameModel) { } }



export const initMapNameRepo = () => {
    return [    
        new MapNameBase("GrasslandaTown", <MapNameModel>{
            "id": 0,
            "internalName": "GrasslandaTown",
            "name": new GameText("Blunder_Hills")
        }),
        new MapNameBase("GrasslandsA", <MapNameModel>{
            "id": 1,
            "internalName": "GrasslandsA",
            "name": new GameText("Spore_Meadows")
        }),
        new MapNameBase("GrasslandsB", <MapNameModel>{
            "id": 2,
            "internalName": "GrasslandsB",
            "name": new GameText("Froggy_Fields")
        }),
        new MapNameBase("Miningz1", <MapNameModel>{
            "id": 3,
            "internalName": "Miningz1",
            "name": new GameText("Firespark_Gulch")
        }),
        new MapNameBase("PlayerSelect", <MapNameModel>{
            "id": 4,
            "internalName": "PlayerSelect",
            "name": new GameText("PlayerSelect")
        }),
        new MapNameBase("MininggA", <MapNameModel>{
            "id": 6,
            "internalName": "MininggA",
            "name": new GameText("Tunnels_Entrance")
        }),
        new MapNameBase("MininggB", <MapNameModel>{
            "id": 7,
            "internalName": "MininggB",
            "name": new GameText("Freefall_Caverns")
        }),
        new MapNameBase("SewerA", <MapNameModel>{
            "id": 8,
            "internalName": "SewerA",
            "name": new GameText("Ploppy_Sewers")
        }),
        new MapNameBase("SewerC", <MapNameModel>{
            "id": 9,
            "internalName": "SewerC",
            "name": new GameText("The_Office")
        }),
        new MapNameBase("MininggC", <MapNameModel>{
            "id": 10,
            "internalName": "MininggC",
            "name": new GameText("The_Ol'_Straightaway")
        }),
        new MapNameBase("MininggD", <MapNameModel>{
            "id": 11,
            "internalName": "MininggD",
            "name": new GameText("Echoing_Egress")
        }),
        new MapNameBase("MininggE", <MapNameModel>{
            "id": 12,
            "internalName": "MininggE",
            "name": new GameText("Slip_Slidy_Ledges")
        }),
        new MapNameBase("TreeInteriorA", <MapNameModel>{
            "id": 13,
            "internalName": "TreeInteriorA",
            "name": new GameText("The_Base_Of_The_Bark")
        }),
        new MapNameBase("GrasslandsC", <MapNameModel>{
            "id": 14,
            "internalName": "GrasslandsC",
            "name": new GameText("Valley_Of_The_Beans")
        }),
        new MapNameBase("SewerB", <MapNameModel>{
            "id": 15,
            "internalName": "SewerB",
            "name": new GameText("Rats_Nest")
        }),
        new MapNameBase("JungleA", <MapNameModel>{
            "id": 16,
            "internalName": "JungleA",
            "name": new GameText("Jungle_Perimeter")
        }),
        new MapNameBase("GrasslandsD", <MapNameModel>{
            "id": 17,
            "internalName": "GrasslandsD",
            "name": new GameText("Birch_Enclave")
        }),
        new MapNameBase("TreeInteriorB", <MapNameModel>{
            "id": 18,
            "internalName": "TreeInteriorB",
            "name": new GameText("Hollowed_Trunk")
        }),
        new MapNameBase("JungleB", <MapNameModel>{
            "id": 19,
            "internalName": "JungleB",
            "name": new GameText("Winding_Willows")
        }),
        new MapNameBase("TutorialA", <MapNameModel>{
            "id": 20,
            "internalName": "TutorialA",
            "name": new GameText("TutorialA")
        }),
        new MapNameBase("TutorialB", <MapNameModel>{
            "id": 21,
            "internalName": "TutorialB",
            "name": new GameText("TutorialB")
        }),
        new MapNameBase("TutorialC", <MapNameModel>{
            "id": 22,
            "internalName": "TutorialC",
            "name": new GameText("TutorialC")
        }),
        new MapNameBase("TutorialD", <MapNameModel>{
            "id": 23,
            "internalName": "TutorialD",
            "name": new GameText("TutorialD")
        }),
        new MapNameBase("JungleC", <MapNameModel>{
            "id": 24,
            "internalName": "JungleC",
            "name": new GameText("Vegetable_Patch")
        }),
        new MapNameBase("Miningz2", <MapNameModel>{
            "id": 25,
            "internalName": "Miningz2",
            "name": new GameText("Astronomer_Passageway")
        }),
        new MapNameBase("ForestA", <MapNameModel>{
            "id": 26,
            "internalName": "ForestA",
            "name": new GameText("Forest_Outskirts")
        }),
        new MapNameBase("ForestB", <MapNameModel>{
            "id": 27,
            "internalName": "ForestB",
            "name": new GameText("Encroaching_Forest_Villas")
        }),
        new MapNameBase("ForestC", <MapNameModel>{
            "id": 28,
            "internalName": "ForestC",
            "name": new GameText("Tucked_Away")
        }),
        new MapNameBase("ForestBOSS", <MapNameModel>{
            "id": 29,
            "internalName": "ForestBOSS",
            "name": new GameText("End_Of_The_Road")
        }),
        new MapNameBase("TreeInteriorD", <MapNameModel>{
            "id": 30,
            "internalName": "TreeInteriorD",
            "name": new GameText("The_Roots")
        }),
        new MapNameBase("TreeInteriorC", <MapNameModel>{
            "id": 31,
            "internalName": "TreeInteriorC",
            "name": new GameText("Where_the_Branches_End")
        }),
        new MapNameBase("MininggF", <MapNameModel>{
            "id": 32,
            "internalName": "MininggF",
            "name": new GameText("Motherlode_Pit")
        }),
        new MapNameBase("Miningz3", <MapNameModel>{
            "id": 33,
            "internalName": "Miningz3",
            "name": new GameText("Dwarven_Upper_Village")
        }),
        new MapNameBase("Miningz4", <MapNameModel>{
            "id": 34,
            "internalName": "Miningz4",
            "name": new GameText("Dwarven_Lower_Village")
        }),
        new MapNameBase("Miningz5", <MapNameModel>{
            "id": 35,
            "internalName": "Miningz5",
            "name": new GameText("Crimsondrop_Cave")
        }),
        new MapNameBase("ColosseumA", <MapNameModel>{
            "id": 36,
            "internalName": "ColosseumA",
            "name": new GameText("Dewdrop_Colosseum")
        }),
        new MapNameBase("JungleGAME", <MapNameModel>{
            "id": 37,
            "internalName": "JungleGAME",
            "name": new GameText("Spike_Surprise")
        }),
        new MapNameBase("SewerD", <MapNameModel>{
            "id": 38,
            "internalName": "SewerD",
            "name": new GameText("Meel's_Crypt")
        }),
        new MapNameBase("GrasslandsE", <MapNameModel>{
            "id": 39,
            "internalName": "GrasslandsE",
            "name": new GameText("Grandfrog's_Backyard")
        }),
        new MapNameBase("Dungeon1", <MapNameModel>{
            "id": 40,
            "internalName": "Dungeon1",
            "name": new GameText("Grandfrog's_Gazebo")
        }),
        new MapNameBase("GrasslandsF", <MapNameModel>{
            "id": 41,
            "internalName": "GrasslandsF",
            "name": new GameText("Pet_Park")
        }),
        new MapNameBase("GrasslandsG", <MapNameModel>{
            "id": 42,
            "internalName": "GrasslandsG",
            "name": new GameText("Grand_Owl_Perch")
        }),
        new MapNameBase("GrasslandsH", <MapNameModel>{
            "id": 43,
            "internalName": "GrasslandsH",
            "name": new GameText("The_Royal_Castle")
        }),
        new MapNameBase("Miningz6", <MapNameModel>{
            "id": 44,
            "internalName": "Miningz6",
            "name": new GameText("Glistening_Gallows")
        }),
        new MapNameBase("Miningz7", <MapNameModel>{
            "id": 45,
            "internalName": "Miningz7",
            "name": new GameText("Blunder_Mountain_Core")
        }),
        new MapNameBase("zDesertaTown", <MapNameModel>{
            "id": 50,
            "internalName": "zDesertaTown",
            "name": new GameText("YumYum_Grotto")
        }),
        new MapNameBase("zDesertCalmA", <MapNameModel>{
            "id": 51,
            "internalName": "zDesertCalmA",
            "name": new GameText("Jar_Bridge")
        }),
        new MapNameBase("zDesertCalmB", <MapNameModel>{
            "id": 52,
            "internalName": "zDesertCalmB",
            "name": new GameText("The_Mimic_Hole")
        }),
        new MapNameBase("zDesertCalmC", <MapNameModel>{
            "id": 53,
            "internalName": "zDesertCalmC",
            "name": new GameText("Dessert_Dunes")
        }),
        new MapNameBase("zFishingA", <MapNameModel>{
            "id": 54,
            "internalName": "zFishingA",
            "name": new GameText("Salty_Shores")
        }),
        new MapNameBase("zFishingB", <MapNameModel>{
            "id": 55,
            "internalName": "zFishingB",
            "name": new GameText("Faraway_Piers")
        }),
        new MapNameBase("zDesertMildA", <MapNameModel>{
            "id": 57,
            "internalName": "zDesertMildA",
            "name": new GameText("The_Grandioso_Canyon")
        }),
        new MapNameBase("zDesertMildB", <MapNameModel>{
            "id": 58,
            "internalName": "zDesertMildB",
            "name": new GameText("Shifty_Sandbox")
        }),
        new MapNameBase("zDesertMildC", <MapNameModel>{
            "id": 59,
            "internalName": "zDesertMildC",
            "name": new GameText("Pincer_Plateau")
        }),
        new MapNameBase("zDesertMildD", <MapNameModel>{
            "id": 60,
            "internalName": "zDesertMildD",
            "name": new GameText("Slamabam_Straightaway")
        }),
        new MapNameBase("zFishingC", <MapNameModel>{
            "id": 61,
            "internalName": "zFishingC",
            "name": new GameText("Deepwater_Docks")
        }),
        new MapNameBase("zDesertNightA", <MapNameModel>{
            "id": 62,
            "internalName": "zDesertNightA",
            "name": new GameText("The_Ring")
        }),
        new MapNameBase("zDesertNightB", <MapNameModel>{
            "id": 63,
            "internalName": "zDesertNightB",
            "name": new GameText("Up_Up_Down_Down")
        }),
        new MapNameBase("zDesertNightC", <MapNameModel>{
            "id": 64,
            "internalName": "zDesertNightC",
            "name": new GameText("Sands_of_Time")
        }),
        new MapNameBase("zDesertNightD", <MapNameModel>{
            "id": 65,
            "internalName": "zDesertNightD",
            "name": new GameText("Djonnuttown")
        }),
        new MapNameBase("zDesertNightZboss", <MapNameModel>{
            "id": 66,
            "internalName": "zDesertNightZboss",
            "name": new GameText("Efaunt's_Tomb")
        }),
        new MapNameBase("zDesertCavernA", <MapNameModel>{
            "id": 67,
            "internalName": "zDesertCavernA",
            "name": new GameText("Bandit_Bob's_Hideout")
        }),
        new MapNameBase("ColosseumB", <MapNameModel>{
            "id": 68,
            "internalName": "ColosseumB",
            "name": new GameText("Sandstone_Colosseum")
        }),
        new MapNameBase("zDesertMummy", <MapNameModel>{
            "id": 69,
            "internalName": "zDesertMummy",
            "name": new GameText("Mummy_Memorial")
        }),
        new MapNameBase("zDesertCavernB", <MapNameModel>{
            "id": 70,
            "internalName": "zDesertCavernB",
            "name": new GameText("Heaty_Hole")
        }),
        new MapNameBase("Dungeon2", <MapNameModel>{
            "id": 71,
            "internalName": "Dungeon2",
            "name": new GameText("Gravel_Tomb")
        }),
        new MapNameBase("zFishingD", <MapNameModel>{
            "id": 72,
            "internalName": "zFishingD",
            "name": new GameText("YumYum_Islands")
        }),
        new MapNameBase("zDesertCalmD", <MapNameModel>{
            "id": 73,
            "internalName": "zDesertCalmD",
            "name": new GameText("The_Oasis")
        }),
        new MapNameBase("ySnowaTown", <MapNameModel>{
            "id": 100,
            "internalName": "ySnowaTown",
            "name": new GameText("Frostbite_Towndra")
        }),
        new MapNameBase("ySnowA1", <MapNameModel>{
            "id": 101,
            "internalName": "ySnowA1",
            "name": new GameText("Steep_Sheep_Ledge")
        }),
        new MapNameBase("ySnowZ1", <MapNameModel>{
            "id": 102,
            "internalName": "ySnowZ1",
            "name": new GameText("Trappers_Folley")
        }),
        new MapNameBase("ySnowA2", <MapNameModel>{
            "id": 103,
            "internalName": "ySnowA2",
            "name": new GameText("Snowfield_Outskirts")
        }),
        new MapNameBase("ySnowA3", <MapNameModel>{
            "id": 104,
            "internalName": "ySnowA3",
            "name": new GameText("The_Stache_Split")
        }),
        new MapNameBase("ySnowB1", <MapNameModel>{
            "id": 105,
            "internalName": "ySnowB1",
            "name": new GameText("Refrigeration_Station")
        }),
        new MapNameBase("ySnowB2", <MapNameModel>{
            "id": 106,
            "internalName": "ySnowB2",
            "name": new GameText("Mamooooth_Mountain")
        }),
        new MapNameBase("ySnowB3", <MapNameModel>{
            "id": 107,
            "internalName": "ySnowB3",
            "name": new GameText("Rollin'_Tundra")
        }),
        new MapNameBase("ySnowB4", <MapNameModel>{
            "id": 108,
            "internalName": "ySnowB4",
            "name": new GameText("Signature_Slopes")
        }),
        new MapNameBase("ySnowB5", <MapNameModel>{
            "id": 109,
            "internalName": "ySnowB5",
            "name": new GameText("Thermonuclear_Climb")
        }),
        new MapNameBase("ySnowC1", <MapNameModel>{
            "id": 110,
            "internalName": "ySnowC1",
            "name": new GameText("Waterlogged_Entrance")
        }),
        new MapNameBase("ySnowC2", <MapNameModel>{
            "id": 111,
            "internalName": "ySnowC2",
            "name": new GameText("Cryo_Catacombs")
        }),
        new MapNameBase("ySnowC3", <MapNameModel>{
            "id": 112,
            "internalName": "ySnowC3",
            "name": new GameText("Overpass_of_Sound")
        }),
        new MapNameBase("ySnowC4", <MapNameModel>{
            "id": 113,
            "internalName": "ySnowC4",
            "name": new GameText("Crystal_Basecamp")
        }),
        new MapNameBase("ySnowCBOSS", <MapNameModel>{
            "id": 114,
            "internalName": "ySnowCBOSS",
            "name": new GameText("Chizoar's_Cavern")
        }),
        new MapNameBase("ColosseumC", <MapNameModel>{
            "id": 115,
            "internalName": "ColosseumC",
            "name": new GameText("Coldsnap_Colosseum")
        }),
        new MapNameBase("ySnowD1", <MapNameModel>{
            "id": 116,
            "internalName": "ySnowD1",
            "name": new GameText("Wam_Wonderland")
        }),
        new MapNameBase("ySnowD2", <MapNameModel>{
            "id": 117,
            "internalName": "ySnowD2",
            "name": new GameText("Hell_Hath_Frozen_Over")
        }),
        new MapNameBase("ySnowA4", <MapNameModel>{
            "id": 118,
            "internalName": "ySnowA4",
            "name": new GameText("Inside_the_Igloo")
        }),
        new MapNameBase("Dungeon3", <MapNameModel>{
            "id": 119,
            "internalName": "Dungeon3",
            "name": new GameText("Igloo's_Basement")
        }),
        new MapNameBase("ySnowD3", <MapNameModel>{
            "id": 120,
            "internalName": "ySnowD3",
            "name": new GameText("Equinox_Valley")
        }),
        new MapNameBase("xSpaceaaTown", <MapNameModel>{
            "id": 150,
            "internalName": "xSpaceaaTown",
            "name": new GameText("Outer_World_Town")
        }),
        new MapNameBase("xSpaceA1", <MapNameModel>{
            "id": 151,
            "internalName": "xSpaceA1",
            "name": new GameText("Spaceway_Raceway")
        }),
        new MapNameBase("xSpaceA2", <MapNameModel>{
            "id": 152,
            "internalName": "xSpaceA2",
            "name": new GameText("TV_Outpost")
        }),
        new MapNameBase("xSpaceA3", <MapNameModel>{
            "id": 153,
            "internalName": "xSpaceA3",
            "name": new GameText("Donut_Drive-In")
        }),
        new MapNameBase("xSpaceA4", <MapNameModel>{
            "id": 154,
            "internalName": "xSpaceA4",
            "name": new GameText("Outskirts_of_Fallstar_Isle")
        }),
        new MapNameBase("xSpaceB1", <MapNameModel>{
            "id": 155,
            "internalName": "xSpaceB1",
            "name": new GameText("Mountainous_Deugh")
        }),
        new MapNameBase("xSpaceB2", <MapNameModel>{
            "id": 156,
            "internalName": "xSpaceB2",
            "name": new GameText("Wurm_Highway")
        }),
        new MapNameBase("xSpaceB3", <MapNameModel>{
            "id": 157,
            "internalName": "xSpaceB3",
            "name": new GameText("Jelly_Cube_Bridge")
        }),
        new MapNameBase("xSpaceB4", <MapNameModel>{
            "id": 158,
            "internalName": "xSpaceB4",
            "name": new GameText("Cocoa_Tunnel")
        }),
        new MapNameBase("xSpaceB5", <MapNameModel>{
            "id": 159,
            "internalName": "xSpaceB5",
            "name": new GameText("Standstill_Plains")
        }),
        new MapNameBase("xSpaceC1", <MapNameModel>{
            "id": 160,
            "internalName": "xSpaceC1",
            "name": new GameText("Shelled_Shores")
        }),
        new MapNameBase("xSpaceC2", <MapNameModel>{
            "id": 161,
            "internalName": "xSpaceC2",
            "name": new GameText("The_Untraveled_Octopath")
        }),
        new MapNameBase("xSpaceC3", <MapNameModel>{
            "id": 162,
            "internalName": "xSpaceC3",
            "name": new GameText("Flamboyant_Bayou")
        }),
        new MapNameBase("xSpaceC4", <MapNameModel>{
            "id": 163,
            "internalName": "xSpaceC4",
            "name": new GameText("Enclave_of_Eyes")
        }),
        new MapNameBase("ColosseumD", <MapNameModel>{
            "id": 164,
            "internalName": "ColosseumD",
            "name": new GameText("Astro_Colosseum")
        }),
        new MapNameBase("xSpaceCBOSS", <MapNameModel>{
            "id": 165,
            "internalName": "xSpaceCBOSS",
            "name": new GameText("Enclave_a_la_Troll")
        }),
        new MapNameBase("xSpaceRift", <MapNameModel>{
            "id": 166,
            "internalName": "xSpaceRift",
            "name": new GameText("The_Rift")
        }),
        new MapNameBase("wLavaaTown", <MapNameModel>{
            "id": 200,
            "internalName": "wLavaaTown",
            "name": new GameText("Magma_Rivertown")
        }),
        new MapNameBase("wLavaA1", <MapNameModel>{
            "id": 201,
            "internalName": "wLavaA1",
            "name": new GameText("Naut_Sake_Perimeter")
        }),
        new MapNameBase("wLavaA2", <MapNameModel>{
            "id": 202,
            "internalName": "wLavaA2",
            "name": new GameText("Niagrilled_Falls")
        }),
        new MapNameBase("wLavaA3", <MapNameModel>{
            "id": 203,
            "internalName": "wLavaA3",
            "name": new GameText("The_Killer_Roundabout")
        }),
        new MapNameBase("wLavaA4", <MapNameModel>{
            "id": 204,
            "internalName": "wLavaA4",
            "name": new GameText("Cracker_Jack_Lake")
        }),
        new MapNameBase("wLavaA5", <MapNameModel>{
            "id": 205,
            "internalName": "wLavaA5",
            "name": new GameText("The_Great_Molehill")
        }),
        new MapNameBase("wLavaB1", <MapNameModel>{
            "id": 206,
            "internalName": "wLavaB1",
            "name": new GameText("Erruption_River")
        }),
        new MapNameBase("wLavaB2", <MapNameModel>{
            "id": 207,
            "internalName": "wLavaB2",
            "name": new GameText("Mount_Doomish")
        }),
        new MapNameBase("wLavaB3", <MapNameModel>{
            "id": 208,
            "internalName": "wLavaB3",
            "name": new GameText("OJ_Bay")
        }),
        new MapNameBase("wLavaB4", <MapNameModel>{
            "id": 209,
            "internalName": "wLavaB4",
            "name": new GameText("Lampar_Lake")
        }),
        new MapNameBase("wLavaB5", <MapNameModel>{
            "id": 210,
            "internalName": "wLavaB5",
            "name": new GameText("Spitfire_River")
        }),
        new MapNameBase("wLavaB6", <MapNameModel>{
            "id": 211,
            "internalName": "wLavaB6",
            "name": new GameText("Miner_Mole_Outskirts")
        }),
        new MapNameBase("wLavaC1", <MapNameModel>{
            "id": 212,
            "internalName": "wLavaC1",
            "name": new GameText("Crawly_Catacombs")
        }),
        new MapNameBase("wLavaC2", <MapNameModel>{
            "id": 213,
            "internalName": "wLavaC2",
            "name": new GameText("The_Worm_Nest")
        }),
        new MapNameBase("wLavaCBOSS", <MapNameModel>{
            "id": 214,
            "internalName": "wLavaCBOSS",
            "name": new GameText("KattleKruk's_Volcano")
        }),
        new MapNameBase("ColosseumE", <MapNameModel>{
            "id": 215,
            "internalName": "ColosseumE",
            "name": new GameText("Molten_Colosseum")
        }),
        new MapNameBase("wLavaAhole", <MapNameModel>{
            "id": 216,
            "internalName": "wLavaAhole",
            "name": new GameText("The_Hole")
        }),
        new MapNameBase("vSpiritaTown", <MapNameModel>{
            "id": 250,
            "internalName": "vSpiritaTown",
            "name": new GameText("Spirit_Village")
        }),
        new MapNameBase("vSpiritA1", <MapNameModel>{
            "id": 251,
            "internalName": "vSpiritA1",
            "name": new GameText("Gooble_Goop_Creek")
        }),
        new MapNameBase("vSpiritA2", <MapNameModel>{
            "id": 252,
            "internalName": "vSpiritA2",
            "name": new GameText("Picnic_Bridgeways")
        }),
        new MapNameBase("vSpiritA3", <MapNameModel>{
            "id": 253,
            "internalName": "vSpiritA3",
            "name": new GameText("Irrigation_Station")
        }),
        new MapNameBase("vSpiritA4", <MapNameModel>{
            "id": 254,
            "internalName": "vSpiritA4",
            "name": new GameText("Troll_Playground")
        }),
        new MapNameBase("vSpiritA5", <MapNameModel>{
            "id": 255,
            "internalName": "vSpiritA5",
            "name": new GameText("Edge_of_the_Valley")
        }),
        new MapNameBase("vSpiritB1", <MapNameModel>{
            "id": 256,
            "internalName": "vSpiritB1",
            "name": new GameText("Bamboo_Laboredge")
        }),
        new MapNameBase("vSpiritB2", <MapNameModel>{
            "id": 257,
            "internalName": "vSpiritB2",
            "name": new GameText("Lightway_Path")
        }),
        new MapNameBase("vSpiritB3", <MapNameModel>{
            "id": 258,
            "internalName": "vSpiritB3",
            "name": new GameText("Troll_Broodnest")
        }),
        new MapNameBase("vSpiritB4", <MapNameModel>{
            "id": 259,
            "internalName": "vSpiritB4",
            "name": new GameText("Above_the_Clouds")
        }),
        new MapNameBase("vSpiritC1", <MapNameModel>{
            "id": 260,
            "internalName": "vSpiritC1",
            "name": new GameText("Sleepy_Skyline")
        }),
        new MapNameBase("vSpiritC2", <MapNameModel>{
            "id": 261,
            "internalName": "vSpiritC2",
            "name": new GameText("Dozey_Dogpark")
        }),
        new MapNameBase("vSpiritD1", <MapNameModel>{
            "id": 262,
            "internalName": "vSpiritD1",
            "name": new GameText("Yolkrock_Basin")
        }),
        new MapNameBase("vSpiritD2", <MapNameModel>{
            "id": 263,
            "internalName": "vSpiritD2",
            "name": new GameText("Chieftain_Stairway")
        }),
        new MapNameBase("vSpiritD3", <MapNameModel>{
            "id": 264,
            "internalName": "vSpiritD3",
            "name": new GameText("Emperor's_Castle_Doorstep")
        }),
        new MapNameBase("ColosseumF", <MapNameModel>{
            "id": 265,
            "internalName": "ColosseumF",
            "name": new GameText("Whimsical_Colosseum")
        }),
        new MapNameBase("vSpiritCBOSS", <MapNameModel>{
            "id": 266,
            "internalName": "vSpiritCBOSS",
            "name": new GameText("Emperor's_Castle")
        }),
        new MapNameBase("uAquaaTown", <MapNameModel>{
            "id": 300,
            "internalName": "uAquaaTown",
            "name": new GameText("Shimmerfin_Grove")
        }),
        new MapNameBase("uAquaA1", <MapNameModel>{
            "id": 301,
            "internalName": "uAquaA1",
            "name": new GameText("Refraction_Bend")
        }),
        new MapNameBase("uAquaA2", <MapNameModel>{
            "id": 302,
            "internalName": "uAquaA2",
            "name": new GameText("Doodle_Reef")
        }),
        new MapNameBase("uAquaA3", <MapNameModel>{
            "id": 303,
            "internalName": "uAquaA3",
            "name": new GameText("Seaweed_Street")
        }),
        new MapNameBase("uAquaA4", <MapNameModel>{
            "id": 304,
            "internalName": "uAquaA4",
            "name": new GameText("Barnacle_Curb")
        }),
        new MapNameBase("uAquaA5", <MapNameModel>{
            "id": 305,
            "internalName": "uAquaA5",
            "name": new GameText("Balloon_Bay")
        }),
        new MapNameBase("uAquaA6", <MapNameModel>{
            "id": 306,
            "internalName": "uAquaA6",
            "name": new GameText("The_Clamworks")
        }),
        new MapNameBase("uAquaA7", <MapNameModel>{
            "id": 307,
            "internalName": "uAquaA7",
            "name": new GameText("Plastic_Basin")
        }),
        new MapNameBase("uAquaA8", <MapNameModel>{
            "id": 308,
            "internalName": "uAquaA8",
            "name": new GameText("Puffpuff_Overpass")
        }),
        new MapNameBase("uAquaA9", <MapNameModel>{
            "id": 309,
            "internalName": "uAquaA9",
            "name": new GameText("Pinpoint_Summit")
        }),
        new MapNameBase("uAquaA10", <MapNameModel>{
            "id": 310,
            "internalName": "uAquaA10",
            "name": new GameText("Middle_of_Nowhere")
        }),
        new MapNameBase("uAquaA11", <MapNameModel>{
            "id": 311,
            "internalName": "uAquaA11",
            "name": new GameText("Coralcave_Outskirts")
        }),
        new MapNameBase("uAquaA12", <MapNameModel>{
            "id": 312,
            "internalName": "uAquaA12",
            "name": new GameText("Coralcave_Perimeter")
        }),
        new MapNameBase("uAquaA13", <MapNameModel>{
            "id": 313,
            "internalName": "uAquaA13",
            "name": new GameText("Unused")
        }),
        new MapNameBase("uAquaA14", <MapNameModel>{
            "id": 314,
            "internalName": "uAquaA14",
            "name": new GameText("Unused")
        }),
        new MapNameBase("uAquaB1", <MapNameModel>{
            "id": 315,
            "internalName": "uAquaB1",
            "name": new GameText("Deep_End_of_the_Koipond")
        }),
        new MapNameBase("uAquaB2", <MapNameModel>{
            "id": 316,
            "internalName": "uAquaB2",
            "name": new GameText("Minefield")
        }),
        new MapNameBase("uAquaB3", <MapNameModel>{
            "id": 317,
            "internalName": "uAquaB3",
            "name": new GameText("Pirate_Upper_Deck")
        }),
        new MapNameBase("uAquaB4", <MapNameModel>{
            "id": 318,
            "internalName": "uAquaB4",
            "name": new GameText("Sushi_Perimeter")
        }),
        new MapNameBase("uAquaB5", <MapNameModel>{
            "id": 319,
            "internalName": "uAquaB5",
            "name": new GameText("Jellofish_Fields")
        }),
        new MapNameBase("uAquaB6", <MapNameModel>{
            "id": 320,
            "internalName": "uAquaB6",
            "name": new GameText("Where_the_Kelp_Meets_Trench")
        }),
        new MapNameBase("uAquaB7", <MapNameModel>{
            "id": 321,
            "internalName": "uAquaB7",
            "name": new GameText("Trench_Precipice")
        }),
        new MapNameBase("uAquaB8", <MapNameModel>{
            "id": 322,
            "internalName": "uAquaB8",
            "name": new GameText("The_Glowing_Underbelly")
        }),
        new MapNameBase("uAquaB9", <MapNameModel>{
            "id": 323,
            "internalName": "uAquaB9",
            "name": new GameText("Ancient_Fissure")
        }),
        new MapNameBase("uAquaB10", <MapNameModel>{
            "id": 324,
            "internalName": "uAquaB10",
            "name": new GameText("Molten_Edge")
        }),
        new MapNameBase("uAquaB11", <MapNameModel>{
            "id": 325,
            "internalName": "uAquaB11",
            "name": new GameText("Pirate_Mess_Hall")
        }),
        new MapNameBase("uAquaB12", <MapNameModel>{
            "id": 326,
            "internalName": "uAquaB12",
            "name": new GameText("Dreadnaught_Chamber")
        })    
]
}
