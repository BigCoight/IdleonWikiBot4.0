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
            "mothersMaidenName": "Sanchez"
        }),
        new NpcHeadBase(1, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "Crystal Basecamp",
            "kind": "",
            "birthWeight": 1.06,
            "starSign": "Leo",
            "mothersMaidenName": "Lawless"
        }),
        new NpcHeadBase(2, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "Overpass of Sound",
            "kind": "",
            "birthWeight": 2.05,
            "starSign": "Capricorn",
            "mothersMaidenName": "Upson"
        }),
        new NpcHeadBase(3, <NpcHeadModel>{
            "world": "Hyperion Nebula",
            "location": "Cocoa Tunnel",
            "kind": "",
            "birthWeight": 2.28,
            "starSign": "Pisces",
            "mothersMaidenName": "Resnick"
        }),
        new NpcHeadBase(4, <NpcHeadModel>{
            "world": "Shimmerfin Deep",
            "location": "",
            "kind": "",
            "birthWeight": 9.02,
            "starSign": "Leo",
            "mothersMaidenName": "Knutson"
        }),
        new NpcHeadBase(5, <NpcHeadModel>{
            "world": "",
            "location": "",
            "kind": "",
            "birthWeight": 8.44,
            "starSign": "Sagittarius",
            "mothersMaidenName": "Soulis"
        }),
        new NpcHeadBase(6, <NpcHeadModel>{
            "world": "",
            "location": "",
            "kind": "",
            "birthWeight": 3.05,
            "starSign": "Libra",
            "mothersMaidenName": "Dugan"
        }),
        new NpcHeadBase(7, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Blunder Hills",
            "kind": "Event",
            "birthWeight": 3.29,
            "starSign": "Pisces",
            "mothersMaidenName": "Trussel"
        }),
        new NpcHeadBase(8, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Blunder Hills",
            "kind": "",
            "birthWeight": 8.43,
            "starSign": "Aries",
            "mothersMaidenName": "Wilson"
        }),
        new NpcHeadBase(9, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Vegetable Patch",
            "kind": "Secret",
            "birthWeight": 6.97,
            "starSign": "Cancer",
            "mothersMaidenName": "Rodriguez"
        }),
        new NpcHeadBase(10, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Djonnuttown",
            "kind": "Secret",
            "birthWeight": 2.88,
            "starSign": "Sagittarius",
            "mothersMaidenName": "Hancock"
        }),
        new NpcHeadBase(11, <NpcHeadModel>{
            "world": "Hyperion Nebula",
            "location": "Jelly Cube Bridge",
            "kind": "",
            "birthWeight": 5.74,
            "starSign": "Taurus",
            "mothersMaidenName": "Lewis"
        }),
        new NpcHeadBase(12, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "Frostbite Towndra",
            "kind": "",
            "birthWeight": 5.57,
            "starSign": "Taurus",
            "mothersMaidenName": "Uflann"
        }),
        new NpcHeadBase(13, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Slamabam Straightaway",
            "kind": "",
            "birthWeight": 1.2,
            "starSign": "Libra",
            "mothersMaidenName": "Ramirez"
        }),
        new NpcHeadBase(14, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "The Mimic Hole",
            "kind": "",
            "birthWeight": 3.06,
            "starSign": "Taurus",
            "mothersMaidenName": "Garcia"
        }),
        new NpcHeadBase(15, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "YumYum Grotto",
            "kind": "PC",
            "birthWeight": 9.36,
            "starSign": "Scorpio",
            "mothersMaidenName": "Fletcher"
        }),
        new NpcHeadBase(16, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Blunder Hills",
            "kind": "Event",
            "birthWeight": 6.99,
            "starSign": "Pisces",
            "mothersMaidenName": "Bateman"
        }),
        new NpcHeadBase(17, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "YumYum Grotto",
            "kind": "",
            "birthWeight": -1,
            "starSign": "Aries",
            "mothersMaidenName": "Zeaser"
        }),
        new NpcHeadBase(18, <NpcHeadModel>{
            "world": "",
            "location": "Balloon Bay",
            "kind": "",
            "birthWeight": 5.4,
            "starSign": "Pisces",
            "mothersMaidenName": "Momma Coral"
        }),
        new NpcHeadBase(19, <NpcHeadModel>{
            "world": "",
            "location": "",
            "kind": "",
            "birthWeight": 7.91,
            "starSign": "Pisces",
            "mothersMaidenName": "Lulloff"
        }),
        new NpcHeadBase(20, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "YumYum Grotto",
            "kind": "",
            "birthWeight": 7.79,
            "starSign": "Libra",
            "mothersMaidenName": "ee"
        }),
        new NpcHeadBase(21, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "Cryo Catacombs",
            "kind": "",
            "birthWeight": 8.75,
            "starSign": "Leo",
            "mothersMaidenName": "Vogal"
        }),
        new NpcHeadBase(22, <NpcHeadModel>{
            "world": "",
            "location": "Barnacle Curb",
            "kind": "",
            "birthWeight": 6.63,
            "starSign": "Capricorn",
            "mothersMaidenName": "Mccord"
        }),
        new NpcHeadBase(23, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Hollowed Trunk",
            "kind": "",
            "birthWeight": 12,
            "starSign": "Aquarius",
            "mothersMaidenName": "Constantinople"
        }),
        new NpcHeadBase(24, <NpcHeadModel>{
            "world": "",
            "location": "",
            "kind": "",
            "birthWeight": 4.82,
            "starSign": "Aquarius",
            "mothersMaidenName": "Hylan"
        }),
        new NpcHeadBase(25, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "YumYum Grotto",
            "kind": "",
            "birthWeight": 9.09,
            "starSign": "Cancer",
            "mothersMaidenName": "Harris"
        }),
        new NpcHeadBase(26, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Djonnuttown",
            "kind": "",
            "birthWeight": 2.62,
            "starSign": "Capricorn",
            "mothersMaidenName": "Perez"
        }),
        new NpcHeadBase(27, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Encroaching Forest Villas",
            "kind": "",
            "birthWeight": 4.83,
            "starSign": "Cancer",
            "mothersMaidenName": "Hernandez"
        }),
        new NpcHeadBase(28, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Blunder Hills",
            "kind": "Event",
            "birthWeight": 5.65,
            "starSign": "Pisces",
            "mothersMaidenName": "Sanchez"
        }),
        new NpcHeadBase(29, <NpcHeadModel>{
            "world": "Hyperion Nebula",
            "location": "Outskirts of Fallstar Isle",
            "kind": "",
            "birthWeight": 4.46,
            "starSign": "Libra",
            "mothersMaidenName": "Darnell"
        }),
        new NpcHeadBase(30, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Blunder Hills",
            "kind": "Event",
            "birthWeight": 4.14,
            "starSign": "Pisces",
            "mothersMaidenName": "Wagner"
        }),
        new NpcHeadBase(31, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Faraway Piers",
            "kind": "",
            "birthWeight": 6.75,
            "starSign": "Pisces",
            "mothersMaidenName": "ee"
        }),
        new NpcHeadBase(32, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Winding Willows",
            "kind": "",
            "birthWeight": 7.6,
            "starSign": "Sagittarius",
            "mothersMaidenName": "Taylor"
        }),
        new NpcHeadBase(33, <NpcHeadModel>{
            "world": "",
            "location": "",
            "kind": "",
            "birthWeight": 1.01,
            "starSign": "Aries",
            "mothersMaidenName": "Vanderpoel"
        }),
        new NpcHeadBase(34, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Heaty Hole",
            "kind": "",
            "birthWeight": 5.49,
            "starSign": "Cancer",
            "mothersMaidenName": "Darnell"
        }),
        new NpcHeadBase(35, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Blunder Hills",
            "kind": "Event",
            "birthWeight": 2.4,
            "starSign": "Capricorn",
            "mothersMaidenName": "Taylor"
        }),
        new NpcHeadBase(36, <NpcHeadModel>{
            "world": "",
            "location": "Pirate Upper Deck",
            "kind": "",
            "birthWeight": 5.67,
            "starSign": "Scorpio",
            "mothersMaidenName": "Soloman"
        }),
        new NpcHeadBase(37, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Tunnels Entrance",
            "kind": "",
            "birthWeight": 6.45,
            "starSign": "Gemini",
            "mothersMaidenName": "Thomas"
        }),
        new NpcHeadBase(38, <NpcHeadModel>{
            "world": "Hyperion Nebula",
            "location": "Outer World Town",
            "kind": "",
            "birthWeight": 4.26,
            "starSign": "Pisces",
            "mothersMaidenName": "Ramachandrann"
        }),
        new NpcHeadBase(39, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Shifty Sandbox",
            "kind": "",
            "birthWeight": 3.11,
            "starSign": "Libra",
            "mothersMaidenName": "Anderson"
        }),
        new NpcHeadBase(40, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Blunder Hills",
            "kind": "",
            "birthWeight": 1.56,
            "starSign": "Capricorn",
            "mothersMaidenName": "Woo"
        }),
        new NpcHeadBase(41, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Froggy Fields",
            "kind": "",
            "birthWeight": 6.82,
            "starSign": "Leo",
            "mothersMaidenName": "Johnson"
        }),
        new NpcHeadBase(42, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "Frostbite Towndra",
            "kind": "",
            "birthWeight": 3.42,
            "starSign": "Sagittarius",
            "mothersMaidenName": "Jenson"
        }),
        new NpcHeadBase(43, <NpcHeadModel>{
            "world": "Spirited Valley",
            "location": "Picnic Bridgeways",
            "kind": "",
            "birthWeight": 5.55,
            "starSign": "Sagittarius",
            "mothersMaidenName": "Ashwoon"
        }),
        new NpcHeadBase(44, <NpcHeadModel>{
            "world": "",
            "location": "",
            "kind": "",
            "birthWeight": 1.49,
            "starSign": "Scorpio",
            "mothersMaidenName": "Schlicht"
        }),
        new NpcHeadBase(45, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "Frostbite Towndra",
            "kind": "",
            "birthWeight": 3.35,
            "starSign": "Virgo",
            "mothersMaidenName": "Cast"
        }),
        new NpcHeadBase(46, <NpcHeadModel>{
            "world": "",
            "location": "",
            "kind": "",
            "birthWeight": 2.4,
            "starSign": "Scorpio",
            "mothersMaidenName": "Kassing"
        }),
        new NpcHeadBase(47, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Freefall Caverns",
            "kind": "",
            "birthWeight": 9.31,
            "starSign": "Taurus",
            "mothersMaidenName": "Thomas"
        }),
        new NpcHeadBase(48, <NpcHeadModel>{
            "world": "Spirited Valley",
            "location": "Spirit Village",
            "kind": "",
            "birthWeight": 8.71,
            "starSign": "Libra",
            "mothersMaidenName": "Illingsworth"
        }),
        new NpcHeadBase(49, <NpcHeadModel>{
            "world": "Smolderin' Plateau",
            "location": "Magma Rivertown",
            "kind": "",
            "birthWeight": 4.98,
            "starSign": "Scorpio",
            "mothersMaidenName": "Tapia"
        }),
        new NpcHeadBase(50, <NpcHeadModel>{
            "world": "Spirited Valley",
            "location": "Troll Broodnest",
            "kind": "",
            "birthWeight": 8.61,
            "starSign": "Scorpio",
            "mothersMaidenName": "Tiernan"
        }),
        new NpcHeadBase(51, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "Snowfield Outskirts",
            "kind": "",
            "birthWeight": 7.48,
            "starSign": "Gemini",
            "mothersMaidenName": "Ziegler"
        }),
        new NpcHeadBase(52, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Up Up Down Down",
            "kind": "",
            "birthWeight": 3.03,
            "starSign": "Libra",
            "mothersMaidenName": "Thomas"
        }),
        new NpcHeadBase(53, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "Trappers Folly",
            "kind": "",
            "birthWeight": 5.64,
            "starSign": "Leo",
            "mothersMaidenName": "Aikin"
        }),
        new NpcHeadBase(54, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Blunder Hills",
            "kind": "Event",
            "birthWeight": 9.37,
            "starSign": "Cancer",
            "mothersMaidenName": "Williams"
        }),
        new NpcHeadBase(55, <NpcHeadModel>{
            "world": "",
            "location": "",
            "kind": "",
            "birthWeight": 1.87,
            "starSign": "Gemini",
            "mothersMaidenName": "Ziegler"
        }),
        new NpcHeadBase(56, <NpcHeadModel>{
            "world": "Spirited Valley",
            "location": "Troll Playground",
            "kind": "",
            "birthWeight": 2.39,
            "starSign": "Aries",
            "mothersMaidenName": "eiss"
        }),
        new NpcHeadBase(57, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Secret",
            "kind": "Secret",
            "birthWeight": 7.2,
            "starSign": "Aries",
            "mothersMaidenName": "Rodriguez"
        }),
        new NpcHeadBase(58, <NpcHeadModel>{
            "world": "",
            "location": "",
            "kind": "",
            "birthWeight": 7.59,
            "starSign": "Capricorn",
            "mothersMaidenName": "Yang"
        }),
        new NpcHeadBase(59, <NpcHeadModel>{
            "world": "Hyperion Nebula",
            "location": "Flamboyant Bayou",
            "kind": "",
            "birthWeight": 2.77,
            "starSign": "Aquarius",
            "mothersMaidenName": "Sawyer"
        }),
        new NpcHeadBase(60, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Blunder Hills",
            "kind": "",
            "birthWeight": 1.09,
            "starSign": "Cancer",
            "mothersMaidenName": "Jackson"
        }),
        new NpcHeadBase(61, <NpcHeadModel>{
            "world": "Smolderin' Plateau",
            "location": "Magma Rivertown",
            "kind": "",
            "birthWeight": 6.29,
            "starSign": "Taurus",
            "mothersMaidenName": "Hancock"
        }),
        new NpcHeadBase(62, <NpcHeadModel>{
            "world": "",
            "location": "",
            "kind": "",
            "birthWeight": 8.56,
            "starSign": "Cancer",
            "mothersMaidenName": "Mills"
        }),
        new NpcHeadBase(63, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Freefall Caverns",
            "kind": "",
            "birthWeight": 7.84,
            "starSign": "Virgo",
            "mothersMaidenName": "Martinez"
        }),
        new NpcHeadBase(64, <NpcHeadModel>{
            "world": "Hyperion Nebula",
            "location": "Outer World Town",
            "kind": "",
            "birthWeight": 2.73,
            "starSign": "Cancer",
            "mothersMaidenName": "Schiebel"
        }),
        new NpcHeadBase(65, <NpcHeadModel>{
            "world": "Hyperion Nebula",
            "location": "Outer World Town",
            "kind": "Secret",
            "birthWeight": 8.72,
            "starSign": "Scorpio",
            "mothersMaidenName": "Root"
        }),
        new NpcHeadBase(66, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Encroaching Forest Villas, YumYum Grotto",
            "kind": "",
            "birthWeight": 9.07,
            "starSign": "Gemini",
            "mothersMaidenName": "ee"
        }),
        new NpcHeadBase(67, <NpcHeadModel>{
            "world": "Hyperion Nebula",
            "location": "Donut Drive-In",
            "kind": "",
            "birthWeight": 1.83,
            "starSign": "Aquarius",
            "mothersMaidenName": "Reardon"
        }),
        new NpcHeadBase(68, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Deepwater Docks",
            "kind": "",
            "birthWeight": 7.66,
            "starSign": "Gemini",
            "mothersMaidenName": "Duffman"
        }),
        new NpcHeadBase(69, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Tucked Away",
            "kind": "",
            "birthWeight": 3.74,
            "starSign": "Gemini",
            "mothersMaidenName": "ee"
        }),
        new NpcHeadBase(70, <NpcHeadModel>{
            "world": "",
            "location": "",
            "kind": "",
            "birthWeight": 2.31,
            "starSign": "Gemini",
            "mothersMaidenName": "Nugent"
        }),
        new NpcHeadBase(71, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Froggy Fields",
            "kind": "",
            "birthWeight": 3.7,
            "starSign": "Libra",
            "mothersMaidenName": "Jones"
        }),
        new NpcHeadBase(72, <NpcHeadModel>{
            "world": "Smolderin' Plateau",
            "location": "Cracker Jack Lake",
            "kind": "",
            "birthWeight": 6.77,
            "starSign": "Cancer",
            "mothersMaidenName": "Leisinger"
        }),
        new NpcHeadBase(73, <NpcHeadModel>{
            "world": "Smolderin' Plateau",
            "location": "Lampar Lake",
            "kind": "",
            "birthWeight": 4.32,
            "starSign": "Virgo",
            "mothersMaidenName": "Irwin"
        }),
        new NpcHeadBase(74, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "YumYum Grotto",
            "kind": "",
            "birthWeight": 1.2,
            "starSign": "Taurus",
            "mothersMaidenName": "Clark"
        }),
        new NpcHeadBase(75, <NpcHeadModel>{
            "world": "Spirited Valley",
            "location": "Sleepy Skyline",
            "kind": "",
            "birthWeight": 6.14,
            "starSign": "Leo",
            "mothersMaidenName": "Dugelman"
        }),
        new NpcHeadBase(76, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Valley Of The Beans",
            "kind": "",
            "birthWeight": 2.29,
            "starSign": "Taurus",
            "mothersMaidenName": "Lopez"
        }),
        new NpcHeadBase(77, <NpcHeadModel>{
            "world": "Hyperion Nebula",
            "location": "The Untraveled Octopath",
            "kind": "",
            "birthWeight": 6.87,
            "starSign": "Capricorn",
            "mothersMaidenName": "Ashwoon"
        }),
        new NpcHeadBase(78, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Froggy Fields",
            "kind": "Secret",
            "birthWeight": 3.32,
            "starSign": "Aquarius",
            "mothersMaidenName": "Ramirez"
        }),
        new NpcHeadBase(79, <NpcHeadModel>{
            "world": "",
            "location": "",
            "kind": "",
            "birthWeight": 9.81,
            "starSign": "Sagittarius",
            "mothersMaidenName": "Kalleg"
        }),
        new NpcHeadBase(80, <NpcHeadModel>{
            "world": "Hyperion Nebula",
            "location": "Wurm Highway",
            "kind": "",
            "birthWeight": 1.1,
            "starSign": "Scorpio",
            "mothersMaidenName": "Mills"
        }),
        new NpcHeadBase(81, <NpcHeadModel>{
            "world": "Shimmerfin Deep",
            "location": "",
            "kind": "",
            "birthWeight": 5.15,
            "starSign": "Taurus",
            "mothersMaidenName": "Pak"
        }),
        new NpcHeadBase(82, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Blunder Hills",
            "kind": "",
            "birthWeight": 1.54,
            "starSign": "Pisces",
            "mothersMaidenName": "Garcia"
        }),
        new NpcHeadBase(83, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Faraway Piers",
            "kind": "",
            "birthWeight": 1.67,
            "starSign": "Sagittarius",
            "mothersMaidenName": "Taylor"
        }),
        new NpcHeadBase(84, <NpcHeadModel>{
            "world": "",
            "location": "Tutorial",
            "kind": "Secret",
            "birthWeight": 1.57,
            "starSign": "Taurus",
            "mothersMaidenName": "Rodriguez"
        }),
        new NpcHeadBase(85, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "Mamooooth Mountain",
            "kind": "",
            "birthWeight": 6.48,
            "starSign": "Leo",
            "mothersMaidenName": "Chambers"
        }),
        new NpcHeadBase(86, <NpcHeadModel>{
            "world": "Smolderin' Plateau",
            "location": "Naut Sake Perimeter",
            "kind": "",
            "birthWeight": 7.11,
            "starSign": "Capricorn",
            "mothersMaidenName": "Moody"
        }),
        new NpcHeadBase(87, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "The Mimic Hole",
            "kind": "",
            "birthWeight": 4.16,
            "starSign": "Aries",
            "mothersMaidenName": "Jones"
        }),
        new NpcHeadBase(88, <NpcHeadModel>{
            "world": "Shimmerfin Deep",
            "location": "",
            "kind": "",
            "birthWeight": 7.59,
            "starSign": "Leo",
            "mothersMaidenName": "Vanderpoel"
        }),
        new NpcHeadBase(89, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "The Stache Split",
            "kind": "",
            "birthWeight": 5.93,
            "starSign": "Libra",
            "mothersMaidenName": "Vanderpoel"
        }),
        new NpcHeadBase(90, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Dessert Dunes",
            "kind": "",
            "birthWeight": 5.14,
            "starSign": "Gemini",
            "mothersMaidenName": "Williams"
        }),
        new NpcHeadBase(91, <NpcHeadModel>{
            "world": "Spirited Valley",
            "location": "Spirit Village",
            "kind": "",
            "birthWeight": 1.01,
            "starSign": "Scorpio",
            "mothersMaidenName": "Sawyer"
        }),
        new NpcHeadBase(92, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "The Base Of The Bark",
            "kind": "",
            "birthWeight": 4.51,
            "starSign": "Virgo",
            "mothersMaidenName": "Gonzalez"
        }),
        new NpcHeadBase(93, <NpcHeadModel>{
            "world": "",
            "location": "",
            "kind": "",
            "birthWeight": 7.31,
            "starSign": "Virgo",
            "mothersMaidenName": "Dinkins"
        }),
        new NpcHeadBase(94, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Jungle Perimeter",
            "kind": "",
            "birthWeight": 2.73,
            "starSign": "Capricorn",
            "mothersMaidenName": "Wilson"
        }),
        new NpcHeadBase(95, <NpcHeadModel>{
            "world": "Spirited Valley",
            "location": "Above the Clouds",
            "kind": "",
            "birthWeight": 6.52,
            "starSign": "Gemini",
            "mothersMaidenName": "Soloman"
        }),
        new NpcHeadBase(96, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Rats Nest",
            "kind": "",
            "birthWeight": 1.31,
            "starSign": "Leo",
            "mothersMaidenName": "Perez"
        }),
        new NpcHeadBase(97, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Where The Branches End",
            "kind": "",
            "birthWeight": 8.82,
            "starSign": "Sagittarius",
            "mothersMaidenName": "Harris"
        }),
        new NpcHeadBase(98, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Encroaching Forest Villas",
            "kind": "",
            "birthWeight": 6.35,
            "starSign": "Scorpio",
            "mothersMaidenName": "Taylor"
        }),
        new NpcHeadBase(99, <NpcHeadModel>{
            "world": "Smolderin' Plateau",
            "location": "Miner Mole Outskirts",
            "kind": "",
            "birthWeight": 3.91,
            "starSign": "Capricorn",
            "mothersMaidenName": "Kalleg"
        }),
        new NpcHeadBase(100, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Grandfrog's Backyard",
            "kind": "",
            "birthWeight": 6.71,
            "starSign": "Sagittarius",
            "mothersMaidenName": "Soukup"
        }),
        new NpcHeadBase(101, <NpcHeadModel>{
            "world": "Shimmerfin Deep",
            "location": "",
            "kind": "",
            "birthWeight": 4.27,
            "starSign": "Pisces",
            "mothersMaidenName": "Wagle"
        }),
        new NpcHeadBase(102, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Blunder Hills",
            "kind": "",
            "birthWeight": 7.1,
            "starSign": "Taurus",
            "mothersMaidenName": "Wilson"
        }),
        new NpcHeadBase(103, <NpcHeadModel>{
            "world": "Spirited Valley",
            "location": "Bamboo Laboredge",
            "kind": "",
            "birthWeight": 2.54,
            "starSign": "Virgo",
            "mothersMaidenName": "Soukup"
        }),
        new NpcHeadBase(104, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Froggy Fields",
            "kind": "",
            "birthWeight": 5.01,
            "starSign": "Taurus",
            "mothersMaidenName": "Williams"
        }),
        new NpcHeadBase(105, <NpcHeadModel>{
            "world": "",
            "location": "",
            "kind": "",
            "birthWeight": 1.37,
            "starSign": "Taurus",
            "mothersMaidenName": "Reardon"
        }),
        new NpcHeadBase(106, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "YumYum Grotto",
            "kind": "",
            "birthWeight": 1.74,
            "starSign": "Cancer",
            "mothersMaidenName": "Ingram"
        }),
        new NpcHeadBase(107, <NpcHeadModel>{
            "world": "Shimmerfin Deep",
            "location": "Shimmerfin Grove",
            "kind": "",
            "birthWeight": 1.01,
            "starSign": "??",
            "mothersMaidenName": "??"
        }),
        new NpcHeadBase(108, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Sands of Time",
            "kind": "",
            "birthWeight": 1.69,
            "starSign": "Taurus",
            "mothersMaidenName": "Brown"
        }),
        new NpcHeadBase(109, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Salty Shores",
            "kind": "",
            "birthWeight": 8.71,
            "starSign": "Aquarius",
            "mothersMaidenName": "Gonzalez"
        }),
        new NpcHeadBase(110, <NpcHeadModel>{
            "world": "Spirited Valley",
            "location": "Edge of the Valley",
            "kind": "",
            "birthWeight": 2.81,
            "starSign": "Taurus",
            "mothersMaidenName": "Hancock"
        }),
        new NpcHeadBase(111, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Spore Meadows",
            "kind": "",
            "birthWeight": 9.32,
            "starSign": "Leo",
            "mothersMaidenName": "Thompson"
        }),
        new NpcHeadBase(112, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "Inside the Igloo",
            "kind": "",
            "birthWeight": 3.97,
            "starSign": "Virgo",
            "mothersMaidenName": "Rice"
        }),
        new NpcHeadBase(113, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "The Grandioso Canyon",
            "kind": "",
            "birthWeight": 5.3,
            "starSign": "Libra",
            "mothersMaidenName": "Johnson"
        }),
        new NpcHeadBase(114, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "Signature Slopes",
            "kind": "",
            "birthWeight": 5.03,
            "starSign": "Sagittarius",
            "mothersMaidenName": "Napier"
        }),
        new NpcHeadBase(115, <NpcHeadModel>{
            "world": "Shimmerfin Deep",
            "location": "Doodle Reef",
            "kind": "",
            "birthWeight": 6.9,
            "starSign": "Virgo",
            "mothersMaidenName": "Moore"
        })    
]
}
