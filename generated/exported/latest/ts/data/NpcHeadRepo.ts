import { NpcHeadModel } from '../model/npcHeadModel';

export class NpcHeadBase { constructor(public index: number, public data: NpcHeadModel) { } }



export const initNpcHeadRepo = () => {
    return [    
        new NpcHeadBase(0, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Bandit Bob's Hideout",
            "kind": "",
            "birthWeight": 5.09,
            "starSign": "Aries",
            "mothersMaidenName": "Sanchez",
            "rolled": false
        }),
        new NpcHeadBase(1, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "Crystal Basecamp",
            "kind": "",
            "birthWeight": 1.06,
            "starSign": "Leo",
            "mothersMaidenName": "Lawless",
            "rolled": false
        }),
        new NpcHeadBase(2, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "Overpass of Sound",
            "kind": "",
            "birthWeight": 2.05,
            "starSign": "Capricorn",
            "mothersMaidenName": "Upson",
            "rolled": false
        }),
        new NpcHeadBase(3, <NpcHeadModel>{
            "world": "Hyperion Nebula",
            "location": "Cocoa Tunnel",
            "kind": "",
            "birthWeight": 2.28,
            "starSign": "Pisces",
            "mothersMaidenName": "Resnick",
            "rolled": false
        }),
        new NpcHeadBase(4, <NpcHeadModel>{
            "world": "Shimmerfin Deep",
            "location": "",
            "kind": "",
            "birthWeight": 5.01,
            "starSign": "Pisces",
            "mothersMaidenName": "Davis",
            "rolled": true
        }),
        new NpcHeadBase(5, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Blunder Hills",
            "kind": "Event",
            "birthWeight": 3.29,
            "starSign": "Pisces",
            "mothersMaidenName": "Trussel",
            "rolled": false
        }),
        new NpcHeadBase(6, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Blunder Hills",
            "kind": "",
            "birthWeight": 8.43,
            "starSign": "Aries",
            "mothersMaidenName": "Wilson",
            "rolled": false
        }),
        new NpcHeadBase(7, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Vegetable Patch",
            "kind": "Secret",
            "birthWeight": 6.97,
            "starSign": "Cancer",
            "mothersMaidenName": "Rodriguez",
            "rolled": false
        }),
        new NpcHeadBase(8, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Djonnuttown",
            "kind": "Secret",
            "birthWeight": 2.88,
            "starSign": "Sagittarius",
            "mothersMaidenName": "Hancock",
            "rolled": false
        }),
        new NpcHeadBase(9, <NpcHeadModel>{
            "world": "Hyperion Nebula",
            "location": "Jelly Cube Bridge",
            "kind": "",
            "birthWeight": 5.74,
            "starSign": "Taurus",
            "mothersMaidenName": "Lewis",
            "rolled": false
        }),
        new NpcHeadBase(10, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "Frostbite Towndra",
            "kind": "",
            "birthWeight": 5.57,
            "starSign": "Taurus",
            "mothersMaidenName": "Uflann",
            "rolled": false
        }),
        new NpcHeadBase(11, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Slamabam Straightaway",
            "kind": "",
            "birthWeight": 1.2,
            "starSign": "Libra",
            "mothersMaidenName": "Ramirez",
            "rolled": false
        }),
        new NpcHeadBase(12, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "The Mimic Hole",
            "kind": "",
            "birthWeight": 3.06,
            "starSign": "Taurus",
            "mothersMaidenName": "Garcia",
            "rolled": false
        }),
        new NpcHeadBase(13, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "YumYum Grotto",
            "kind": "PC",
            "birthWeight": 9.36,
            "starSign": "Scorpio",
            "mothersMaidenName": "Fletcher",
            "rolled": false
        }),
        new NpcHeadBase(14, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Blunder Hills",
            "kind": "Event",
            "birthWeight": 6.99,
            "starSign": "Pisces",
            "mothersMaidenName": "Bateman",
            "rolled": false
        }),
        new NpcHeadBase(15, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "YumYum Grotto",
            "kind": "",
            "birthWeight": -1,
            "starSign": "Aries",
            "mothersMaidenName": "Zeaser",
            "rolled": true
        }),
        new NpcHeadBase(16, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "YumYum Grotto",
            "kind": "",
            "birthWeight": 7.79,
            "starSign": "Libra",
            "mothersMaidenName": "Severson",
            "rolled": true
        }),
        new NpcHeadBase(17, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "Cryo Catacombs",
            "kind": "",
            "birthWeight": 8.75,
            "starSign": "Leo",
            "mothersMaidenName": "Vogal",
            "rolled": false
        }),
        new NpcHeadBase(18, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Hollowed Trunk",
            "kind": "",
            "birthWeight": 12,
            "starSign": "Aquarius",
            "mothersMaidenName": "Constantinople",
            "rolled": false
        }),
        new NpcHeadBase(19, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "YumYum Grotto",
            "kind": "",
            "birthWeight": 9.09,
            "starSign": "Cancer",
            "mothersMaidenName": "Harris",
            "rolled": false
        }),
        new NpcHeadBase(20, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Djonnuttown",
            "kind": "",
            "birthWeight": 2.62,
            "starSign": "Capricorn",
            "mothersMaidenName": "Perez",
            "rolled": false
        }),
        new NpcHeadBase(21, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "",
            "kind": "",
            "birthWeight": 9.61,
            "starSign": "Capricorn",
            "mothersMaidenName": "Fietzer",
            "rolled": true
        }),
        new NpcHeadBase(22, <NpcHeadModel>{
            "world": "",
            "location": "Encroaching Forest Villas",
            "kind": "",
            "birthWeight": 4.83,
            "starSign": "Cancer",
            "mothersMaidenName": "Hernandez",
            "rolled": false
        }),
        new NpcHeadBase(23, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Blunder Hills",
            "kind": "Event",
            "birthWeight": 5.65,
            "starSign": "Pisces",
            "mothersMaidenName": "Sanchez",
            "rolled": false
        }),
        new NpcHeadBase(24, <NpcHeadModel>{
            "world": "Hyperion Nebula",
            "location": "Outskirts of Fallstar Isle",
            "kind": "",
            "birthWeight": 4.46,
            "starSign": "Libra",
            "mothersMaidenName": "Darnell",
            "rolled": false
        }),
        new NpcHeadBase(25, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Blunder Hills",
            "kind": "Event",
            "birthWeight": 4.14,
            "starSign": "Pisces",
            "mothersMaidenName": "Wagner",
            "rolled": false
        }),
        new NpcHeadBase(26, <NpcHeadModel>{
            "world": "",
            "location": "",
            "kind": "",
            "birthWeight": 2.72,
            "starSign": "Scorpio",
            "mothersMaidenName": "Schickowski",
            "rolled": false
        }),
        new NpcHeadBase(27, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Faraway Piers",
            "kind": "",
            "birthWeight": 6.75,
            "starSign": "Pisces",
            "mothersMaidenName": "Hoffman",
            "rolled": true
        }),
        new NpcHeadBase(28, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Winding Willows",
            "kind": "",
            "birthWeight": 7.6,
            "starSign": "Sagittarius",
            "mothersMaidenName": "Taylor",
            "rolled": false
        }),
        new NpcHeadBase(29, <NpcHeadModel>{
            "world": "",
            "location": "",
            "kind": "",
            "birthWeight": 1.01,
            "starSign": "Aries",
            "mothersMaidenName": "Vanderpoel",
            "rolled": false
        }),
        new NpcHeadBase(30, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Heaty Hole",
            "kind": "",
            "birthWeight": 5.49,
            "starSign": "Cancer",
            "mothersMaidenName": "Darnell",
            "rolled": false
        }),
        new NpcHeadBase(31, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Blunder Hills",
            "kind": "Event",
            "birthWeight": 2.4,
            "starSign": "Capricorn",
            "mothersMaidenName": "Taylor",
            "rolled": false
        }),
        new NpcHeadBase(32, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Tunnels Entrance",
            "kind": "",
            "birthWeight": 6.45,
            "starSign": "Gemini",
            "mothersMaidenName": "Thomas",
            "rolled": false
        }),
        new NpcHeadBase(33, <NpcHeadModel>{
            "world": "Hyperion Nebula",
            "location": "Outer World Town",
            "kind": "",
            "birthWeight": 4.26,
            "starSign": "Pisces",
            "mothersMaidenName": "Ramachandrann",
            "rolled": false
        }),
        new NpcHeadBase(34, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Shifty Sandbox",
            "kind": "",
            "birthWeight": 3.11,
            "starSign": "Libra",
            "mothersMaidenName": "Anderson",
            "rolled": false
        }),
        new NpcHeadBase(35, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Blunder Hills",
            "kind": "",
            "birthWeight": 1.56,
            "starSign": "Capricorn",
            "mothersMaidenName": "Woo",
            "rolled": false
        }),
        new NpcHeadBase(36, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Froggy Fields",
            "kind": "",
            "birthWeight": 6.82,
            "starSign": "Leo",
            "mothersMaidenName": "Johnson",
            "rolled": false
        }),
        new NpcHeadBase(37, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "Frostbite Towndra",
            "kind": "",
            "birthWeight": 3.42,
            "starSign": "Sagittarius",
            "mothersMaidenName": "Jenson",
            "rolled": false
        }),
        new NpcHeadBase(38, <NpcHeadModel>{
            "world": "Spirited Valley",
            "location": "Picnic Bridgeways",
            "kind": "",
            "birthWeight": 5.55,
            "starSign": "Sagittarius",
            "mothersMaidenName": "Ashwoon",
            "rolled": false
        }),
        new NpcHeadBase(39, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "Frostbite Towndra",
            "kind": "",
            "birthWeight": 3.35,
            "starSign": "Virgo",
            "mothersMaidenName": "Cast",
            "rolled": false
        }),
        new NpcHeadBase(40, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Freefall Caverns",
            "kind": "",
            "birthWeight": 9.31,
            "starSign": "Taurus",
            "mothersMaidenName": "Thomas",
            "rolled": false
        }),
        new NpcHeadBase(41, <NpcHeadModel>{
            "world": "Spirited Valley",
            "location": "Spirit Village",
            "kind": "",
            "birthWeight": 8.71,
            "starSign": "Libra",
            "mothersMaidenName": "Illingsworth",
            "rolled": false
        }),
        new NpcHeadBase(42, <NpcHeadModel>{
            "world": "Smolderin' Plateau",
            "location": "Magma Rivertown",
            "kind": "",
            "birthWeight": 4.98,
            "starSign": "Scorpio",
            "mothersMaidenName": "Tapia",
            "rolled": false
        }),
        new NpcHeadBase(43, <NpcHeadModel>{
            "world": "Spirited Valley",
            "location": "Troll Broodnest",
            "kind": "",
            "birthWeight": 8.61,
            "starSign": "Scorpio",
            "mothersMaidenName": "Tiernan",
            "rolled": false
        }),
        new NpcHeadBase(44, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "Snowfield Outskirts",
            "kind": "",
            "birthWeight": 7.48,
            "starSign": "Gemini",
            "mothersMaidenName": "Ziegler",
            "rolled": false
        }),
        new NpcHeadBase(45, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Up Up Down Down",
            "kind": "",
            "birthWeight": 3.03,
            "starSign": "Libra",
            "mothersMaidenName": "Thomas",
            "rolled": false
        }),
        new NpcHeadBase(46, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "Trappers Folly",
            "kind": "",
            "birthWeight": 5.64,
            "starSign": "Leo",
            "mothersMaidenName": "Aikin",
            "rolled": false
        }),
        new NpcHeadBase(47, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Blunder Hills",
            "kind": "Event",
            "birthWeight": 9.37,
            "starSign": "Cancer",
            "mothersMaidenName": "Williams",
            "rolled": false
        }),
        new NpcHeadBase(48, <NpcHeadModel>{
            "world": "Spirited Valley",
            "location": "",
            "kind": "",
            "birthWeight": 2.04,
            "starSign": "Cancer",
            "mothersMaidenName": "Lewis",
            "rolled": true
        }),
        new NpcHeadBase(49, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Secret",
            "kind": "Secret",
            "birthWeight": 7.2,
            "starSign": "Aries",
            "mothersMaidenName": "Rodriguez",
            "rolled": false
        }),
        new NpcHeadBase(50, <NpcHeadModel>{
            "world": "Hyperion Nebula",
            "location": "Flamboyant Bayou",
            "kind": "",
            "birthWeight": 2.77,
            "starSign": "Aquarius",
            "mothersMaidenName": "Sawyer",
            "rolled": false
        }),
        new NpcHeadBase(51, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Blunder Hills",
            "kind": "",
            "birthWeight": 1.09,
            "starSign": "Cancer",
            "mothersMaidenName": "Jackson",
            "rolled": false
        }),
        new NpcHeadBase(52, <NpcHeadModel>{
            "world": "Smolderin' Plateau",
            "location": "Magma Rivertown",
            "kind": "",
            "birthWeight": 6.29,
            "starSign": "Taurus",
            "mothersMaidenName": "Hancock",
            "rolled": false
        }),
        new NpcHeadBase(53, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Freefall Caverns",
            "kind": "",
            "birthWeight": 7.84,
            "starSign": "Virgo",
            "mothersMaidenName": "Martinez",
            "rolled": false
        }),
        new NpcHeadBase(54, <NpcHeadModel>{
            "world": "Hyperion Nebula",
            "location": "Outer World Town",
            "kind": "",
            "birthWeight": 2.73,
            "starSign": "Cancer",
            "mothersMaidenName": "Schiebel",
            "rolled": false
        }),
        new NpcHeadBase(55, <NpcHeadModel>{
            "world": "Hyperion Nebula",
            "location": "Outer World Town",
            "kind": "Secret",
            "birthWeight": 8.72,
            "starSign": "Scorpio",
            "mothersMaidenName": "Root",
            "rolled": false
        }),
        new NpcHeadBase(56, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Encroaching Forest Villas, YumYum Grotto",
            "kind": "",
            "birthWeight": 9.07,
            "starSign": "Gemini",
            "mothersMaidenName": "Bauer",
            "rolled": true
        }),
        new NpcHeadBase(57, <NpcHeadModel>{
            "world": "Hyperion Nebula",
            "location": "Donut Drive-In",
            "kind": "",
            "birthWeight": 1.83,
            "starSign": "Aquarius",
            "mothersMaidenName": "Reardon",
            "rolled": false
        }),
        new NpcHeadBase(58, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Deepwater Docks",
            "kind": "",
            "birthWeight": 7.66,
            "starSign": "Gemini",
            "mothersMaidenName": "Duffman",
            "rolled": false
        }),
        new NpcHeadBase(59, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Tucked Away",
            "kind": "",
            "birthWeight": 3.74,
            "starSign": "Gemini",
            "mothersMaidenName": "Stahl",
            "rolled": true
        }),
        new NpcHeadBase(60, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Froggy Fields",
            "kind": "",
            "birthWeight": 3.7,
            "starSign": "Libra",
            "mothersMaidenName": "Jones",
            "rolled": false
        }),
        new NpcHeadBase(61, <NpcHeadModel>{
            "world": "Smolderin' Plateau",
            "location": "Cracker Jack Lake",
            "kind": "",
            "birthWeight": 6.77,
            "starSign": "Cancer",
            "mothersMaidenName": "Leisinger",
            "rolled": false
        }),
        new NpcHeadBase(62, <NpcHeadModel>{
            "world": "Smolderin' Plateau",
            "location": "Lampar Lake",
            "kind": "",
            "birthWeight": 4.32,
            "starSign": "Virgo",
            "mothersMaidenName": "Irwin",
            "rolled": false
        }),
        new NpcHeadBase(63, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "YumYum Grotto",
            "kind": "",
            "birthWeight": 1.2,
            "starSign": "Taurus",
            "mothersMaidenName": "Clark",
            "rolled": false
        }),
        new NpcHeadBase(64, <NpcHeadModel>{
            "world": "Spirited Valley",
            "location": "Sleepy Skyline",
            "kind": "",
            "birthWeight": 6.14,
            "starSign": "Leo",
            "mothersMaidenName": "Dugelman",
            "rolled": false
        }),
        new NpcHeadBase(65, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Valley Of The Beans",
            "kind": "",
            "birthWeight": 2.29,
            "starSign": "Taurus",
            "mothersMaidenName": "Lopez",
            "rolled": false
        }),
        new NpcHeadBase(66, <NpcHeadModel>{
            "world": "Hyperion Nebula",
            "location": "The Untraveled Octopath",
            "kind": "",
            "birthWeight": 6.87,
            "starSign": "Capricorn",
            "mothersMaidenName": "Ashwoon",
            "rolled": false
        }),
        new NpcHeadBase(67, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Froggy Fields",
            "kind": "Secret",
            "birthWeight": 3.32,
            "starSign": "Aquarius",
            "mothersMaidenName": "Ramirez",
            "rolled": false
        }),
        new NpcHeadBase(68, <NpcHeadModel>{
            "world": "Hyperion Nebula",
            "location": "Wurm Highway",
            "kind": "",
            "birthWeight": 1.1,
            "starSign": "Scorpio",
            "mothersMaidenName": "Mills",
            "rolled": false
        }),
        new NpcHeadBase(69, <NpcHeadModel>{
            "world": "Shimmerfin Deep",
            "location": "",
            "kind": "",
            "birthWeight": 5.05,
            "starSign": "Gemini",
            "mothersMaidenName": "Davidson",
            "rolled": true
        }),
        new NpcHeadBase(70, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Blunder Hills",
            "kind": "",
            "birthWeight": 1.54,
            "starSign": "Pisces",
            "mothersMaidenName": "Garcia",
            "rolled": false
        }),
        new NpcHeadBase(71, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Faraway Piers",
            "kind": "",
            "birthWeight": 1.67,
            "starSign": "Sagittarius",
            "mothersMaidenName": "Taylor",
            "rolled": false
        }),
        new NpcHeadBase(72, <NpcHeadModel>{
            "world": "",
            "location": "Tutorial",
            "kind": "Secret",
            "birthWeight": 1.57,
            "starSign": "Taurus",
            "mothersMaidenName": "Rodriguez",
            "rolled": false
        }),
        new NpcHeadBase(73, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "Mamooooth Mountain",
            "kind": "",
            "birthWeight": 6.48,
            "starSign": "Leo",
            "mothersMaidenName": "Chambers",
            "rolled": false
        }),
        new NpcHeadBase(74, <NpcHeadModel>{
            "world": "Smolderin' Plateau",
            "location": "Naut Sake Perimeter",
            "kind": "",
            "birthWeight": 7.11,
            "starSign": "Capricorn",
            "mothersMaidenName": "Moody",
            "rolled": false
        }),
        new NpcHeadBase(75, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "The Mimic Hole",
            "kind": "",
            "birthWeight": 4.16,
            "starSign": "Aries",
            "mothersMaidenName": "Jones",
            "rolled": false
        }),
        new NpcHeadBase(76, <NpcHeadModel>{
            "world": "Shimmerfin Deep",
            "location": "",
            "kind": "",
            "birthWeight": 1.09,
            "starSign": "Taurus",
            "mothersMaidenName": "Dugelman",
            "rolled": true
        }),
        new NpcHeadBase(77, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "The Stache Split",
            "kind": "",
            "birthWeight": 5.93,
            "starSign": "Libra",
            "mothersMaidenName": "Vanderpoel",
            "rolled": false
        }),
        new NpcHeadBase(78, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Dessert Dunes",
            "kind": "",
            "birthWeight": 5.14,
            "starSign": "Gemini",
            "mothersMaidenName": "Williams",
            "rolled": false
        }),
        new NpcHeadBase(79, <NpcHeadModel>{
            "world": "Spirited Valley",
            "location": "Spirit Village",
            "kind": "",
            "birthWeight": 1.01,
            "starSign": "Scorpio",
            "mothersMaidenName": "Sawyer",
            "rolled": false
        }),
        new NpcHeadBase(80, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "The Base Of The Bark",
            "kind": "",
            "birthWeight": 4.51,
            "starSign": "Virgo",
            "mothersMaidenName": "Gonzalez",
            "rolled": false
        }),
        new NpcHeadBase(81, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Jungle Perimeter",
            "kind": "",
            "birthWeight": 2.73,
            "starSign": "Capricorn",
            "mothersMaidenName": "Wilson",
            "rolled": false
        }),
        new NpcHeadBase(82, <NpcHeadModel>{
            "world": "Spirited Valley",
            "location": "Above the Clouds",
            "kind": "",
            "birthWeight": 6.52,
            "starSign": "Gemini",
            "mothersMaidenName": "Soloman",
            "rolled": false
        }),
        new NpcHeadBase(83, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Rats Nest",
            "kind": "",
            "birthWeight": 1.31,
            "starSign": "Leo",
            "mothersMaidenName": "Perez",
            "rolled": false
        }),
        new NpcHeadBase(84, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Where The Branches End",
            "kind": "",
            "birthWeight": 8.82,
            "starSign": "Sagittarius",
            "mothersMaidenName": "Harris",
            "rolled": false
        }),
        new NpcHeadBase(85, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Encroaching Forest Villas",
            "kind": "",
            "birthWeight": 6.35,
            "starSign": "Scorpio",
            "mothersMaidenName": "Taylor",
            "rolled": false
        }),
        new NpcHeadBase(86, <NpcHeadModel>{
            "world": "Smolderin' Plateau",
            "location": "Miner Mole Outskirts",
            "kind": "",
            "birthWeight": 3.91,
            "starSign": "Capricorn",
            "mothersMaidenName": "Kalleg",
            "rolled": false
        }),
        new NpcHeadBase(87, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Grandfrog's Backyard",
            "kind": "",
            "birthWeight": 6.71,
            "starSign": "Sagittarius",
            "mothersMaidenName": "Soukup",
            "rolled": false
        }),
        new NpcHeadBase(88, <NpcHeadModel>{
            "world": "Shimmerfin Deep",
            "location": "",
            "kind": "",
            "birthWeight": 9.49,
            "starSign": "Aries",
            "mothersMaidenName": "McCormack",
            "rolled": true
        }),
        new NpcHeadBase(89, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Blunder Hills",
            "kind": "",
            "birthWeight": 7.1,
            "starSign": "Taurus",
            "mothersMaidenName": "Wilson",
            "rolled": false
        }),
        new NpcHeadBase(90, <NpcHeadModel>{
            "world": "Spirited Valley",
            "location": "Bamboo Laboredge",
            "kind": "",
            "birthWeight": 2.54,
            "starSign": "Virgo",
            "mothersMaidenName": "Soukup",
            "rolled": false
        }),
        new NpcHeadBase(91, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Froggy Fields",
            "kind": "",
            "birthWeight": 5.01,
            "starSign": "Taurus",
            "mothersMaidenName": "Williams",
            "rolled": false
        }),
        new NpcHeadBase(92, <NpcHeadModel>{
            "world": "",
            "location": "",
            "kind": "",
            "birthWeight": 1.37,
            "starSign": "Taurus",
            "mothersMaidenName": "Reardon",
            "rolled": false
        }),
        new NpcHeadBase(93, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "YumYum Grotto",
            "kind": "",
            "birthWeight": 1.74,
            "starSign": "Cancer",
            "mothersMaidenName": "Ingram",
            "rolled": false
        }),
        new NpcHeadBase(94, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Sands of Time",
            "kind": "",
            "birthWeight": 1.69,
            "starSign": "Taurus",
            "mothersMaidenName": "Brown",
            "rolled": false
        }),
        new NpcHeadBase(95, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Salty Shores",
            "kind": "",
            "birthWeight": 8.71,
            "starSign": "Aquarius",
            "mothersMaidenName": "Gonzalez",
            "rolled": false
        }),
        new NpcHeadBase(96, <NpcHeadModel>{
            "world": "Spirited Valley",
            "location": "Edge of the Valley",
            "kind": "",
            "birthWeight": 2.81,
            "starSign": "Taurus",
            "mothersMaidenName": "Hancock",
            "rolled": false
        }),
        new NpcHeadBase(97, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Spore Meadows",
            "kind": "",
            "birthWeight": 9.32,
            "starSign": "Leo",
            "mothersMaidenName": "Thompson",
            "rolled": false
        }),
        new NpcHeadBase(98, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "Inside the Igloo",
            "kind": "",
            "birthWeight": 3.97,
            "starSign": "Virgo",
            "mothersMaidenName": "Rice",
            "rolled": false
        }),
        new NpcHeadBase(99, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "The Grandioso Canyon",
            "kind": "",
            "birthWeight": 5.3,
            "starSign": "Libra",
            "mothersMaidenName": "Johnson",
            "rolled": false
        }),
        new NpcHeadBase(100, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "Signature Slopes",
            "kind": "",
            "birthWeight": 5.03,
            "starSign": "Sagittarius",
            "mothersMaidenName": "Napier",
            "rolled": false
        }),
        new NpcHeadBase(101, <NpcHeadModel>{
            "world": "Shimmerfin Deep",
            "location": "",
            "kind": "",
            "birthWeight": 9.12,
            "starSign": "Gemini",
            "mothersMaidenName": "Darnell",
            "rolled": true
        })    
]
}
