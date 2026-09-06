import { NpcHeadModel } from '../model/npcHeadModel';

export class NpcHeadBase { constructor(public index: number, public data: NpcHeadModel) { } }



export const initNpcHeadRepo = () => {
    return [    
        new NpcHeadBase(0, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Bandit Bob's Hideout",
            "kind": "",
            "birthWeight": 9.91,
            "starSign": "Leo",
            "mothersMaidenName": "Ingram"
        }),
        new NpcHeadBase(1, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "Crystal Basecamp",
            "kind": "",
            "birthWeight": 6.19,
            "starSign": "Capricorn",
            "mothersMaidenName": "Hylan"
        }),
        new NpcHeadBase(2, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "Overpass of Sound",
            "kind": "",
            "birthWeight": 7.49,
            "starSign": "Scorpio",
            "mothersMaidenName": "Aikin"
        }),
        new NpcHeadBase(3, <NpcHeadModel>{
            "world": "Hyperion Nebula",
            "location": "Cocoa Tunnel",
            "kind": "",
            "birthWeight": 9.12,
            "starSign": "Pisces",
            "mothersMaidenName": "Weinstein"
        }),
        new NpcHeadBase(4, <NpcHeadModel>{
            "world": "Shimmerfin Deep",
            "location": "",
            "kind": "",
            "birthWeight": 5.01,
            "starSign": "Pisces",
            "mothersMaidenName": "Davis"
        }),
        new NpcHeadBase(5, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Blunder Hills",
            "kind": "Event",
            "birthWeight": 9.88,
            "starSign": "Aquarius",
            "mothersMaidenName": "Haworth"
        }),
        new NpcHeadBase(6, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Blunder Hills",
            "kind": "",
            "birthWeight": 3.23,
            "starSign": "Sagittarius",
            "mothersMaidenName": "Ziegler"
        }),
        new NpcHeadBase(7, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Vegetable Patch",
            "kind": "Secret",
            "birthWeight": 1.34,
            "starSign": "Aquarius",
            "mothersMaidenName": "Olson"
        }),
        new NpcHeadBase(8, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Djonnuttown",
            "kind": "Secret",
            "birthWeight": 8.09,
            "starSign": "Virgo",
            "mothersMaidenName": "Jones"
        }),
        new NpcHeadBase(9, <NpcHeadModel>{
            "world": "Hyperion Nebula",
            "location": "Jelly Cube Bridge",
            "kind": "",
            "birthWeight": 4.73,
            "starSign": "Pisces",
            "mothersMaidenName": "Keller"
        }),
        new NpcHeadBase(10, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "Frostbite Towndra",
            "kind": "",
            "birthWeight": 2.63,
            "starSign": "Virgo",
            "mothersMaidenName": "Eastman"
        }),
        new NpcHeadBase(11, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Slamabam Straightaway",
            "kind": "",
            "birthWeight": 4.92,
            "starSign": "Leo",
            "mothersMaidenName": "Johnson"
        }),
        new NpcHeadBase(12, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "The Mimic Hole",
            "kind": "",
            "birthWeight": 7.23,
            "starSign": "Cancer",
            "mothersMaidenName": "Rice"
        }),
        new NpcHeadBase(13, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "YumYum Grotto",
            "kind": "PC",
            "birthWeight": 6.18,
            "starSign": "Taurus",
            "mothersMaidenName": "Haworth"
        }),
        new NpcHeadBase(14, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Blunder Hills",
            "kind": "Event",
            "birthWeight": 1.89,
            "starSign": "Aquarius",
            "mothersMaidenName": "Severson"
        }),
        new NpcHeadBase(15, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "YumYum Grotto",
            "kind": "",
            "birthWeight": 9.42,
            "starSign": "Aries",
            "mothersMaidenName": "Zeaser"
        }),
        new NpcHeadBase(16, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "YumYum Grotto",
            "kind": "",
            "birthWeight": 1.16,
            "starSign": "Pisces",
            "mothersMaidenName": "Severson"
        }),
        new NpcHeadBase(17, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "Cryo Catacombs",
            "kind": "",
            "birthWeight": 1.85,
            "starSign": "Leo",
            "mothersMaidenName": "Reyes"
        }),
        new NpcHeadBase(18, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Hollowed Trunk",
            "kind": "",
            "birthWeight": 5.75,
            "starSign": "Leo",
            "mothersMaidenName": "Keller"
        }),
        new NpcHeadBase(19, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "YumYum Grotto",
            "kind": "",
            "birthWeight": 5.29,
            "starSign": "Aries",
            "mothersMaidenName": "Schuster"
        }),
        new NpcHeadBase(20, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Djonnuttown",
            "kind": "",
            "birthWeight": 8.88,
            "starSign": "Cancer",
            "mothersMaidenName": "Schiebel"
        }),
        new NpcHeadBase(21, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Encroaching Forest Villas",
            "kind": "",
            "birthWeight": 9.61,
            "starSign": "Capricorn",
            "mothersMaidenName": "Fietzer"
        }),
        new NpcHeadBase(22, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Blunder Hills",
            "kind": "Event",
            "birthWeight": 8.49,
            "starSign": "Scorpio",
            "mothersMaidenName": "Tapia"
        }),
        new NpcHeadBase(23, <NpcHeadModel>{
            "world": "Hyperion Nebula",
            "location": "Outskirts of Fallstar Isle",
            "kind": "",
            "birthWeight": 1.13,
            "starSign": "Aries",
            "mothersMaidenName": "Bateman"
        }),
        new NpcHeadBase(24, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Blunder Hills",
            "kind": "Event",
            "birthWeight": 1.78,
            "starSign": "Capricorn",
            "mothersMaidenName": "Pettigrew"
        }),
        new NpcHeadBase(25, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Faraway Piers",
            "kind": "",
            "birthWeight": 4.77,
            "starSign": "Taurus",
            "mothersMaidenName": "Hoffman"
        }),
        new NpcHeadBase(26, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Winding Willows",
            "kind": "",
            "birthWeight": 1.71,
            "starSign": "Leo",
            "mothersMaidenName": "Darnell"
        }),
        new NpcHeadBase(27, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Heaty Hole",
            "kind": "",
            "birthWeight": 3.3,
            "starSign": "Leo",
            "mothersMaidenName": "Dewalt"
        }),
        new NpcHeadBase(28, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Blunder Hills",
            "kind": "Event",
            "birthWeight": 3.01,
            "starSign": "Cancer",
            "mothersMaidenName": "Jagtap"
        }),
        new NpcHeadBase(29, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Tunnels Entrance",
            "kind": "",
            "birthWeight": 8.8,
            "starSign": "Aquarius",
            "mothersMaidenName": "Wagle"
        }),
        new NpcHeadBase(30, <NpcHeadModel>{
            "world": "Hyperion Nebula",
            "location": "Outer World Town",
            "kind": "",
            "birthWeight": 4.25,
            "starSign": "Leo",
            "mothersMaidenName": "Valente"
        }),
        new NpcHeadBase(31, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Shifty Sandbox",
            "kind": "",
            "birthWeight": 8.5,
            "starSign": "Cancer",
            "mothersMaidenName": "DeLorenzo"
        }),
        new NpcHeadBase(32, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Blunder Hills",
            "kind": "",
            "birthWeight": 9.6,
            "starSign": "Taurus",
            "mothersMaidenName": "Hesch"
        }),
        new NpcHeadBase(33, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Froggy Fields",
            "kind": "",
            "birthWeight": 5.02,
            "starSign": "Libra",
            "mothersMaidenName": "Irwin"
        }),
        new NpcHeadBase(34, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "Frostbite Towndra",
            "kind": "",
            "birthWeight": 1.54,
            "starSign": "Gemini",
            "mothersMaidenName": "Casal"
        }),
        new NpcHeadBase(35, <NpcHeadModel>{
            "world": "Spirited Valley",
            "location": "Picnic Bridgeways",
            "kind": "",
            "birthWeight": 5.34,
            "starSign": "Leo",
            "mothersMaidenName": "Norquist"
        }),
        new NpcHeadBase(36, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "Frostbite Towndra",
            "kind": "",
            "birthWeight": 7.44,
            "starSign": "Pisces",
            "mothersMaidenName": "Kalleg"
        }),
        new NpcHeadBase(37, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Freefall Caverns",
            "kind": "",
            "birthWeight": 1.41,
            "starSign": "Leo",
            "mothersMaidenName": "Mills"
        }),
        new NpcHeadBase(38, <NpcHeadModel>{
            "world": "Spirited Valley",
            "location": "Spirit Village",
            "kind": "",
            "birthWeight": 9.92,
            "starSign": "Cancer",
            "mothersMaidenName": "Sonderling"
        }),
        new NpcHeadBase(39, <NpcHeadModel>{
            "world": "Smolderin' Plateau",
            "location": "Magma Rivertown",
            "kind": "",
            "birthWeight": 6.97,
            "starSign": "Taurus",
            "mothersMaidenName": "Ostrander"
        }),
        new NpcHeadBase(40, <NpcHeadModel>{
            "world": "Spirited Valley",
            "location": "Troll Broodnest",
            "kind": "",
            "birthWeight": 3.32,
            "starSign": "Aquarius",
            "mothersMaidenName": "DeLorenzo"
        }),
        new NpcHeadBase(41, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "Snowfield Outskirts",
            "kind": "",
            "birthWeight": 6.38,
            "starSign": "Virgo",
            "mothersMaidenName": "Kassing"
        }),
        new NpcHeadBase(42, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Up Up Down Down",
            "kind": "",
            "birthWeight": 4.9,
            "starSign": "Cancer",
            "mothersMaidenName": "Ferro"
        }),
        new NpcHeadBase(43, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "Trappers Folly",
            "kind": "",
            "birthWeight": 5.88,
            "starSign": "Capricorn",
            "mothersMaidenName": "Frick"
        }),
        new NpcHeadBase(44, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Blunder Hills",
            "kind": "Event",
            "birthWeight": 6.3,
            "starSign": "Scorpio",
            "mothersMaidenName": "Caswell"
        }),
        new NpcHeadBase(45, <NpcHeadModel>{
            "world": "Spirited Valley",
            "location": "",
            "kind": "",
            "birthWeight": 2.04,
            "starSign": "Cancer",
            "mothersMaidenName": "Lewis"
        }),
        new NpcHeadBase(46, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Secret",
            "kind": "Secret",
            "birthWeight": 1.56,
            "starSign": "Cancer",
            "mothersMaidenName": "Weiss"
        }),
        new NpcHeadBase(47, <NpcHeadModel>{
            "world": "Hyperion Nebula",
            "location": "Flamboyant Bayou",
            "kind": "",
            "birthWeight": 4.26,
            "starSign": "Libra",
            "mothersMaidenName": "Caswell"
        }),
        new NpcHeadBase(48, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Blunder Hills",
            "kind": "",
            "birthWeight": 8.75,
            "starSign": "Aquarius",
            "mothersMaidenName": "Jones"
        }),
        new NpcHeadBase(49, <NpcHeadModel>{
            "world": "Smolderin' Plateau",
            "location": "Magma Rivertown",
            "kind": "",
            "birthWeight": 5.48,
            "starSign": "Capricorn",
            "mothersMaidenName": "Johnson"
        }),
        new NpcHeadBase(50, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Freefall Caverns",
            "kind": "",
            "birthWeight": 5.76,
            "starSign": "Taurus",
            "mothersMaidenName": "Lewis"
        }),
        new NpcHeadBase(51, <NpcHeadModel>{
            "world": "Hyperion Nebula",
            "location": "Outer World Town",
            "kind": "",
            "birthWeight": 7.44,
            "starSign": "Taurus",
            "mothersMaidenName": "Ziegler"
        }),
        new NpcHeadBase(52, <NpcHeadModel>{
            "world": "Hyperion Nebula",
            "location": "Outer World Town",
            "kind": "Secret",
            "birthWeight": 5.5,
            "starSign": "Aries",
            "mothersMaidenName": "Schwager"
        }),
        new NpcHeadBase(53, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Encroaching Forest Villas, YumYum Grotto",
            "kind": "",
            "birthWeight": 8.54,
            "starSign": "Gemini",
            "mothersMaidenName": "Bauer"
        }),
        new NpcHeadBase(54, <NpcHeadModel>{
            "world": "Hyperion Nebula",
            "location": "Donut Drive-In",
            "kind": "",
            "birthWeight": 5.1,
            "starSign": "Virgo",
            "mothersMaidenName": "Darnell"
        }),
        new NpcHeadBase(55, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Deepwater Docks",
            "kind": "",
            "birthWeight": 4.37,
            "starSign": "Pisces",
            "mothersMaidenName": "Davis"
        }),
        new NpcHeadBase(56, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Tucked Away",
            "kind": "",
            "birthWeight": 7.37,
            "starSign": "Leo",
            "mothersMaidenName": "Stahl"
        }),
        new NpcHeadBase(57, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Froggy Fields",
            "kind": "",
            "birthWeight": 6.5,
            "starSign": "Aries",
            "mothersMaidenName": "Resnick"
        }),
        new NpcHeadBase(58, <NpcHeadModel>{
            "world": "Smolderin' Plateau",
            "location": "Cracker Jack Lake",
            "kind": "",
            "birthWeight": 8.1,
            "starSign": "Leo",
            "mothersMaidenName": "Ventotla"
        }),
        new NpcHeadBase(59, <NpcHeadModel>{
            "world": "Smolderin' Plateau",
            "location": "Lampar Lake",
            "kind": "",
            "birthWeight": 4.59,
            "starSign": "Libra",
            "mothersMaidenName": "Ashwoon"
        }),
        new NpcHeadBase(60, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "YumYum Grotto",
            "kind": "",
            "birthWeight": 8.58,
            "starSign": "Capricorn",
            "mothersMaidenName": "Ory"
        }),
        new NpcHeadBase(61, <NpcHeadModel>{
            "world": "Spirited Valley",
            "location": "Sleepy Skyline",
            "kind": "",
            "birthWeight": 5.96,
            "starSign": "Cancer",
            "mothersMaidenName": "Vader"
        }),
        new NpcHeadBase(62, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Valley Of The Beans",
            "kind": "",
            "birthWeight": 1.41,
            "starSign": "Pisces",
            "mothersMaidenName": "Woo"
        }),
        new NpcHeadBase(63, <NpcHeadModel>{
            "world": "Hyperion Nebula",
            "location": "The Untraveled Octopath",
            "kind": "",
            "birthWeight": 2.63,
            "starSign": "Scorpio",
            "mothersMaidenName": "Tandy"
        }),
        new NpcHeadBase(64, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Froggy Fields",
            "kind": "Secret",
            "birthWeight": 7.25,
            "starSign": "Taurus",
            "mothersMaidenName": "Cannon"
        }),
        new NpcHeadBase(65, <NpcHeadModel>{
            "world": "Hyperion Nebula",
            "location": "Wurm Highway",
            "kind": "",
            "birthWeight": 9.73,
            "starSign": "Virgo",
            "mothersMaidenName": "Ventotla"
        }),
        new NpcHeadBase(66, <NpcHeadModel>{
            "world": "Shimmerfin Deep",
            "location": "",
            "kind": "",
            "birthWeight": 5.05,
            "starSign": "Gemini",
            "mothersMaidenName": "Davidson"
        }),
        new NpcHeadBase(67, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Blunder Hills",
            "kind": "",
            "birthWeight": 7.05,
            "starSign": "Libra",
            "mothersMaidenName": "Rice"
        }),
        new NpcHeadBase(68, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Faraway Piers",
            "kind": "",
            "birthWeight": 6.85,
            "starSign": "Capricorn",
            "mothersMaidenName": "Kassing"
        }),
        new NpcHeadBase(69, <NpcHeadModel>{
            "world": "",
            "location": "Tutorial",
            "kind": "Secret",
            "birthWeight": 9.93,
            "starSign": "Libra",
            "mothersMaidenName": "Sweeney"
        }),
        new NpcHeadBase(70, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "Mamooooth Mountain",
            "kind": "",
            "birthWeight": 2.45,
            "starSign": "Aquarius",
            "mothersMaidenName": "Caswell"
        }),
        new NpcHeadBase(71, <NpcHeadModel>{
            "world": "Smolderin' Plateau",
            "location": "Naut Sake Perimeter",
            "kind": "",
            "birthWeight": 4.76,
            "starSign": "Aries",
            "mothersMaidenName": "Leisinger"
        }),
        new NpcHeadBase(72, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "The Mimic Hole",
            "kind": "",
            "birthWeight": 3.78,
            "starSign": "Virgo",
            "mothersMaidenName": "Severson"
        }),
        new NpcHeadBase(73, <NpcHeadModel>{
            "world": "Shimmerfin Deep",
            "location": "",
            "kind": "",
            "birthWeight": 1.09,
            "starSign": "Taurus",
            "mothersMaidenName": "Dugelman"
        }),
        new NpcHeadBase(74, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "The Stache Split",
            "kind": "",
            "birthWeight": 5.93,
            "starSign": "Capricorn",
            "mothersMaidenName": "Linde"
        }),
        new NpcHeadBase(75, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Dessert Dunes",
            "kind": "",
            "birthWeight": 4.57,
            "starSign": "Scorpio",
            "mothersMaidenName": "Jurgenson"
        }),
        new NpcHeadBase(76, <NpcHeadModel>{
            "world": "Spirited Valley",
            "location": "Spirit Village",
            "kind": "",
            "birthWeight": 6.86,
            "starSign": "Virgo",
            "mothersMaidenName": "Nuttle"
        }),
        new NpcHeadBase(77, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "The Base Of The Bark",
            "kind": "",
            "birthWeight": 4.37,
            "starSign": "Pisces",
            "mothersMaidenName": "Rogers"
        }),
        new NpcHeadBase(78, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Jungle Perimeter",
            "kind": "",
            "birthWeight": 1.8,
            "starSign": "Gemini",
            "mothersMaidenName": "Moore"
        }),
        new NpcHeadBase(79, <NpcHeadModel>{
            "world": "Spirited Valley",
            "location": "Above the Clouds",
            "kind": "",
            "birthWeight": 7.48,
            "starSign": "Leo",
            "mothersMaidenName": "Anderson"
        }),
        new NpcHeadBase(80, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Rats Nest",
            "kind": "",
            "birthWeight": 6.67,
            "starSign": "Cancer",
            "mothersMaidenName": "Linde"
        }),
        new NpcHeadBase(81, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Where The Branches End",
            "kind": "",
            "birthWeight": 6.72,
            "starSign": "Libra",
            "mothersMaidenName": "Woo"
        }),
        new NpcHeadBase(82, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Encroaching Forest Villas",
            "kind": "",
            "birthWeight": 9.8,
            "starSign": "Sagittarius",
            "mothersMaidenName": "Johnsen"
        }),
        new NpcHeadBase(83, <NpcHeadModel>{
            "world": "Smolderin' Plateau",
            "location": "Miner Mole Outskirts",
            "kind": "",
            "birthWeight": 9.78,
            "starSign": "Cancer",
            "mothersMaidenName": "Zeller"
        }),
        new NpcHeadBase(84, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Grandfrog's Backyard",
            "kind": "",
            "birthWeight": 3.56,
            "starSign": "Leo",
            "mothersMaidenName": "Ziegler"
        }),
        new NpcHeadBase(85, <NpcHeadModel>{
            "world": "Shimmerfin Deep",
            "location": "",
            "kind": "",
            "birthWeight": 9.49,
            "starSign": "Aries",
            "mothersMaidenName": "McCormack"
        }),
        new NpcHeadBase(86, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Blunder Hills",
            "kind": "",
            "birthWeight": 4.82,
            "starSign": "Taurus",
            "mothersMaidenName": "Christensen"
        }),
        new NpcHeadBase(87, <NpcHeadModel>{
            "world": "Spirited Valley",
            "location": "Bamboo Laboredge",
            "kind": "",
            "birthWeight": 6.27,
            "starSign": "Aquarius",
            "mothersMaidenName": "Hoffman"
        }),
        new NpcHeadBase(88, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Froggy Fields",
            "kind": "",
            "birthWeight": 6.14,
            "starSign": "Gemini",
            "mothersMaidenName": "Hylan"
        }),
        new NpcHeadBase(89, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "YumYum Grotto",
            "kind": "",
            "birthWeight": 1.43,
            "starSign": "Capricorn",
            "mothersMaidenName": "Fletcher"
        }),
        new NpcHeadBase(90, <NpcHeadModel>{
            "world": "Shimmerfin Deep",
            "location": "",
            "kind": "",
            "birthWeight": 5.04,
            "starSign": "Taurus",
            "mothersMaidenName": "Ortiz"
        }),
        new NpcHeadBase(91, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Sands of Time",
            "kind": "",
            "birthWeight": 2.16,
            "starSign": "Aquarius",
            "mothersMaidenName": "Sweeney"
        }),
        new NpcHeadBase(92, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "Salty Shores",
            "kind": "",
            "birthWeight": 4.89,
            "starSign": "Taurus",
            "mothersMaidenName": "Moore"
        }),
        new NpcHeadBase(93, <NpcHeadModel>{
            "world": "Spirited Valley",
            "location": "Edge of the Valley",
            "kind": "",
            "birthWeight": 6.44,
            "starSign": "Taurus",
            "mothersMaidenName": "Miller"
        }),
        new NpcHeadBase(94, <NpcHeadModel>{
            "world": "Blunder Hills",
            "location": "Spore Meadows",
            "kind": "",
            "birthWeight": 4.59,
            "starSign": "Pisces",
            "mothersMaidenName": "Sweeney"
        }),
        new NpcHeadBase(95, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "Inside the Igloo",
            "kind": "",
            "birthWeight": 3.35,
            "starSign": "Cancer",
            "mothersMaidenName": "Tandy"
        }),
        new NpcHeadBase(96, <NpcHeadModel>{
            "world": "Yum-Yum Desert",
            "location": "The Grandioso Canyon",
            "kind": "",
            "birthWeight": 4.33,
            "starSign": "Cancer",
            "mothersMaidenName": "Doran"
        }),
        new NpcHeadBase(97, <NpcHeadModel>{
            "world": "Frostbite Tundra",
            "location": "Signature Slopes",
            "kind": "",
            "birthWeight": 4.32,
            "starSign": "Taurus",
            "mothersMaidenName": "Sagar"
        }),
        new NpcHeadBase(98, <NpcHeadModel>{
            "world": "Shimmerfin Deep",
            "location": "",
            "kind": "",
            "birthWeight": 9.12,
            "starSign": "Gemini",
            "mothersMaidenName": "Darnell"
        })    
]
}
