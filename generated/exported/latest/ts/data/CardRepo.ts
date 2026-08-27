import { CardModel } from '../model/cardModel';

export class CardBase { constructor(public index: number, public data: CardModel) { } }



export const initCardRepo = () => {
    return [    
        new CardBase(0, <CardModel>{
            "monster": "mushG",
            "id": "A0",
            "x1": 5,
            "effect": "+{ Base HP",
            "x2": 12,
            "displayName": "Green Mushroom Card",
            "category": "Blunder Hills",
            "order": 1
        }),
        new CardBase(1, <CardModel>{
            "monster": "mushR",
            "id": "A1",
            "x1": 10,
            "effect": "+{ Base LUK",
            "x2": 3,
            "displayName": "Red Mushroom Card",
            "category": "Blunder Hills",
            "order": 2
        }),
        new CardBase(2, <CardModel>{
            "monster": "frogG",
            "id": "A2",
            "x1": 6,
            "effect": "+{ Base MP",
            "x2": 10,
            "displayName": "Frog Card",
            "category": "Blunder Hills",
            "order": 3
        }),
        new CardBase(3, <CardModel>{
            "monster": "beanG",
            "id": "A3",
            "x1": 7,
            "effect": "+{ Base Damage",
            "x2": 7,
            "displayName": "Bored Bean Card",
            "category": "Blunder Hills",
            "order": 4
        }),
        new CardBase(4, <CardModel>{
            "monster": "slimeG",
            "id": "A4",
            "x1": 8,
            "effect": "+{ Base WIS",
            "x2": 2,
            "displayName": "Slime Card",
            "category": "Blunder Hills",
            "order": 5
        }),
        new CardBase(5, <CardModel>{
            "monster": "snakeG",
            "id": "A5",
            "x1": 9,
            "effect": "+{ Move Spd",
            "x2": 1,
            "displayName": "Baby Boa Card",
            "category": "Blunder Hills",
            "order": 6
        }),
        new CardBase(6, <CardModel>{
            "monster": "carrotO",
            "id": "A6",
            "x1": 10,
            "effect": "+{ Base AGI",
            "x2": 2,
            "displayName": "Carrotman Card",
            "category": "Blunder Hills",
            "order": 7
        }),
        new CardBase(7, <CardModel>{
            "monster": "goblinG",
            "id": "A7",
            "x1": 10,
            "effect": "+{% Total HP",
            "x2": 2,
            "displayName": "Glublin Card",
            "category": "Blunder Hills",
            "order": 8
        }),
        new CardBase(8, <CardModel>{
            "monster": "plank",
            "id": "A8",
            "x1": 10,
            "effect": "+{ Base STR",
            "x2": 2,
            "displayName": "Wode Board Card",
            "category": "Blunder Hills",
            "order": 9
        }),
        new CardBase(9, <CardModel>{
            "monster": "frogBIG",
            "id": "A9",
            "x1": 10,
            "effect": "+{% Card Drop Chance",
            "x2": 5,
            "displayName": "Gigafrog Card",
            "category": "Blunder Hills",
            "order": 10
        }),
        new CardBase(10, <CardModel>{
            "monster": "poopSmall",
            "id": "A10",
            "x1": 10,
            "effect": "+{% Crystal Mob Spawn Chance",
            "x2": 10,
            "displayName": "Poop Card",
            "category": "Blunder Hills",
            "order": 11
        }),
        new CardBase(11, <CardModel>{
            "monster": "ratB",
            "id": "A11",
            "x1": 10,
            "effect": "+{% Critical Chance",
            "x2": 1,
            "displayName": "Rat Card",
            "category": "Blunder Hills",
            "order": 12
        }),
        new CardBase(12, <CardModel>{
            "monster": "branch",
            "id": "A12",
            "x1": 10,
            "effect": "+{ Base WIS",
            "x2": 5,
            "displayName": "Walking Stick Card",
            "category": "Blunder Hills",
            "order": 13
        }),
        new CardBase(13, <CardModel>{
            "monster": "acorn",
            "id": "A13",
            "x1": 10,
            "effect": "+{% Money from Monsters",
            "x2": 5,
            "displayName": "Nutto Card",
            "category": "Blunder Hills",
            "order": 14
        }),
        new CardBase(14, <CardModel>{
            "monster": "Crystal0",
            "id": "A14",
            "x1": 3,
            "effect": "+{% Total Drop Rate",
            "x2": 5,
            "displayName": "Crystal Carrot Card",
            "category": "Blunder Hills",
            "order": 15
        }),
        new CardBase(15, <CardModel>{
            "monster": "mushW",
            "id": "A16",
            "x1": 10,
            "effect": "+{% Total Accuracy",
            "x2": 5,
            "displayName": "Wood Mushroom Card",
            "category": "Blunder Hills",
            "order": 16
        }),
        new CardBase(16, <CardModel>{
            "monster": "jarSand",
            "id": "B1",
            "x1": 10,
            "effect": "+{% EXP Conversion from Talent",
            "x2": 12,
            "displayName": "Sandy Pot Card",
            "category": "Yum Yum Desert",
            "order": 1
        }),
        new CardBase(17, <CardModel>{
            "monster": "mimicA",
            "id": "B2",
            "x1": 10,
            "effect": "+{% Total Drop Rate",
            "x2": 2,
            "displayName": "Mimic Card",
            "category": "Yum Yum Desert",
            "order": 2
        }),
        new CardBase(18, <CardModel>{
            "monster": "crabcake",
            "id": "B3",
            "x1": 10,
            "effect": "+{% To not consume Food",
            "x2": 5,
            "displayName": "Crabcake Card",
            "category": "Yum Yum Desert",
            "order": 3
        }),
        new CardBase(19, <CardModel>{
            "monster": "coconut",
            "id": "B4",
            "x1": 10,
            "effect": "+{ Base AGI",
            "x2": 5,
            "displayName": "Mafioso Card",
            "category": "Yum Yum Desert",
            "order": 4
        }),
        new CardBase(20, <CardModel>{
            "monster": "sandcastle",
            "id": "B5",
            "x1": 10,
            "effect": "+{% Total Accuracy",
            "x2": 4,
            "displayName": "Sand Castle Card",
            "category": "Yum Yum Desert",
            "order": 5
        }),
        new CardBase(21, <CardModel>{
            "monster": "pincermin",
            "id": "B6",
            "x1": 10,
            "effect": "+{ Weapon Power",
            "x2": 1,
            "displayName": "Pincermin Card",
            "category": "Yum Yum Desert",
            "order": 6
        }),
        new CardBase(22, <CardModel>{
            "monster": "potato",
            "id": "B7",
            "x1": 10,
            "effect": "+{% Critical Damage",
            "x2": 3,
            "displayName": "Mashed Potato Card",
            "category": "Yum Yum Desert",
            "order": 7
        }),
        new CardBase(23, <CardModel>{
            "monster": "steak",
            "id": "B8",
            "x1": 10,
            "effect": "+{ Base STR",
            "x2": 5,
            "displayName": "Tyson Card",
            "category": "Yum Yum Desert",
            "order": 8
        }),
        new CardBase(24, <CardModel>{
            "monster": "moonman",
            "id": "B9",
            "x1": 10,
            "effect": "+{% Monster EXP While Active",
            "x2": 8,
            "displayName": "Moonmoon Card",
            "category": "Yum Yum Desert",
            "order": 9
        }),
        new CardBase(25, <CardModel>{
            "monster": "sandgiant",
            "id": "B10",
            "x1": 10,
            "effect": "+{% Minimum Damage",
            "x2": 2,
            "displayName": "Sand Giant Card",
            "category": "Yum Yum Desert",
            "order": 10
        }),
        new CardBase(26, <CardModel>{
            "monster": "snailZ",
            "id": "B11",
            "x1": 10,
            "effect": "+{% Card Drop Chance",
            "x2": 8,
            "displayName": "Snelbie Card",
            "category": "Yum Yum Desert",
            "order": 11
        }),
        new CardBase(27, <CardModel>{
            "monster": "shovelR",
            "id": "B12",
            "x1": 10,
            "effect": "+{ Base LUK",
            "x2": 6,
            "displayName": "Dig Doug Card",
            "category": "Yum Yum Desert",
            "order": 12
        }),
        new CardBase(28, <CardModel>{
            "monster": "Crystal1",
            "id": "B13",
            "x1": 3,
            "effect": "+{% EXP from monsters",
            "x2": 2,
            "displayName": "Crystal Crabal Card",
            "category": "Yum Yum Desert",
            "order": 13
        }),
        new CardBase(29, <CardModel>{
            "monster": "Bandit_Bob",
            "id": "B14",
            "x1": 1,
            "effect": "+{% Money from Monsters",
            "x2": 1,
            "displayName": "Bandit Bob Card",
            "category": "Yum Yum Desert",
            "order": 14
        }),
        new CardBase(30, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{%",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Yum Yum Desert",
            "order": 15
        }),
        new CardBase(31, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{%",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Yum Yum Desert",
            "order": 16
        }),
        new CardBase(32, <CardModel>{
            "monster": "Copper",
            "id": "C1",
            "x1": 10,
            "effect": "+{ Base accuracy",
            "x2": 4,
            "displayName": "Copper Ore Card",
            "category": "Easy Resources",
            "order": 1
        }),
        new CardBase(33, <CardModel>{
            "monster": "Iron",
            "id": "C2",
            "x1": 10,
            "effect": "+{% Total Mining Efficiency",
            "x2": 5,
            "displayName": "Iron Ore Card",
            "category": "Easy Resources",
            "order": 2
        }),
        new CardBase(34, <CardModel>{
            "monster": "Gold",
            "id": "C3",
            "x1": 10,
            "effect": "+{% Mining EXP",
            "x2": 5,
            "displayName": "Gold Ore Card",
            "category": "Easy Resources",
            "order": 3
        }),
        new CardBase(35, <CardModel>{
            "monster": "ForgeA",
            "id": "C16",
            "x1": 10,
            "effect": "+{% Smithing EXP (Passive)",
            "x2": 4,
            "displayName": "Fire Forge Card",
            "category": "Easy Resources",
            "order": 4
        }),
        new CardBase(36, <CardModel>{
            "monster": "OakTree",
            "id": "C4",
            "x1": 10,
            "effect": "+{ Base Defence",
            "x2": 3,
            "displayName": "Oak Logs Card",
            "category": "Easy Resources",
            "order": 5
        }),
        new CardBase(37, <CardModel>{
            "monster": "BirchTree",
            "id": "C5",
            "x1": 10,
            "effect": "+{% Total Choppin Efficiency",
            "x2": 5,
            "displayName": "Bleach Logs Card",
            "category": "Easy Resources",
            "order": 6
        }),
        new CardBase(38, <CardModel>{
            "monster": "JungleTree",
            "id": "C6",
            "x1": 10,
            "effect": "+{% Choppin EXP",
            "x2": 5,
            "displayName": "Jungle Logs Card",
            "category": "Easy Resources",
            "order": 7
        }),
        new CardBase(39, <CardModel>{
            "monster": "ForestTree",
            "id": "C7",
            "x1": 10,
            "effect": "+{% EXP Conversion from Talent",
            "x2": 8,
            "displayName": "Forest Fibres Card",
            "category": "Easy Resources",
            "order": 8
        }),
        new CardBase(40, <CardModel>{
            "monster": "Fish1",
            "id": "C8",
            "x1": 10,
            "effect": "+{% Total MP",
            "x2": 3,
            "displayName": "Goldfish Card",
            "category": "Easy Resources",
            "order": 9
        }),
        new CardBase(41, <CardModel>{
            "monster": "Fish2",
            "id": "C9",
            "x1": 10,
            "effect": "+{% Total Fishing Efficiency",
            "x2": 5,
            "displayName": "Hermit Can Card",
            "category": "Easy Resources",
            "order": 10
        }),
        new CardBase(42, <CardModel>{
            "monster": "Fish3",
            "id": "C10",
            "x1": 10,
            "effect": "+{% Fishing EXP",
            "x2": 5,
            "displayName": "Jellyfish Card",
            "category": "Easy Resources",
            "order": 11
        }),
        new CardBase(43, <CardModel>{
            "monster": "Bug1",
            "id": "C11",
            "x1": 10,
            "effect": "+{% Monster EXP While Active",
            "x2": 4,
            "displayName": "Fly Card",
            "category": "Easy Resources",
            "order": 12
        }),
        new CardBase(44, <CardModel>{
            "monster": "Bug2",
            "id": "C12",
            "x1": 10,
            "effect": "+{% Total Catching Efficiency",
            "x2": 5,
            "displayName": "Butterfly Card",
            "category": "Easy Resources",
            "order": 13
        }),
        new CardBase(45, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{%",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Easy Resources",
            "order": 14
        }),
        new CardBase(46, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{%",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Easy Resources",
            "order": 15
        }),
        new CardBase(47, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{%",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Easy Resources",
            "order": 16
        }),
        new CardBase(48, <CardModel>{
            "monster": "Plat",
            "id": "D2",
            "x1": 10,
            "effect": "+{% Mining Away Gains",
            "x2": 2,
            "displayName": "Platinum Ore Card",
            "category": "Medium Resources",
            "order": 1
        }),
        new CardBase(49, <CardModel>{
            "monster": "Dementia",
            "id": "D1",
            "x1": 10,
            "effect": "+{% Mining Speed",
            "x2": 4,
            "displayName": "Dementia Ore Card",
            "category": "Medium Resources",
            "order": 2
        }),
        new CardBase(50, <CardModel>{
            "monster": "Void",
            "id": "D3",
            "x1": 10,
            "effect": "+{% Total Mining Efficiency",
            "x2": 6,
            "displayName": "Void Ore Card",
            "category": "Medium Resources",
            "order": 3
        }),
        new CardBase(51, <CardModel>{
            "monster": "Lustre",
            "id": "D4",
            "x1": 10,
            "effect": "+{% Mining Speed",
            "x2": 5,
            "displayName": "Lustre Ore Card",
            "category": "Medium Resources",
            "order": 4
        }),
        new CardBase(52, <CardModel>{
            "monster": "ForgeB",
            "id": "D16",
            "x1": 10,
            "effect": "+{% Smithing EXP (Passive)",
            "x2": 7,
            "displayName": "Cinder Forge Card",
            "category": "Medium Resources",
            "order": 5
        }),
        new CardBase(53, <CardModel>{
            "monster": "PalmTree",
            "id": "D7",
            "x1": 10,
            "effect": "+{% Choppin Away Gains",
            "x2": 2,
            "displayName": "Tropilogs Card",
            "category": "Medium Resources",
            "order": 6
        }),
        new CardBase(54, <CardModel>{
            "monster": "ToiletTree",
            "id": "D5",
            "x1": 10,
            "effect": "+{% Choppin Speed",
            "x2": 4,
            "displayName": "Potty Rolls Card",
            "category": "Medium Resources",
            "order": 7
        }),
        new CardBase(55, <CardModel>{
            "monster": "StumpTree",
            "id": "D6",
            "x1": 10,
            "effect": "+{% Total Accuracy",
            "x2": 3,
            "displayName": "Veiny Logs Card",
            "category": "Medium Resources",
            "order": 8
        }),
        new CardBase(56, <CardModel>{
            "monster": "SaharanFoal",
            "id": "D8",
            "x1": 10,
            "effect": "+{% Choppin Away Gains",
            "x2": 2.5,
            "displayName": "Tundra Logs Card",
            "category": "Medium Resources",
            "order": 9
        }),
        new CardBase(57, <CardModel>{
            "monster": "Tree7",
            "id": "F2",
            "x1": 10,
            "effect": "+{% Choppin Speed",
            "x2": 6,
            "displayName": "Wispy Lumber Card",
            "category": "Medium Resources",
            "order": 10
        }),
        new CardBase(58, <CardModel>{
            "monster": "AlienTree",
            "id": "F13",
            "x1": 10,
            "effect": "+{% Total Choppin Efficiency",
            "x2": 8,
            "displayName": "Alien Hive Chunk Card",
            "category": "Medium Resources",
            "order": 11
        }),
        new CardBase(59, <CardModel>{
            "monster": "Tree8",
            "id": "F12",
            "x1": 10,
            "effect": "+{% Choppin Speed",
            "x2": 7,
            "displayName": "Cubed Logs Card",
            "category": "Medium Resources",
            "order": 12
        }),
        new CardBase(60, <CardModel>{
            "monster": "Fish4",
            "id": "D11",
            "x1": 10,
            "effect": "+{% Fishing Away Gains",
            "x2": 2,
            "displayName": "Bloach Card",
            "category": "Medium Resources",
            "order": 13
        }),
        new CardBase(61, <CardModel>{
            "monster": "Fish5",
            "id": "F20",
            "x1": 8,
            "effect": "+{% Total Fishing Efficiency",
            "x2": 8,
            "displayName": "Skelefish Card",
            "category": "Medium Resources",
            "order": 14
        }),
        new CardBase(62, <CardModel>{
            "monster": "Fish6",
            "id": "F21",
            "x1": 10,
            "effect": "+{% Fishing Speed",
            "x2": 4,
            "displayName": "Sand Shark Card",
            "category": "Medium Resources",
            "order": 15
        }),
        new CardBase(63, <CardModel>{
            "monster": "Fish7",
            "id": "F22",
            "x1": 10,
            "effect": "+{% Fishing EXP",
            "x2": 10,
            "displayName": "Manta Ray Card",
            "category": "Medium Resources",
            "order": 16
        }),
        new CardBase(64, <CardModel>{
            "monster": "Fish8",
            "id": "F23",
            "x1": 10,
            "effect": "+{% Fishing Away Gains",
            "x2": 3,
            "displayName": "Kraken Card",
            "category": "Medium Resources",
            "order": 17
        }),
        new CardBase(65, <CardModel>{
            "monster": "Bug3",
            "id": "D10",
            "x1": 10,
            "effect": "+{% Catching EXP",
            "x2": 5,
            "displayName": "Sentient Cereal Card",
            "category": "Medium Resources",
            "order": 18
        }),
        new CardBase(66, <CardModel>{
            "monster": "Bug4",
            "id": "D9",
            "x1": 10,
            "effect": "+{% Catching Away Gains",
            "x2": 2,
            "displayName": "Fruitfly Card",
            "category": "Medium Resources",
            "order": 19
        }),
        new CardBase(67, <CardModel>{
            "monster": "Bug5",
            "id": "F8",
            "x1": 10,
            "effect": "+{% Total Catching Efficiency",
            "x2": 7,
            "displayName": "Mosquisnow Card",
            "category": "Medium Resources",
            "order": 20
        }),
        new CardBase(68, <CardModel>{
            "monster": "Bug6",
            "id": "F9",
            "x1": 10,
            "effect": "+{% Catching Away Gains",
            "x2": 2.5,
            "displayName": "Flycicle Card",
            "category": "Medium Resources",
            "order": 21
        }),
        new CardBase(69, <CardModel>{
            "monster": "Bug7",
            "id": "F14",
            "x1": 10,
            "effect": "+{% Total Catching Efficiency",
            "x2": 8,
            "displayName": "Worker Bee Card",
            "category": "Medium Resources",
            "order": 22
        }),
        new CardBase(70, <CardModel>{
            "monster": "SoulCard1",
            "id": "D17",
            "x1": 3,
            "effect": "+{% Defence from Equipment",
            "x2": 3,
            "displayName": "Forest Soul Card",
            "category": "Medium Resources",
            "order": 23
        }),
        new CardBase(71, <CardModel>{
            "monster": "SoulCard2",
            "id": "D18",
            "x1": 3,
            "effect": "+{ Starting Pts in Worship",
            "x2": 4,
            "displayName": "Dune Soul Card",
            "category": "Medium Resources",
            "order": 24
        }),
        new CardBase(72, <CardModel>{
            "monster": "SoulCard3",
            "id": "F3",
            "x1": 3,
            "effect": "+{ Starting Pts in Worship",
            "x2": 6,
            "displayName": "Rooted Soul Card",
            "category": "Medium Resources",
            "order": 25
        }),
        new CardBase(73, <CardModel>{
            "monster": "SoulCard4",
            "id": "F10",
            "x1": 4,
            "effect": "+{% Max Charge",
            "x2": 7,
            "displayName": "Frigid Soul Card",
            "category": "Medium Resources",
            "order": 26
        }),
        new CardBase(74, <CardModel>{
            "monster": "CritterCard1",
            "id": "D19",
            "x1": 4,
            "effect": "+{% Shiny Critter Chance",
            "x2": 3,
            "displayName": "Froge Card",
            "category": "Medium Resources",
            "order": 27
        }),
        new CardBase(75, <CardModel>{
            "monster": "CritterCard2",
            "id": "D20",
            "x1": 4,
            "effect": "+{% Trapping Efficiency",
            "x2": 5,
            "displayName": "Crabbo Card",
            "category": "Medium Resources",
            "order": 28
        }),
        new CardBase(76, <CardModel>{
            "monster": "CritterCard3",
            "id": "D21",
            "x1": 4,
            "effect": "+{% Trapping EXP",
            "x2": 5,
            "displayName": "Scorpie Card",
            "category": "Medium Resources",
            "order": 29
        }),
        new CardBase(77, <CardModel>{
            "monster": "CritterCard4",
            "id": "F4",
            "x1": 4,
            "effect": "+{% Shiny Critter Chance",
            "x2": 5,
            "displayName": "Mousey Card",
            "category": "Medium Resources",
            "order": 30
        }),
        new CardBase(78, <CardModel>{
            "monster": "CritterCard5",
            "id": "F5",
            "x1": 4,
            "effect": "+{% EXP from monsters",
            "x2": 1.25,
            "displayName": "Owlio Card",
            "category": "Medium Resources",
            "order": 31
        }),
        new CardBase(79, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{%",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Medium Resources",
            "order": 32
        }),
        new CardBase(80, <CardModel>{
            "monster": "sheep",
            "id": "E0",
            "x1": 11,
            "effect": "+{% Defence from Equipment",
            "x2": 3,
            "displayName": "Sheepie Card",
            "category": "Frostbite Tundra",
            "order": 1
        }),
        new CardBase(81, <CardModel>{
            "monster": "flake",
            "id": "E1",
            "x1": 12,
            "effect": "+{ Base STR",
            "x2": 7,
            "displayName": "Frost Flake Card",
            "category": "Frostbite Tundra",
            "order": 2
        }),
        new CardBase(82, <CardModel>{
            "monster": "stache",
            "id": "E2",
            "x1": 13,
            "effect": "+{% Card Drop Chance",
            "x2": 9,
            "displayName": "Sir Stache Card",
            "category": "Frostbite Tundra",
            "order": 3
        }),
        new CardBase(83, <CardModel>{
            "monster": "bloque",
            "id": "E3",
            "x1": 14,
            "effect": "+{ Base AGI",
            "x2": 7,
            "displayName": "Bloque Card",
            "category": "Frostbite Tundra",
            "order": 4
        }),
        new CardBase(84, <CardModel>{
            "monster": "mamoth",
            "id": "E4",
            "x1": 15,
            "effect": "+{% Total HP",
            "x2": 3.5,
            "displayName": "Mamooth Card",
            "category": "Frostbite Tundra",
            "order": 5
        }),
        new CardBase(85, <CardModel>{
            "monster": "snowball",
            "id": "E5",
            "x1": 15,
            "effect": "+{% Total Damage",
            "x2": 3,
            "displayName": "Snowman Card",
            "category": "Frostbite Tundra",
            "order": 6
        }),
        new CardBase(86, <CardModel>{
            "monster": "penguin",
            "id": "E6",
            "x1": 15,
            "effect": "+{ Base WIS",
            "x2": 7,
            "displayName": "Penguin Card",
            "category": "Frostbite Tundra",
            "order": 7
        }),
        new CardBase(87, <CardModel>{
            "monster": "thermostat",
            "id": "E7",
            "x1": 15,
            "effect": "+{% Critical Damage",
            "x2": 4,
            "displayName": "Thermister Card",
            "category": "Frostbite Tundra",
            "order": 8
        }),
        new CardBase(88, <CardModel>{
            "monster": "glass",
            "id": "E8",
            "x1": 17,
            "effect": "+{ Base LUK",
            "x2": 7,
            "displayName": "Quenchie Card",
            "category": "Frostbite Tundra",
            "order": 9
        }),
        new CardBase(89, <CardModel>{
            "monster": "snakeB",
            "id": "E9",
            "x1": 17,
            "effect": "+{% MP regen rate",
            "x2": 5,
            "displayName": "Cryosnake Card",
            "category": "Frostbite Tundra",
            "order": 10
        }),
        new CardBase(90, <CardModel>{
            "monster": "speaker",
            "id": "E10",
            "x1": 17,
            "effect": "+{% Total Drop Rate",
            "x2": 3.5,
            "displayName": "Bop Box Card",
            "category": "Frostbite Tundra",
            "order": 11
        }),
        new CardBase(91, <CardModel>{
            "monster": "eye",
            "id": "E11",
            "x1": 17,
            "effect": "+{% Total Accuracy",
            "x2": 5,
            "displayName": "Neyeptune Card",
            "category": "Frostbite Tundra",
            "order": 12
        }),
        new CardBase(92, <CardModel>{
            "monster": "ram",
            "id": "E14",
            "x1": 20,
            "effect": "+{ Weapon Power",
            "x2": 2,
            "displayName": "Dedotated Ram Card",
            "category": "Frostbite Tundra",
            "order": 13
        }),
        new CardBase(93, <CardModel>{
            "monster": "skele",
            "id": "E12",
            "x1": 15,
            "effect": "+{% Critical Chance",
            "x2": 1,
            "displayName": "Xylobone Card",
            "category": "Frostbite Tundra",
            "order": 14
        }),
        new CardBase(94, <CardModel>{
            "monster": "skele2",
            "id": "E13",
            "x1": 15,
            "effect": "+{% Total Damage",
            "x2": 3,
            "displayName": "Bloodbone Card",
            "category": "Frostbite Tundra",
            "order": 15
        }),
        new CardBase(95, <CardModel>{
            "monster": "Crystal2",
            "id": "E15",
            "x1": 10,
            "effect": "+{% EXP from monsters",
            "x2": 3,
            "displayName": "Crystal Cattle Card",
            "category": "Frostbite Tundra",
            "order": 16
        }),
        new CardBase(96, <CardModel>{
            "monster": "Starfire",
            "id": "F16",
            "x1": 12,
            "effect": "+{% Mining EXP",
            "x2": 8,
            "displayName": "Starfire Ore Card",
            "category": "Hard Resources",
            "order": 1
        }),
        new CardBase(97, <CardModel>{
            "monster": "Dreadlo",
            "id": "F29",
            "x1": 15,
            "effect": "+{% Mining Away Gains",
            "x2": 3,
            "displayName": "Dreadlo Ore Card",
            "category": "Hard Resources",
            "order": 2
        }),
        new CardBase(98, <CardModel>{
            "monster": "Godshard",
            "id": "F39",
            "x1": 400,
            "effect": "+{% Forge Cap and SPD (Passive)",
            "x2": 30,
            "displayName": "Godshard Ore Card",
            "category": "Hard Resources",
            "order": 3
        }),
        new CardBase(99, <CardModel>{
            "monster": "Prehistrium",
            "id": "F44",
            "x1": 5000,
            "effect": "+{% Mining Away Gains",
            "x2": 5,
            "displayName": "Prehistrium Ore Card",
            "category": "Hard Resources",
            "order": 4
        }),
        new CardBase(100, <CardModel>{
            "monster": "Tree9",
            "id": "F24",
            "x1": 12,
            "effect": "+{% Choppin Away Gains",
            "x2": 3,
            "displayName": "Maple Logs Card",
            "category": "Hard Resources",
            "order": 5
        }),
        new CardBase(101, <CardModel>{
            "monster": "Tree10",
            "id": "F25",
            "x1": 15,
            "effect": "+{% Choppin Speed",
            "x2": 8,
            "displayName": "Dandielogs Card",
            "category": "Hard Resources",
            "order": 6
        }),
        new CardBase(102, <CardModel>{
            "monster": "Tree12",
            "id": "F34",
            "x1": 15,
            "effect": "+{% Total Choppin Efficiency",
            "x2": 10,
            "displayName": "Bamboo Logs Card",
            "category": "Hard Resources",
            "order": 7
        }),
        new CardBase(103, <CardModel>{
            "monster": "Tree13",
            "id": "F35",
            "x1": 15,
            "effect": "+{% Choppin Away Gains",
            "x2": 4,
            "displayName": "Effervescent Logs Card",
            "category": "Hard Resources",
            "order": 8
        }),
        new CardBase(104, <CardModel>{
            "monster": "Tree14",
            "id": "F40",
            "x1": 1000,
            "effect": "+{% Choppin Away Gains",
            "x2": 5,
            "displayName": "Seaweed Logs Card",
            "category": "Hard Resources",
            "order": 9
        }),
        new CardBase(105, <CardModel>{
            "monster": "Fish9",
            "id": "F30",
            "x1": 15,
            "effect": "+{% Fishing EXP",
            "x2": 15,
            "displayName": "Icefish Card",
            "category": "Hard Resources",
            "order": 10
        }),
        new CardBase(106, <CardModel>{
            "monster": "Fish10",
            "id": "F31",
            "x1": 18,
            "effect": "+{% Total Fishing Efficiency",
            "x2": 12,
            "displayName": "Shellfish Card",
            "category": "Hard Resources",
            "order": 11
        }),
        new CardBase(107, <CardModel>{
            "monster": "Fish11",
            "id": "F32",
            "x1": 24,
            "effect": "+{% Fishing Away Gains",
            "x2": 3.5,
            "displayName": "Jumbo Shrimp Card",
            "category": "Hard Resources",
            "order": 12
        }),
        new CardBase(108, <CardModel>{
            "monster": "Fish12",
            "id": "F33",
            "x1": 30,
            "effect": "+{% Fishing Speed",
            "x2": 7,
            "displayName": "Caulifish Card",
            "category": "Hard Resources",
            "order": 13
        }),
        new CardBase(109, <CardModel>{
            "monster": "Bug8",
            "id": "F15",
            "x1": 10,
            "effect": "+{% Catching Speed",
            "x2": 4,
            "displayName": "Fairy Card",
            "category": "Hard Resources",
            "order": 14
        }),
        new CardBase(110, <CardModel>{
            "monster": "Bug9",
            "id": "F26",
            "x1": 12,
            "effect": "+{% Total Catching Efficiency",
            "x2": 10,
            "displayName": "Scarab Card",
            "category": "Hard Resources",
            "order": 15
        }),
        new CardBase(111, <CardModel>{
            "monster": "Bug10",
            "id": "F27",
            "x1": 15,
            "effect": "+{% Catching Away Gains",
            "x2": 3,
            "displayName": "Dust Mote Card",
            "category": "Hard Resources",
            "order": 16
        }),
        new CardBase(112, <CardModel>{
            "monster": "Bug12",
            "id": "F37",
            "x1": 15,
            "effect": "+{% Total Catching Efficiency",
            "x2": 5,
            "displayName": "Ladybug Card",
            "category": "Hard Resources",
            "order": 17
        }),
        new CardBase(113, <CardModel>{
            "monster": "Bug13",
            "id": "F38",
            "x1": 15,
            "effect": "+{% Catching Speed",
            "x2": 5,
            "displayName": "Firefly Card",
            "category": "Hard Resources",
            "order": 18
        }),
        new CardBase(114, <CardModel>{
            "monster": "Bug14",
            "id": "F46",
            "x1": 1000,
            "effect": "+{% Total Catching Efficiency",
            "x2": 8,
            "displayName": "Fractal Fly Card",
            "category": "Hard Resources",
            "order": 19
        }),
        new CardBase(115, <CardModel>{
            "monster": "CritterCard6",
            "id": "F6",
            "x1": 5,
            "effect": "+{% Shiny Critter Chance",
            "x2": 6,
            "displayName": "Pingy Card",
            "category": "Hard Resources",
            "order": 20
        }),
        new CardBase(116, <CardModel>{
            "monster": "CritterCard7",
            "id": "F7",
            "x1": 6,
            "effect": "+{% Skill AFK gain rate",
            "x2": 1,
            "displayName": "Bunny Card",
            "category": "Hard Resources",
            "order": 21
        }),
        new CardBase(117, <CardModel>{
            "monster": "CritterCard8",
            "id": "F17",
            "x1": 7,
            "effect": "+{% Trapping Efficiency",
            "x2": 7,
            "displayName": "Dung Beat Card",
            "category": "Hard Resources",
            "order": 22
        }),
        new CardBase(118, <CardModel>{
            "monster": "CritterCard9",
            "id": "F18",
            "x1": 9,
            "effect": "+{% Trapping EXP",
            "x2": 8,
            "displayName": "Honker Card",
            "category": "Hard Resources",
            "order": 23
        }),
        new CardBase(119, <CardModel>{
            "monster": "CritterCard10",
            "id": "F19",
            "x1": 12,
            "effect": "+{% Shiny Critter Chance",
            "x2": 8,
            "displayName": "Blobfish Card",
            "category": "Hard Resources",
            "order": 24
        }),
        new CardBase(120, <CardModel>{
            "monster": "CritterCard11",
            "id": "F47",
            "x1": 50,
            "effect": "+{% Shiny Critter Chance",
            "x2": 15,
            "displayName": "Tuttle Card",
            "category": "Hard Resources",
            "order": 25
        }),
        new CardBase(121, <CardModel>{
            "monster": "SoulCard5",
            "id": "F11",
            "x1": 5,
            "effect": "+{% Charge Rate",
            "x2": 5,
            "displayName": "Squishy Soul Card",
            "category": "Hard Resources",
            "order": 26
        }),
        new CardBase(122, <CardModel>{
            "monster": "SoulCard6",
            "id": "F28",
            "x1": 7,
            "effect": "+{% Max Charge",
            "x2": 10,
            "displayName": "Oozie Soul Card",
            "category": "Hard Resources",
            "order": 27
        }),
        new CardBase(123, <CardModel>{
            "monster": "SoulCard7",
            "id": "F36",
            "x1": 7,
            "effect": "+{% Charge Rate",
            "x2": 7,
            "displayName": "Breezy Soul Card",
            "category": "Hard Resources",
            "order": 28
        }),
        new CardBase(124, <CardModel>{
            "monster": "SoulCard8",
            "id": "F45",
            "x1": 250,
            "effect": "+{ Starting Pts in Worship",
            "x2": 50,
            "displayName": "Deepsea Soul Card",
            "category": "Hard Resources",
            "order": 29
        }),
        new CardBase(125, <CardModel>{
            "monster": "SpelunkingCard0",
            "id": "F41",
            "x1": 100,
            "effect": "+{% Spelunking EXP",
            "x2": 4,
            "displayName": "Fearful Tunnel Card",
            "category": "Hard Resources",
            "order": 30
        }),
        new CardBase(126, <CardModel>{
            "monster": "SpelunkingCard1",
            "id": "F42",
            "x1": 300,
            "effect": "+{% Spelunking Efficiency",
            "x2": 8,
            "displayName": "Decaying Crevasse Card",
            "category": "Hard Resources",
            "order": 31
        }),
        new CardBase(127, <CardModel>{
            "monster": "SpelunkingCard2",
            "id": "F43",
            "x1": 3000,
            "effect": "+{% Spelunking AFK Gain",
            "x2": 2,
            "displayName": "Buried Church Card",
            "category": "Hard Resources",
            "order": 32
        }),
        new CardBase(128, <CardModel>{
            "monster": "SpelunkingCard3",
            "id": "F48",
            "x1": 40000,
            "effect": "+{% Spelunking EXP",
            "x2": 8,
            "displayName": "One Way Opening Card",
            "category": "Hard Resources",
            "order": 33
        }),
        new CardBase(129, <CardModel>{
            "monster": "SpelunkingCard4",
            "id": "F49",
            "x1": 150000,
            "effect": "+{% Spelunking AFK Gain",
            "x2": 2,
            "displayName": "Plunder Cranny Card",
            "category": "Hard Resources",
            "order": 34
        }),
        new CardBase(130, <CardModel>{
            "monster": "SpelunkingCard5",
            "id": "F50",
            "x1": 2500000,
            "effect": "+{% Spelunking EXP",
            "x2": 15,
            "displayName": "Kelp Forest Card",
            "category": "Hard Resources",
            "order": 35
        }),
        new CardBase(131, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{%",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Hard Resources",
            "order": 36
        }),
        new CardBase(132, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{%",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Hard Resources",
            "order": 37
        }),
        new CardBase(133, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{%",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Hard Resources",
            "order": 38
        }),
        new CardBase(134, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{%",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Hard Resources",
            "order": 39
        }),
        new CardBase(135, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{%",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Hard Resources",
            "order": 40
        }),
        new CardBase(136, <CardModel>{
            "monster": "mushP",
            "id": "G1",
            "x1": 15,
            "effect": "+{% Money from Monsters",
            "x2": 8,
            "displayName": "Purp Mushroom Card",
            "category": "Hyperion Nebula",
            "order": 1
        }),
        new CardBase(137, <CardModel>{
            "monster": "w4a2",
            "id": "G2",
            "x1": 17,
            "effect": "+{% Breeding EXP (Passive)",
            "x2": 5,
            "displayName": "TV Card",
            "category": "Hyperion Nebula",
            "order": 2
        }),
        new CardBase(138, <CardModel>{
            "monster": "w4a3",
            "id": "G3",
            "x1": 18,
            "effect": "+{% Defence from Equipment",
            "x2": 4,
            "displayName": "Donut Card",
            "category": "Hyperion Nebula",
            "order": 3
        }),
        new CardBase(139, <CardModel>{
            "monster": "demonP",
            "id": "G4",
            "x1": 19,
            "effect": "+{% Crystal Mob Spawn Chance",
            "x2": 15,
            "displayName": "Demon Genie Card",
            "category": "Hyperion Nebula",
            "order": 4
        }),
        new CardBase(140, <CardModel>{
            "monster": "w4b2",
            "id": "G6",
            "x1": 20,
            "effect": "+{ Star Talent Pts (Passive)",
            "x2": 5,
            "displayName": "Soda Can Card",
            "category": "Hyperion Nebula",
            "order": 5
        }),
        new CardBase(141, <CardModel>{
            "monster": "w4b1",
            "id": "G5",
            "x1": 21,
            "effect": "+{ Base WIS",
            "x2": 12,
            "displayName": "Flying Worm Card",
            "category": "Hyperion Nebula",
            "order": 6
        }),
        new CardBase(142, <CardModel>{
            "monster": "w4b3",
            "id": "G7",
            "x1": 22,
            "effect": "+{% Lab EXP gain",
            "x2": 4,
            "displayName": "Gelatinous Cuboid Card",
            "category": "Hyperion Nebula",
            "order": 7
        }),
        new CardBase(143, <CardModel>{
            "monster": "w4b4",
            "id": "G8",
            "x1": 23,
            "effect": "+{ Weapon Power",
            "x2": 2.5,
            "displayName": "Choccie Card",
            "category": "Hyperion Nebula",
            "order": 8
        }),
        new CardBase(144, <CardModel>{
            "monster": "w4b5",
            "id": "G9",
            "x1": 24,
            "effect": "+{ Base AGI",
            "x2": 12,
            "displayName": "Biggole Wurm Card",
            "category": "Hyperion Nebula",
            "order": 9
        }),
        new CardBase(145, <CardModel>{
            "monster": "w4c1",
            "id": "G10",
            "x1": 26,
            "effect": "+{% Multikill per tier",
            "x2": 1.5,
            "displayName": "Clammie Card",
            "category": "Hyperion Nebula",
            "order": 10
        }),
        new CardBase(146, <CardModel>{
            "monster": "w4c2",
            "id": "G11",
            "x1": 27,
            "effect": "+{ Base STR",
            "x2": 12,
            "displayName": "Octodar Card",
            "category": "Hyperion Nebula",
            "order": 11
        }),
        new CardBase(147, <CardModel>{
            "monster": "w4c3",
            "id": "G12",
            "x1": 28,
            "effect": "+{% Critical Chance (Passive)",
            "x2": 1.5,
            "displayName": "Flombeige Card",
            "category": "Hyperion Nebula",
            "order": 12
        }),
        new CardBase(148, <CardModel>{
            "monster": "w4c4",
            "id": "G13",
            "x1": 30,
            "effect": "+{% All Stat",
            "x2": 0.5,
            "displayName": "Stilted Seeker Card",
            "category": "Hyperion Nebula",
            "order": 13
        }),
        new CardBase(149, <CardModel>{
            "monster": "Crystal3",
            "id": "G14",
            "x1": 10,
            "effect": "+{px Line Width (Passive)",
            "x2": 2,
            "displayName": "Crystal Custard Card",
            "category": "Hyperion Nebula",
            "order": 14
        }),
        new CardBase(150, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{% Base HP",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Hyperion Nebula",
            "order": 15
        }),
        new CardBase(151, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{% Base HP",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Hyperion Nebula",
            "order": 16
        }),
        new CardBase(152, <CardModel>{
            "monster": "w5a1",
            "id": "H1",
            "x1": 25,
            "effect": "+{% Multikill per tier",
            "x2": 2,
            "displayName": "Suggma Card",
            "category": "Smolderin' Plateau",
            "order": 1
        }),
        new CardBase(153, <CardModel>{
            "monster": "w5a2",
            "id": "H2",
            "x1": 28,
            "effect": "+{% Defence from Equipment",
            "x2": 5,
            "displayName": "Maccie Card",
            "category": "Smolderin' Plateau",
            "order": 2
        }),
        new CardBase(154, <CardModel>{
            "monster": "w5a3",
            "id": "H3",
            "x1": 32,
            "effect": "+{% Total Drop Rate",
            "x2": 6,
            "displayName": "Mister Brightside Card",
            "category": "Smolderin' Plateau",
            "order": 3
        }),
        new CardBase(155, <CardModel>{
            "monster": "w5a4",
            "id": "H4",
            "x1": 35,
            "effect": "+{% Skill EXP (Passive)",
            "x2": 5,
            "displayName": "Cheese Nub Card",
            "category": "Smolderin' Plateau",
            "order": 4
        }),
        new CardBase(156, <CardModel>{
            "monster": "w5a5",
            "id": "H5",
            "x1": 45,
            "effect": "+{% Divinity EXP (Passive)",
            "x2": 6,
            "displayName": "Stiltmole Card",
            "category": "Smolderin' Plateau",
            "order": 5
        }),
        new CardBase(157, <CardModel>{
            "monster": "w5b1",
            "id": "H6",
            "x1": 48,
            "effect": "+{% Money from mobs (Passive)",
            "x2": 7,
            "displayName": "Molti Card",
            "category": "Smolderin' Plateau",
            "order": 6
        }),
        new CardBase(158, <CardModel>{
            "monster": "w5b2",
            "id": "H7",
            "x1": 52,
            "effect": "+{ Weapon Power (Passive)",
            "x2": 1,
            "displayName": "Purgatory Stalker Card",
            "category": "Smolderin' Plateau",
            "order": 7
        }),
        new CardBase(159, <CardModel>{
            "monster": "w5b3",
            "id": "H8",
            "x1": 60,
            "effect": "+{% Total Damage",
            "x2": 4.5,
            "displayName": "Citringe Card",
            "category": "Smolderin' Plateau",
            "order": 8
        }),
        new CardBase(160, <CardModel>{
            "monster": "w5b4",
            "id": "H9",
            "x1": 65,
            "effect": "+{% EXP from monsters",
            "x2": 4,
            "displayName": "Lampar Card",
            "category": "Smolderin' Plateau",
            "order": 9
        }),
        new CardBase(161, <CardModel>{
            "monster": "w5b5",
            "id": "H10",
            "x1": 70,
            "effect": "+{ Base LUK",
            "x2": 15,
            "displayName": "Fire Spirit Card",
            "category": "Smolderin' Plateau",
            "order": 10
        }),
        new CardBase(162, <CardModel>{
            "monster": "w5b6",
            "id": "H11",
            "x1": 75,
            "effect": "+{% Mining Speed",
            "x2": 6,
            "displayName": "Biggole Mole Card",
            "category": "Smolderin' Plateau",
            "order": 11
        }),
        new CardBase(163, <CardModel>{
            "monster": "w5c1",
            "id": "H12",
            "x1": 80,
            "effect": "+{% Sailing Speed (Passive)",
            "x2": 4,
            "displayName": "Crawler Card",
            "category": "Smolderin' Plateau",
            "order": 12
        }),
        new CardBase(164, <CardModel>{
            "monster": "w5c2",
            "id": "H13",
            "x1": 100,
            "effect": "+{% All Stat",
            "x2": 1,
            "displayName": "Tremor Wurm Card",
            "category": "Smolderin' Plateau",
            "order": 13
        }),
        new CardBase(165, <CardModel>{
            "monster": "caveB",
            "id": "H15",
            "x1": 5000,
            "effect": "+{% Villager EXP (Passive)",
            "x2": 4,
            "displayName": "Gloomie Mushroom Card",
            "category": "Smolderin' Plateau",
            "order": 14
        }),
        new CardBase(166, <CardModel>{
            "monster": "caveC",
            "id": "H16",
            "x1": 10000,
            "effect": "+{% Total Drop Rate (Passive)",
            "x2": 4,
            "displayName": "Ancient Golem Card",
            "category": "Smolderin' Plateau",
            "order": 15
        }),
        new CardBase(167, <CardModel>{
            "monster": "caveD",
            "id": "H17",
            "x1": 1000000,
            "effect": "+{% Total Drop Rate (Passive)",
            "x2": 6,
            "displayName": "Crystal Glunko Card",
            "category": "Smolderin' Plateau",
            "order": 16
        }),
        new CardBase(168, <CardModel>{
            "monster": "Crystal4",
            "id": "H14",
            "x1": 15,
            "effect": "+{% Skill Efficncy (Passive)",
            "x2": 3,
            "displayName": "Crystal Capybara Card",
            "category": "Smolderin' Plateau",
            "order": 17
        }),
        new CardBase(169, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{% Base HP",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Smolderin' Plateau",
            "order": 18
        }),
        new CardBase(170, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{% Base HP",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Smolderin' Plateau",
            "order": 19
        }),
        new CardBase(171, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{% Base HP",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Smolderin' Plateau",
            "order": 20
        }),
        new CardBase(172, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{% Base HP",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Smolderin' Plateau",
            "order": 21
        }),
        new CardBase(173, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{% Base HP",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Smolderin' Plateau",
            "order": 22
        }),
        new CardBase(174, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{% Base HP",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Smolderin' Plateau",
            "order": 23
        }),
        new CardBase(175, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{% Base HP",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Smolderin' Plateau",
            "order": 24
        }),
        new CardBase(176, <CardModel>{
            "monster": "w6a1",
            "id": "I1",
            "x1": 50,
            "effect": "+{% Total Damage",
            "x2": 5,
            "displayName": "Sprout Spirit Card",
            "category": "Spirited Valley",
            "order": 1
        }),
        new CardBase(177, <CardModel>{
            "monster": "w6a2",
            "id": "I2",
            "x1": 60,
            "effect": "+{% DEF from Equips (Passive)",
            "x2": 3,
            "displayName": "Ricecake Card",
            "category": "Spirited Valley",
            "order": 2
        }),
        new CardBase(178, <CardModel>{
            "monster": "w6a3",
            "id": "I3",
            "x1": 75,
            "effect": "+{% All Stat",
            "x2": 1.5,
            "displayName": "River Spirit Card",
            "category": "Spirited Valley",
            "order": 3
        }),
        new CardBase(179, <CardModel>{
            "monster": "w6a4",
            "id": "I4",
            "x1": 85,
            "effect": "+{% Sneaking EXP (Passive)",
            "x2": 3,
            "displayName": "Baby Troll Card",
            "category": "Spirited Valley",
            "order": 4
        }),
        new CardBase(180, <CardModel>{
            "monster": "w6a5",
            "id": "I5",
            "x1": 100,
            "effect": "+{% Multikill per tier",
            "x2": 3,
            "displayName": "Woodlin Spirit Card",
            "category": "Spirited Valley",
            "order": 5
        }),
        new CardBase(181, <CardModel>{
            "monster": "w6b1",
            "id": "I6",
            "x1": 150,
            "effect": "+{% Summoning EXP (Passive)",
            "x2": 3,
            "displayName": "Bamboo Spirit Card",
            "category": "Spirited Valley",
            "order": 6
        }),
        new CardBase(182, <CardModel>{
            "monster": "w6b2",
            "id": "I7",
            "x1": 170,
            "effect": "+{% Farming EXP (Passive)",
            "x2": 2,
            "displayName": "Lantern Spirit Card",
            "category": "Spirited Valley",
            "order": 7
        }),
        new CardBase(183, <CardModel>{
            "monster": "w6b3",
            "id": "I8",
            "x1": 200,
            "effect": "+{% Skill AFK gain rate",
            "x2": 2,
            "displayName": "Mama Troll Card",
            "category": "Spirited Valley",
            "order": 8
        }),
        new CardBase(184, <CardModel>{
            "monster": "w6b4",
            "id": "I9",
            "x1": 250,
            "effect": "+{% Jade Coin gain (Passive)",
            "x2": 4,
            "displayName": "Leek Spirit Card",
            "category": "Spirited Valley",
            "order": 9
        }),
        new CardBase(185, <CardModel>{
            "monster": "w6c1",
            "id": "I10",
            "x1": 400,
            "effect": "+{% Cooking Spd Multi (Passive)",
            "x2": 5,
            "displayName": "Ceramic Spirit Card",
            "category": "Spirited Valley",
            "order": 10
        }),
        new CardBase(186, <CardModel>{
            "monster": "w6c2",
            "id": "I11",
            "x1": 500,
            "effect": "+{ Base LUK",
            "x2": 20,
            "displayName": "Skydoggie Spirit Card",
            "category": "Spirited Valley",
            "order": 11
        }),
        new CardBase(187, <CardModel>{
            "monster": "w6d1",
            "id": "I12",
            "x1": 900,
            "effect": "+{% Fighting AFK (Passive)",
            "x2": 1,
            "displayName": "Royal Egg Card",
            "category": "Spirited Valley",
            "order": 12
        }),
        new CardBase(188, <CardModel>{
            "monster": "w6d2",
            "id": "I13",
            "x1": 1300,
            "effect": "+{% Total Drop Rate",
            "x2": 8,
            "displayName": "Minichief Spirit Card",
            "category": "Spirited Valley",
            "order": 13
        }),
        new CardBase(189, <CardModel>{
            "monster": "w6d3",
            "id": "I14",
            "x1": 2500,
            "effect": "+{% All AFK Gains(Passive)",
            "x2": 1.5,
            "displayName": "Samurai Guardian Card",
            "category": "Spirited Valley",
            "order": 14
        }),
        new CardBase(190, <CardModel>{
            "monster": "Crystal5",
            "id": "I15",
            "x1": 5000,
            "effect": "+{% Sneaking Stealth (Passive)",
            "x2": 4,
            "displayName": "Crystal Candalight Card",
            "category": "Spirited Valley",
            "order": 15
        }),
        new CardBase(191, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{% Base HP",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Spirited Valley",
            "order": 16
        }),
        new CardBase(192, <CardModel>{
            "monster": "w7a1",
            "id": "J1",
            "x1": 5000,
            "effect": "+{% Spelunking Efficiency",
            "x2": 7,
            "displayName": "Equinox Broadbass Card",
            "category": "Shimmerfin Deep",
            "order": 1
        }),
        new CardBase(193, <CardModel>{
            "monster": "w7a2",
            "id": "J2",
            "x1": 7000,
            "effect": "+{% Total Damage Multi",
            "x2": 3,
            "displayName": "Doodlefish Card",
            "category": "Shimmerfin Deep",
            "order": 2
        }),
        new CardBase(194, <CardModel>{
            "monster": "w7a3",
            "id": "J3",
            "x1": 8500,
            "effect": "+{% Class EXP Multi",
            "x2": 3,
            "displayName": "Eamsy Earl Card",
            "category": "Shimmerfin Deep",
            "order": 3
        }),
        new CardBase(195, <CardModel>{
            "monster": "w7a4",
            "id": "J4",
            "x1": 11000,
            "effect": "+{% Spelunking AFK Gain",
            "x2": 3,
            "displayName": "Shellslug Card",
            "category": "Shimmerfin Deep",
            "order": 4
        }),
        new CardBase(196, <CardModel>{
            "monster": "w7a5",
            "id": "J5",
            "x1": 15000,
            "effect": "+{% Spelunk POW (Passive)",
            "x2": 4,
            "displayName": "Balloonfish Card",
            "category": "Shimmerfin Deep",
            "order": 5
        }),
        new CardBase(197, <CardModel>{
            "monster": "w7a6",
            "id": "J6",
            "x1": 25000,
            "effect": "+{% Spelunking EXP",
            "x2": 3,
            "displayName": "Noble Clam Card",
            "category": "Shimmerfin Deep",
            "order": 6
        }),
        new CardBase(198, <CardModel>{
            "monster": "w7a7",
            "id": "J7",
            "x1": 35000,
            "effect": "+{% Spelunk Amber (Passive)",
            "x2": 5,
            "displayName": "Litterfish Card",
            "category": "Shimmerfin Deep",
            "order": 7
        }),
        new CardBase(199, <CardModel>{
            "monster": "w7a8",
            "id": "J8",
            "x1": 65000,
            "effect": "+{% Class EXP Multi",
            "x2": 3,
            "displayName": "Pufferblob Card",
            "category": "Shimmerfin Deep",
            "order": 8
        }),
        new CardBase(200, <CardModel>{
            "monster": "w7a9",
            "id": "J9",
            "x1": 100000,
            "effect": "+{% Daily Coral (Passive)",
            "x2": 2,
            "displayName": "Demonblub Card",
            "category": "Shimmerfin Deep",
            "order": 9
        }),
        new CardBase(201, <CardModel>{
            "monster": "w7a10",
            "id": "J10",
            "x1": 150000,
            "effect": "+{% Stamina Regen (Passive)",
            "x2": 2,
            "displayName": "Spearfish Card",
            "category": "Shimmerfin Deep",
            "order": 10
        }),
        new CardBase(202, <CardModel>{
            "monster": "w7a11",
            "id": "J11",
            "x1": 250000,
            "effect": "+{% Gallery Bonus (Passive)",
            "x2": 1,
            "displayName": "Coralcave Crab Card",
            "category": "Shimmerfin Deep",
            "order": 11
        }),
        new CardBase(203, <CardModel>{
            "monster": "w7a12",
            "id": "J12",
            "x1": 400000,
            "effect": "+{% Drop Rate Multi",
            "x2": 1,
            "displayName": "Coralcave Guardian Card",
            "category": "Shimmerfin Deep",
            "order": 12
        }),
        new CardBase(204, <CardModel>{
            "monster": "w7b1",
            "id": "J13",
            "x1": 100000,
            "effect": "+{% Research EXP (Passive)",
            "x2": 1,
            "displayName": "Trench Fish Card",
            "category": "Shimmerfin Deep",
            "order": 13
        }),
        new CardBase(205, <CardModel>{
            "monster": "w7b2",
            "id": "J14",
            "x1": 300000,
            "effect": "+{% Gaming Bit Multi (Passive)",
            "x2": 20,
            "displayName": "Boomy Mine Card",
            "category": "Shimmerfin Deep",
            "order": 14
        }),
        new CardBase(206, <CardModel>{
            "monster": "w7b3",
            "id": "J15",
            "x1": 500000,
            "effect": "+{% Flaggy Rate Multi (Passive)",
            "x2": 10,
            "displayName": "Pirate Underling Card",
            "category": "Shimmerfin Deep",
            "order": 15
        }),
        new CardBase(207, <CardModel>{
            "monster": "w7b4",
            "id": "J16",
            "x1": 900000,
            "effect": "+{% Research EXP (Passive)",
            "x2": 2,
            "displayName": "Eggroll Card",
            "category": "Shimmerfin Deep",
            "order": 16
        }),
        new CardBase(208, <CardModel>{
            "monster": "w7b5",
            "id": "J17",
            "x1": 1500000,
            "effect": "+{% Farming EVO Multi (Passive)",
            "x2": 50,
            "displayName": "Jellofish Card",
            "category": "Shimmerfin Deep",
            "order": 17
        }),
        new CardBase(209, <CardModel>{
            "monster": "w7b6",
            "id": "J18",
            "x1": 3500000,
            "effect": "+{% Class EXP Multi",
            "x2": 5,
            "displayName": "Kelpfish Card",
            "category": "Shimmerfin Deep",
            "order": 18
        }),
        new CardBase(210, <CardModel>{
            "monster": "w7b7",
            "id": "J19",
            "x1": 6000000,
            "effect": "+{% Drop Rate Multi",
            "x2": 1,
            "displayName": "Mantaray Card",
            "category": "Shimmerfin Deep",
            "order": 19
        }),
        new CardBase(211, <CardModel>{
            "monster": "w7b8",
            "id": "J20",
            "x1": 10000000,
            "effect": "+{% Research EXP (Passive)",
            "x2": 3,
            "displayName": "Glowfish Card",
            "category": "Shimmerfin Deep",
            "order": 20
        }),
        new CardBase(212, <CardModel>{
            "monster": "w7b9",
            "id": "J21",
            "x1": 20000000,
            "effect": "+{% Drop Rate Multi",
            "x2": 1,
            "displayName": "Ancientfish Card",
            "category": "Shimmerfin Deep",
            "order": 21
        }),
        new CardBase(213, <CardModel>{
            "monster": "w7b10",
            "id": "J22",
            "x1": 30000000,
            "effect": "+{% Drop Rate Multi",
            "x2": 1,
            "displayName": "Magni Pufferfin Card",
            "category": "Shimmerfin Deep",
            "order": 22
        }),
        new CardBase(214, <CardModel>{
            "monster": "w7b11",
            "id": "J23",
            "x1": 20000000,
            "effect": "+{% Research AFK gain (Passive)",
            "x2": 1,
            "displayName": "Pirate Deckhand Card",
            "category": "Shimmerfin Deep",
            "order": 23
        }),
        new CardBase(215, <CardModel>{
            "monster": "w7b12",
            "id": "J24",
            "x1": 40000000,
            "effect": "+{% Spelunk Amber (Passive)",
            "x2": 10,
            "displayName": "Dreadnaught Captain Card",
            "category": "Shimmerfin Deep",
            "order": 24
        }),
        new CardBase(216, <CardModel>{
            "monster": "Crystal6",
            "id": "J99",
            "x1": 2500000,
            "effect": "+{% Damage Multi (Passive)",
            "x2": 1.5,
            "displayName": "Crystal Cuttlefish Card",
            "category": "Shimmerfin Deep",
            "order": 25
        }),
        new CardBase(217, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{% Base HP",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Shimmerfin Deep",
            "order": 26
        }),
        new CardBase(218, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{% Base HP",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Shimmerfin Deep",
            "order": 27
        }),
        new CardBase(219, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{% Base HP",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Shimmerfin Deep",
            "order": 28
        }),
        new CardBase(220, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{% Base HP",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Shimmerfin Deep",
            "order": 29
        }),
        new CardBase(221, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{% Base HP",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Shimmerfin Deep",
            "order": 30
        }),
        new CardBase(222, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{% Base HP",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Shimmerfin Deep",
            "order": 31
        }),
        new CardBase(223, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{% Base HP",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Shimmerfin Deep",
            "order": 32
        }),
        new CardBase(224, <CardModel>{
            "monster": "frogP",
            "id": "X0",
            "x1": 1.5,
            "effect": "+{ Base Dungeon MP",
            "x2": 2,
            "displayName": "Poisonic Frog Card",
            "category": "Dungeons",
            "order": 1
        }),
        new CardBase(225, <CardModel>{
            "monster": "frogD",
            "id": "X1",
            "x1": 2,
            "effect": "+{% Block Chance",
            "x2": 2,
            "displayName": "Globohopper Card",
            "category": "Dungeons",
            "order": 2
        }),
        new CardBase(226, <CardModel>{
            "monster": "frogY",
            "id": "X2",
            "x1": 2,
            "effect": "+{ Base Dungeon Damage",
            "x2": 1.5,
            "displayName": "King Frog Card",
            "category": "Dungeons",
            "order": 3
        }),
        new CardBase(227, <CardModel>{
            "monster": "frogR",
            "id": "X14",
            "x1": 2,
            "effect": "+{% Dungeon Card Chance",
            "x2": 6,
            "displayName": "Lava Slimer Card",
            "category": "Dungeons",
            "order": 4
        }),
        new CardBase(228, <CardModel>{
            "monster": "frogW",
            "id": "X15",
            "x1": 3,
            "effect": "+{% Dungeon Credits",
            "x2": 2.5,
            "displayName": "Chromatium Frog Card",
            "category": "Dungeons",
            "order": 5
        }),
        new CardBase(229, <CardModel>{
            "monster": "frogGG",
            "id": "X22",
            "x1": 5,
            "effect": "{% to start with RNG orb (Passive)",
            "x2": 20,
            "displayName": "Eldritch Croaker Card",
            "category": "Dungeons",
            "order": 6
        }),
        new CardBase(230, <CardModel>{
            "monster": "frogGR",
            "id": "X3",
            "x1": 1.5,
            "effect": "{% to start with RNG orb (Passive)",
            "x2": 15,
            "displayName": "Grandfrogger Card",
            "category": "Dungeons",
            "order": 7
        }),
        new CardBase(231, <CardModel>{
            "monster": "frogGR2",
            "id": "X4",
            "x1": 1.5,
            "effect": "+{% Dungeon Flurbos",
            "x2": 4,
            "displayName": "Rotting Grandfrogger Card",
            "category": "Dungeons",
            "order": 8
        }),
        new CardBase(232, <CardModel>{
            "monster": "frogGR3",
            "id": "X5",
            "x1": 1.5,
            "effect": "+{% Dungeon Credits",
            "x2": 5,
            "displayName": "Forlorn Grandfrogger Card",
            "category": "Dungeons",
            "order": 9
        }),
        new CardBase(233, <CardModel>{
            "monster": "frogGR4",
            "id": "X21",
            "x1": 1,
            "effect": "+{% Dungeon Move Speed",
            "x2": 7,
            "displayName": "Vengeful Grandfrogger Card",
            "category": "Dungeons",
            "order": 10
        }),
        new CardBase(234, <CardModel>{
            "monster": "target",
            "id": "X6",
            "x1": 2,
            "effect": "+{ Base Dungeon HP",
            "x2": 2,
            "displayName": "Target Card",
            "category": "Dungeons",
            "order": 11
        }),
        new CardBase(235, <CardModel>{
            "monster": "rocky",
            "id": "X7",
            "x1": 2,
            "effect": "+{% Dungeon Card Chance",
            "x2": 8,
            "displayName": "Grumblo Card",
            "category": "Dungeons",
            "order": 12
        }),
        new CardBase(236, <CardModel>{
            "monster": "steakR",
            "id": "X9",
            "x1": 2,
            "effect": "+{% Dungeon Money",
            "x2": 6,
            "displayName": "Beefie Card",
            "category": "Dungeons",
            "order": 13
        }),
        new CardBase(237, <CardModel>{
            "monster": "totem",
            "id": "X16",
            "x1": 2,
            "effect": "+{% RNG item rarity",
            "x2": 10,
            "displayName": "Lazlo Card",
            "category": "Dungeons",
            "order": 14
        }),
        new CardBase(238, <CardModel>{
            "monster": "cactus",
            "id": "X8",
            "x1": 2,
            "effect": "+{% Dungeon Boss Dmg",
            "x2": 3,
            "displayName": "Cactopunk Card",
            "category": "Dungeons",
            "order": 15
        }),
        new CardBase(239, <CardModel>{
            "monster": "potatoB",
            "id": "X10",
            "x1": 5,
            "effect": "+{% Dungeon MP regen",
            "x2": 5,
            "displayName": "Crescent Spud Card",
            "category": "Dungeons",
            "order": 16
        }),
        new CardBase(240, <CardModel>{
            "monster": "snakeZ",
            "id": "X11",
            "x1": 1.5,
            "effect": "+{% Dungeon Drop Rate",
            "x2": 4,
            "displayName": "Snakenhotep Card",
            "category": "Dungeons",
            "order": 17
        }),
        new CardBase(241, <CardModel>{
            "monster": "snakeZ2",
            "id": "X12",
            "x1": 1.5,
            "effect": "+{% Total Dungeon Dmg",
            "x2": 5,
            "displayName": "Enraged Snakenhotep Card",
            "category": "Dungeons",
            "order": 18
        }),
        new CardBase(242, <CardModel>{
            "monster": "snakeZ3",
            "id": "X13",
            "x1": 1.5,
            "effect": "+{% Dungeon Flurbos",
            "x2": 5,
            "displayName": "Inevitable Snakenhotep Card",
            "category": "Dungeons",
            "order": 19
        }),
        new CardBase(243, <CardModel>{
            "monster": "iceknight",
            "id": "X17",
            "x1": 8,
            "effect": "+{% Dungeon MP regen",
            "x2": 8,
            "displayName": "Ice Guard Card",
            "category": "Dungeons",
            "order": 20
        }),
        new CardBase(244, <CardModel>{
            "monster": "iceBossZ",
            "id": "X18",
            "x1": 2,
            "effect": "+{% Dungeon Card Chance",
            "x2": 15,
            "displayName": "Glaciaxus Card",
            "category": "Dungeons",
            "order": 21
        }),
        new CardBase(245, <CardModel>{
            "monster": "iceBossZ2",
            "id": "X19",
            "x1": 1.5,
            "effect": "+{% Dungeon Credits",
            "x2": 8,
            "displayName": "Golden Glaciaxus Card",
            "category": "Dungeons",
            "order": 22
        }),
        new CardBase(246, <CardModel>{
            "monster": "iceBossZ3",
            "id": "X20",
            "x1": 1.5,
            "effect": "+{% Total Dungeon Dmg",
            "x2": 8,
            "displayName": "Caustic Glaciaxus Card",
            "category": "Dungeons",
            "order": 23
        }),
        new CardBase(247, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{% Base HP",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Dungeons",
            "order": 24
        }),
        new CardBase(248, <CardModel>{
            "monster": "slimeB",
            "id": "Z26",
            "x1": 2,
            "effect": "+{ Weapon Power",
            "x2": 2,
            "displayName": "Glunko The Massive Card",
            "category": "Bosses",
            "order": 1
        }),
        new CardBase(249, <CardModel>{
            "monster": "babayaga",
            "id": "Z0",
            "x1": 1.5,
            "effect": "+{% Money from Monsters",
            "x2": 10,
            "displayName": "Baba Yaga Card",
            "category": "Bosses",
            "order": 2
        }),
        new CardBase(250, <CardModel>{
            "monster": "poopBig",
            "id": "Z1",
            "x1": 1.5,
            "effect": "+{% Total Damage",
            "x2": 5,
            "displayName": "Dr Defecaus Card",
            "category": "Bosses",
            "order": 3
        }),
        new CardBase(251, <CardModel>{
            "monster": "poopD",
            "id": "A15",
            "x1": 1,
            "effect": "+{% Fighting AFK gain rate",
            "x2": 1,
            "displayName": "Boop Card",
            "category": "Bosses",
            "order": 4
        }),
        new CardBase(252, <CardModel>{
            "monster": "wolfA",
            "id": "Z2",
            "x1": 1.5,
            "effect": "+{% Skill AFK gain rate",
            "x2": 2.5,
            "displayName": "Amarok Card",
            "category": "Bosses",
            "order": 5
        }),
        new CardBase(253, <CardModel>{
            "monster": "wolfB",
            "id": "Z4",
            "x1": 1.5,
            "effect": "+{% Fighting AFK gain rate",
            "x2": 2.5,
            "displayName": "Chaotic Amarok Card",
            "category": "Bosses",
            "order": 6
        }),
        new CardBase(254, <CardModel>{
            "monster": "wolfC",
            "id": "Z14",
            "x1": 10,
            "effect": "+{ Weapon Power",
            "x2": 3,
            "displayName": "Radiant Amarok Card",
            "category": "Bosses",
            "order": 7
        }),
        new CardBase(255, <CardModel>{
            "monster": "babaHour",
            "id": "Z5",
            "x1": 1.5,
            "effect": "+{% Double AFK claim chance",
            "x2": 3,
            "displayName": "Biggie Hours Card",
            "category": "Bosses",
            "order": 8
        }),
        new CardBase(256, <CardModel>{
            "monster": "babaMummy",
            "id": "Z6",
            "x1": 1.5,
            "effect": "+{% Total Drop Rate",
            "x2": 6,
            "displayName": "King Doot Card",
            "category": "Bosses",
            "order": 9
        }),
        new CardBase(257, <CardModel>{
            "monster": "Boss2A",
            "id": "Z3",
            "x1": 1.5,
            "effect": "+{% EXP from monsters",
            "x2": 5,
            "displayName": "Efaunt Card",
            "category": "Bosses",
            "order": 10
        }),
        new CardBase(258, <CardModel>{
            "monster": "Boss2B",
            "id": "Z7",
            "x1": 1.5,
            "effect": "+{% Skill EXP",
            "x2": 3.75,
            "displayName": "Chaotic Efaunt Card",
            "category": "Bosses",
            "order": 11
        }),
        new CardBase(259, <CardModel>{
            "monster": "Boss2C",
            "id": "Z15",
            "x1": 11,
            "effect": "+{ Star Talent Pts (Passive)",
            "x2": 15,
            "displayName": "Gilded Efaunt Card",
            "category": "Bosses",
            "order": 12
        }),
        new CardBase(260, <CardModel>{
            "monster": "mini3a",
            "id": "Z12",
            "x1": 5,
            "effect": "+{% Money from Monsters",
            "x2": 12,
            "displayName": "Dilapidated Slush Card",
            "category": "Bosses",
            "order": 13
        }),
        new CardBase(261, <CardModel>{
            "monster": "Boss3A",
            "id": "Z8",
            "x1": 1.5,
            "effect": "+{% Cog Build Spd (Passive)",
            "x2": 8,
            "displayName": "Chizoar Card",
            "category": "Bosses",
            "order": 14
        }),
        new CardBase(262, <CardModel>{
            "monster": "Boss3B",
            "id": "Z9",
            "x1": 1.5,
            "effect": "+{% Shrine Effects (Passive)",
            "x2": 5,
            "displayName": "Chaotic Chizoar Card",
            "category": "Bosses",
            "order": 15
        }),
        new CardBase(263, <CardModel>{
            "monster": "Boss3C",
            "id": "Z16",
            "x1": 12,
            "effect": "+{% All Stat",
            "x2": 1.5,
            "displayName": "Blighted Chizoar Card",
            "category": "Bosses",
            "order": 16
        }),
        new CardBase(264, <CardModel>{
            "monster": "mini4a",
            "id": "Z13",
            "x1": 5,
            "effect": "+{% Cooking EXP gain",
            "x2": 6,
            "displayName": "Mutated Mush Card",
            "category": "Bosses",
            "order": 17
        }),
        new CardBase(265, <CardModel>{
            "monster": "Boss4A",
            "id": "Z10",
            "x1": 2,
            "effect": "+{% Kitchen Speed (Passive)",
            "x2": 6,
            "displayName": "Massive Troll Card",
            "category": "Bosses",
            "order": 18
        }),
        new CardBase(266, <CardModel>{
            "monster": "Boss4B",
            "id": "Z11",
            "x1": 2,
            "effect": "+{% All Skill Efficiency",
            "x2": 10,
            "displayName": "Chaotic Troll Card",
            "category": "Bosses",
            "order": 19
        }),
        new CardBase(267, <CardModel>{
            "monster": "Boss4C",
            "id": "Z17",
            "x1": 4,
            "effect": "+{% Total Damage",
            "x2": 7,
            "displayName": "Blitzkrieg Troll Card",
            "category": "Bosses",
            "order": 20
        }),
        new CardBase(268, <CardModel>{
            "monster": "mini5a",
            "id": "Z24",
            "x1": 4,
            "effect": "+{% Total Drop Rate (Passive)",
            "x2": 1.5,
            "displayName": "Domeo Magmus Card",
            "category": "Bosses",
            "order": 21
        }),
        new CardBase(269, <CardModel>{
            "monster": "Boss5A",
            "id": "Z18",
            "x1": 3,
            "effect": "+{% Sailing Speed (Passive)",
            "x2": 6,
            "displayName": "Kattlekruk Card",
            "category": "Bosses",
            "order": 22
        }),
        new CardBase(270, <CardModel>{
            "monster": "Boss5B",
            "id": "Z19",
            "x1": 4,
            "effect": "+{% EXP from monsters",
            "x2": 8,
            "displayName": "Chaotic Kattlekruk Card",
            "category": "Bosses",
            "order": 23
        }),
        new CardBase(271, <CardModel>{
            "monster": "Boss5C",
            "id": "Z20",
            "x1": 5,
            "effect": "+{% Money from Monsters",
            "x2": 18,
            "displayName": "Sacrilegious Kattlekruk Card",
            "category": "Bosses",
            "order": 24
        }),
        new CardBase(272, <CardModel>{
            "monster": "mini6a",
            "id": "Z25",
            "x1": 5,
            "effect": "+{% Fighting AFK gain rate",
            "x2": 2.5,
            "displayName": "Demented Spiritlord Card",
            "category": "Bosses",
            "order": 25
        }),
        new CardBase(273, <CardModel>{
            "monster": "Boss6A",
            "id": "Z21",
            "x1": 6,
            "effect": "+{% Total Drop Rate",
            "x2": 12,
            "displayName": "Emperor Card",
            "category": "Bosses",
            "order": 26
        }),
        new CardBase(274, <CardModel>{
            "monster": "Boss6B",
            "id": "Z22",
            "x1": 9,
            "effect": "+{% Total Damage Multi",
            "x2": 8,
            "displayName": "Chaotic Emperor Card",
            "category": "Bosses",
            "order": 27
        }),
        new CardBase(275, <CardModel>{
            "monster": "Boss6C",
            "id": "Z23",
            "x1": 13,
            "effect": "+{% Multikill per tier",
            "x2": 20,
            "displayName": "Sovereign Emperor Card",
            "category": "Bosses",
            "order": 28
        }),
        new CardBase(276, <CardModel>{
            "monster": "fm_rat",
            "id": "Z27",
            "x1": 100000000,
            "effect": "+{% Masterclass Drops (Passive)",
            "x2": 1,
            "displayName": "Verminous Card",
            "category": "Bosses",
            "order": 29
        }),
        new CardBase(277, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{% Base HP",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Bosses",
            "order": 30
        }),
        new CardBase(278, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{% Base HP",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Bosses",
            "order": 31
        }),
        new CardBase(279, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{% Base HP",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Bosses",
            "order": 32
        }),
        new CardBase(280, <CardModel>{
            "monster": "ghost",
            "id": "Y0",
            "x1": 2,
            "effect": "+{% Monster EXP While Active",
            "x2": 3,
            "displayName": "Ghost (Event) Card",
            "category": "Event",
            "order": 1
        }),
        new CardBase(281, <CardModel>{
            "monster": "xmasEvent",
            "id": "Y1",
            "x1": 1.5,
            "effect": "+{% Total Drop Rate",
            "x2": 3,
            "displayName": "Giftmas Blobulyte Card",
            "category": "Event",
            "order": 2
        }),
        new CardBase(282, <CardModel>{
            "monster": "xmasEvent2",
            "id": "Y2",
            "x1": 1.5,
            "effect": "+{% Money from Monsters",
            "x2": 3,
            "displayName": "Meaning of Giftmas Card",
            "category": "Event",
            "order": 3
        }),
        new CardBase(283, <CardModel>{
            "monster": "slimeR",
            "id": "Y3",
            "x1": 2,
            "effect": "+{% Defence from Equipment",
            "x2": 3,
            "displayName": "Valenslime Card",
            "category": "Event",
            "order": 4
        }),
        new CardBase(284, <CardModel>{
            "monster": "loveEvent",
            "id": "Y4",
            "x1": 1.5,
            "effect": "+{% Total HP",
            "x2": 5,
            "displayName": "Loveulyte Card",
            "category": "Event",
            "order": 5
        }),
        new CardBase(285, <CardModel>{
            "monster": "loveEvent2",
            "id": "Y5",
            "x1": 1.5,
            "effect": "+{% Boost Food Effect",
            "x2": 4,
            "displayName": "Chocco Box Card",
            "category": "Event",
            "order": 6
        }),
        new CardBase(286, <CardModel>{
            "monster": "loveEvent3",
            "id": "Y15",
            "x1": 1.5,
            "effect": "+{% EXP from monsters",
            "x2": 3,
            "displayName": "Giant Rose Card",
            "category": "Event",
            "order": 7
        }),
        new CardBase(287, <CardModel>{
            "monster": "sheepB",
            "id": "Y6",
            "x1": 3,
            "effect": "+{% MP regen rate",
            "x2": 3,
            "displayName": "Floofie Card",
            "category": "Event",
            "order": 8
        }),
        new CardBase(288, <CardModel>{
            "monster": "snakeY",
            "id": "Y7",
            "x1": 3,
            "effect": "+{ Base LUK",
            "x2": 3,
            "displayName": "Shell Snake Card",
            "category": "Event",
            "order": 9
        }),
        new CardBase(289, <CardModel>{
            "monster": "EasterEvent1",
            "id": "Y8",
            "x1": 1.5,
            "effect": "+{% Card Drop Chance",
            "x2": 1,
            "displayName": "Egggulyte Card",
            "category": "Event",
            "order": 10
        }),
        new CardBase(290, <CardModel>{
            "monster": "EasterEvent2",
            "id": "Y9",
            "x1": 1.5,
            "effect": "+{% Critical Damage",
            "x2": 1,
            "displayName": "Egg Capsule Card",
            "category": "Event",
            "order": 11
        }),
        new CardBase(291, <CardModel>{
            "monster": "shovelY",
            "id": "Y13",
            "x1": 4,
            "effect": "+{ Base Defence",
            "x2": 2,
            "displayName": "Plasti Doug Card",
            "category": "Event",
            "order": 12
        }),
        new CardBase(292, <CardModel>{
            "monster": "crabcakeB",
            "id": "Y10",
            "x1": 4,
            "effect": "+{% Total Drop Rate",
            "x2": 3,
            "displayName": "Mr Blueberry Card",
            "category": "Event",
            "order": 13
        }),
        new CardBase(293, <CardModel>{
            "monster": "SummerEvent1",
            "id": "Y11",
            "x1": 8,
            "effect": "+{% Fishing Away Gains",
            "x2": 1,
            "displayName": "Coastiolyte Card",
            "category": "Event",
            "order": 14
        }),
        new CardBase(294, <CardModel>{
            "monster": "SummerEvent2",
            "id": "Y12",
            "x1": 8,
            "effect": "+{% Catching EXP",
            "x2": 4,
            "displayName": "Summer Spirit Card",
            "category": "Event",
            "order": 15
        }),
        new CardBase(295, <CardModel>{
            "monster": "xmasEvent3",
            "id": "Y14",
            "x1": 1,
            "effect": "+{% Defence from Equipment",
            "x2": 3,
            "displayName": "Golden Giftmas Box Card",
            "category": "Event",
            "order": 16
        }),
        new CardBase(296, <CardModel>{
            "monster": "springEvent1",
            "id": "Y16",
            "x1": 1,
            "effect": "+{% Class EXP (Passive)",
            "x2": 2,
            "displayName": "Bubbulyte Card",
            "category": "Event",
            "order": 17
        }),
        new CardBase(297, <CardModel>{
            "monster": "springEvent2",
            "id": "Y17",
            "x1": 1,
            "effect": "+{% All Skill EXP (Passive)",
            "x2": 2,
            "displayName": "Spring Splendor Card",
            "category": "Event",
            "order": 18
        }),
        new CardBase(298, <CardModel>{
            "monster": "fallEvent1",
            "id": "Y18",
            "x1": 3,
            "effect": "+{ Star Talent Pts (Passive)",
            "x2": 4,
            "displayName": "Falloween Pumpkin Card",
            "category": "Event",
            "order": 19
        }),
        new CardBase(299, <CardModel>{
            "monster": "anni4Event1",
            "id": "Y19",
            "x1": 4,
            "effect": "+{% Drop Rate (Passive)",
            "x2": 2,
            "displayName": "IdleOn 4th Anniversary Card",
            "category": "Event",
            "order": 20
        }),
        new CardBase(300, <CardModel>{
            "monster": "cropfallEvent1",
            "id": "Y20",
            "x1": 6,
            "effect": "+{% Gold Food Effect (Passive)",
            "x2": 4,
            "displayName": "Bort The Cornhusk Card",
            "category": "Event",
            "order": 21
        }),
        new CardBase(301, <CardModel>{
            "monster": "xmasEvent4",
            "id": "Y21",
            "x1": 1,
            "effect": "+{% Catching Away Gains",
            "x2": 2,
            "displayName": "Big Ol Giftmas Box Card",
            "category": "Event",
            "order": 22
        }),
        new CardBase(302, <CardModel>{
            "monster": "luckEvent1",
            "id": "Y22",
            "x1": 5,
            "effect": "+{% Drop Rate (Passive)",
            "x2": 3,
            "displayName": "Luckulyte Card",
            "category": "Event",
            "order": 23
        }),
        new CardBase(303, <CardModel>{
            "monster": "luckEvent2",
            "id": "Y23",
            "x1": 5,
            "effect": "+{% Money from Monsters",
            "x2": 4,
            "displayName": "Potluck Card",
            "category": "Event",
            "order": 24
        }),
        new CardBase(304, <CardModel>{
            "monster": "anni5Event1",
            "id": "Y24",
            "x1": 6,
            "effect": "+{% Gold Food Effect (Passive)",
            "x2": 5,
            "displayName": "IdleOn 5th Anniversary Card",
            "category": "Event",
            "order": 25
        }),
        new CardBase(305, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{% Base HP",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Event",
            "order": 26
        }),
        new CardBase(306, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{% Base HP",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Event",
            "order": 27
        }),
        new CardBase(307, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{% Base HP",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Event",
            "order": 28
        }),
        new CardBase(308, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{% Base HP",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Event",
            "order": 29
        }),
        new CardBase(309, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{% Base HP",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Event",
            "order": 30
        }),
        new CardBase(310, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{% Base HP",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Event",
            "order": 31
        }),
        new CardBase(311, <CardModel>{
            "monster": "Blank",
            "id": "A0",
            "x1": 10,
            "effect": "+{% Base HP",
            "x2": 3,
            "displayName": "FILLER",
            "category": "Event",
            "order": 32
        })    
]
}
