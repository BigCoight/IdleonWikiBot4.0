import { SceneMonsterModel } from '../model/sceneMonsterModel';

export class SceneMonsterBase { constructor(public index: number, public data: SceneMonsterModel) { } }



export const initSceneMonsterRepo = () => {
    return [    
        new SceneMonsterBase(0, <SceneMonsterModel>{
            "map": 1,
            "monster": "mushG",
            "how": "scene"
        }),
        new SceneMonsterBase(1, <SceneMonsterModel>{
            "map": 1,
            "monster": "OakTree",
            "how": "scene"
        }),
        new SceneMonsterBase(2, <SceneMonsterModel>{
            "map": 6,
            "monster": "Copper",
            "how": "scene"
        }),
        new SceneMonsterBase(3, <SceneMonsterModel>{
            "map": 7,
            "monster": "Gold",
            "how": "scene"
        }),
        new SceneMonsterBase(4, <SceneMonsterModel>{
            "map": 7,
            "monster": "Iron",
            "how": "scene"
        }),
        new SceneMonsterBase(5, <SceneMonsterModel>{
            "map": 8,
            "monster": "poopSmall",
            "how": "scene"
        }),
        new SceneMonsterBase(6, <SceneMonsterModel>{
            "map": 8,
            "monster": "ToiletTree",
            "how": "scene"
        }),
        new SceneMonsterBase(7, <SceneMonsterModel>{
            "map": 9,
            "monster": "poopSmall",
            "how": "scene"
        }),
        new SceneMonsterBase(8, <SceneMonsterModel>{
            "map": 9,
            "monster": "poopBig",
            "how": "scene"
        }),
        new SceneMonsterBase(9, <SceneMonsterModel>{
            "map": 10,
            "monster": "Plat",
            "how": "scene"
        }),
        new SceneMonsterBase(10, <SceneMonsterModel>{
            "map": 10,
            "monster": "Dementia",
            "how": "scene"
        }),
        new SceneMonsterBase(11, <SceneMonsterModel>{
            "map": 11,
            "monster": "Void",
            "how": "scene"
        }),
        new SceneMonsterBase(12, <SceneMonsterModel>{
            "map": 11,
            "monster": "Lustre",
            "how": "scene"
        }),
        new SceneMonsterBase(13, <SceneMonsterModel>{
            "map": 12,
            "monster": "Starfire",
            "how": "scene"
        }),
        new SceneMonsterBase(14, <SceneMonsterModel>{
            "map": 12,
            "monster": "Dreadlo",
            "how": "scene"
        }),
        new SceneMonsterBase(15, <SceneMonsterModel>{
            "map": 13,
            "monster": "branch",
            "how": "scene"
        }),
        new SceneMonsterBase(16, <SceneMonsterModel>{
            "map": 2,
            "monster": "frogG",
            "how": "scene"
        }),
        new SceneMonsterBase(17, <SceneMonsterModel>{
            "map": 14,
            "monster": "beanG",
            "how": "scene"
        }),
        new SceneMonsterBase(18, <SceneMonsterModel>{
            "map": 14,
            "monster": "BirchTree",
            "how": "scene"
        }),
        new SceneMonsterBase(19, <SceneMonsterModel>{
            "map": 15,
            "monster": "ratB",
            "how": "scene"
        }),
        new SceneMonsterBase(20, <SceneMonsterModel>{
            "map": 16,
            "monster": "slimeG",
            "how": "scene"
        }),
        new SceneMonsterBase(21, <SceneMonsterModel>{
            "map": 16,
            "monster": "slimeB",
            "how": "scene"
        }),
        new SceneMonsterBase(22, <SceneMonsterModel>{
            "map": 17,
            "monster": "babayaga",
            "how": "scene"
        }),
        new SceneMonsterBase(23, <SceneMonsterModel>{
            "map": 17,
            "monster": "mushR",
            "how": "scene"
        }),
        new SceneMonsterBase(24, <SceneMonsterModel>{
            "map": 18,
            "monster": "acorn",
            "how": "scene"
        }),
        new SceneMonsterBase(25, <SceneMonsterModel>{
            "map": 18,
            "monster": "StumpTree",
            "how": "scene"
        }),
        new SceneMonsterBase(26, <SceneMonsterModel>{
            "map": 20,
            "monster": "mushPtutorial",
            "how": "scene"
        }),
        new SceneMonsterBase(27, <SceneMonsterModel>{
            "map": 21,
            "monster": "demonPtutorial",
            "how": "scene"
        }),
        new SceneMonsterBase(28, <SceneMonsterModel>{
            "map": 21,
            "monster": "Starlight",
            "how": "scene"
        }),
        new SceneMonsterBase(29, <SceneMonsterModel>{
            "map": 21,
            "monster": "AlienTreetutorial",
            "how": "scene"
        }),
        new SceneMonsterBase(30, <SceneMonsterModel>{
            "map": 22,
            "monster": "behemoth",
            "how": "scene"
        }),
        new SceneMonsterBase(31, <SceneMonsterModel>{
            "map": 23,
            "monster": "thermostat",
            "how": "scene"
        }),
        new SceneMonsterBase(32, <SceneMonsterModel>{
            "map": 23,
            "monster": "potato",
            "how": "scene"
        }),
        new SceneMonsterBase(33, <SceneMonsterModel>{
            "map": 19,
            "monster": "snakeG",
            "how": "scene"
        }),
        new SceneMonsterBase(34, <SceneMonsterModel>{
            "map": 24,
            "monster": "carrotO",
            "how": "scene"
        }),
        new SceneMonsterBase(35, <SceneMonsterModel>{
            "map": 24,
            "monster": "JungleTree",
            "how": "scene"
        }),
        new SceneMonsterBase(36, <SceneMonsterModel>{
            "map": 24,
            "monster": "jarSand",
            "how": "scene"
        }),
        new SceneMonsterBase(37, <SceneMonsterModel>{
            "map": 26,
            "monster": "goblinG",
            "how": "scene"
        }),
        new SceneMonsterBase(38, <SceneMonsterModel>{
            "map": 27,
            "monster": "plank",
            "how": "scene"
        }),
        new SceneMonsterBase(39, <SceneMonsterModel>{
            "map": 28,
            "monster": "frogBIG",
            "how": "scene"
        }),
        new SceneMonsterBase(40, <SceneMonsterModel>{
            "map": 28,
            "monster": "goblinG",
            "how": "scene"
        }),
        new SceneMonsterBase(41, <SceneMonsterModel>{
            "map": 28,
            "monster": "ForestTree",
            "how": "scene"
        }),
        new SceneMonsterBase(42, <SceneMonsterModel>{
            "map": 29,
            "monster": "BossPart",
            "how": "scene"
        }),
        new SceneMonsterBase(43, <SceneMonsterModel>{
            "map": 51,
            "monster": "jarSand",
            "how": "scene"
        }),
        new SceneMonsterBase(44, <SceneMonsterModel>{
            "map": 51,
            "monster": "BugNest1",
            "how": "scene"
        }),
        new SceneMonsterBase(45, <SceneMonsterModel>{
            "map": 52,
            "monster": "mimicA",
            "how": "scene"
        }),
        new SceneMonsterBase(46, <SceneMonsterModel>{
            "map": 53,
            "monster": "crabcake",
            "how": "scene"
        }),
        new SceneMonsterBase(47, <SceneMonsterModel>{
            "map": 53,
            "monster": "PalmTree",
            "how": "scene"
        }),
        new SceneMonsterBase(48, <SceneMonsterModel>{
            "map": 54,
            "monster": "FishSmall",
            "how": "scene"
        }),
        new SceneMonsterBase(49, <SceneMonsterModel>{
            "map": 55,
            "monster": "FishSmall",
            "how": "scene"
        }),
        new SceneMonsterBase(50, <SceneMonsterModel>{
            "map": 57,
            "monster": "coconut",
            "how": "scene"
        }),
        new SceneMonsterBase(51, <SceneMonsterModel>{
            "map": 58,
            "monster": "sandcastle",
            "how": "scene"
        }),
        new SceneMonsterBase(52, <SceneMonsterModel>{
            "map": 59,
            "monster": "pincermin",
            "how": "scene"
        }),
        new SceneMonsterBase(53, <SceneMonsterModel>{
            "map": 59,
            "monster": "BugNest3",
            "how": "scene"
        }),
        new SceneMonsterBase(54, <SceneMonsterModel>{
            "map": 60,
            "monster": "potato",
            "how": "scene"
        }),
        new SceneMonsterBase(55, <SceneMonsterModel>{
            "map": 62,
            "monster": "steak",
            "how": "scene"
        }),
        new SceneMonsterBase(56, <SceneMonsterModel>{
            "map": 64,
            "monster": "sandgiant",
            "how": "scene"
        }),
        new SceneMonsterBase(57, <SceneMonsterModel>{
            "map": 63,
            "monster": "moonman",
            "how": "scene"
        }),
        new SceneMonsterBase(58, <SceneMonsterModel>{
            "map": 63,
            "monster": "BugNest4",
            "how": "scene"
        }),
        new SceneMonsterBase(59, <SceneMonsterModel>{
            "map": 65,
            "monster": "snailZ",
            "how": "scene"
        }),
        new SceneMonsterBase(60, <SceneMonsterModel>{
            "map": 67,
            "monster": "mimicA",
            "how": "scene"
        }),
        new SceneMonsterBase(61, <SceneMonsterModel>{
            "map": 67,
            "monster": "BugNest2",
            "how": "scene"
        }),
        new SceneMonsterBase(62, <SceneMonsterModel>{
            "map": 66,
            "monster": "EfauntArm",
            "how": "scene"
        }),
        new SceneMonsterBase(63, <SceneMonsterModel>{
            "map": 66,
            "monster": "BossPart",
            "how": "scene"
        }),
        new SceneMonsterBase(64, <SceneMonsterModel>{
            "map": 38,
            "monster": "poopD",
            "how": "scene"
        }),
        new SceneMonsterBase(65, <SceneMonsterModel>{
            "map": 69,
            "monster": "babaMummy",
            "how": "scene"
        }),
        new SceneMonsterBase(66, <SceneMonsterModel>{
            "map": 69,
            "monster": "mushG",
            "how": "scene"
        }),
        new SceneMonsterBase(67, <SceneMonsterModel>{
            "map": 31,
            "monster": "mushW",
            "how": "scene"
        }),
        new SceneMonsterBase(68, <SceneMonsterModel>{
            "map": 101,
            "monster": "sheep",
            "how": "scene"
        }),
        new SceneMonsterBase(69, <SceneMonsterModel>{
            "map": 101,
            "monster": "SaharanFoal",
            "how": "scene"
        }),
        new SceneMonsterBase(70, <SceneMonsterModel>{
            "map": 103,
            "monster": "flake",
            "how": "scene"
        }),
        new SceneMonsterBase(71, <SceneMonsterModel>{
            "map": 104,
            "monster": "stache",
            "how": "scene"
        }),
        new SceneMonsterBase(72, <SceneMonsterModel>{
            "map": 105,
            "monster": "bloque",
            "how": "scene"
        }),
        new SceneMonsterBase(73, <SceneMonsterModel>{
            "map": 106,
            "monster": "mamoth",
            "how": "scene"
        }),
        new SceneMonsterBase(74, <SceneMonsterModel>{
            "map": 106,
            "monster": "BugNest5",
            "how": "scene"
        }),
        new SceneMonsterBase(75, <SceneMonsterModel>{
            "map": 107,
            "monster": "snowball",
            "how": "scene"
        }),
        new SceneMonsterBase(76, <SceneMonsterModel>{
            "map": 108,
            "monster": "penguin",
            "how": "scene"
        }),
        new SceneMonsterBase(77, <SceneMonsterModel>{
            "map": 109,
            "monster": "thermostat",
            "how": "scene"
        }),
        new SceneMonsterBase(78, <SceneMonsterModel>{
            "map": 110,
            "monster": "glass",
            "how": "scene"
        }),
        new SceneMonsterBase(79, <SceneMonsterModel>{
            "map": 110,
            "monster": "Tree7",
            "how": "scene"
        }),
        new SceneMonsterBase(80, <SceneMonsterModel>{
            "map": 111,
            "monster": "snakeB",
            "how": "scene"
        }),
        new SceneMonsterBase(81, <SceneMonsterModel>{
            "map": 112,
            "monster": "speaker",
            "how": "scene"
        }),
        new SceneMonsterBase(82, <SceneMonsterModel>{
            "map": 112,
            "monster": "BugNest6",
            "how": "scene"
        }),
        new SceneMonsterBase(83, <SceneMonsterModel>{
            "map": 113,
            "monster": "eye",
            "how": "scene"
        }),
        new SceneMonsterBase(84, <SceneMonsterModel>{
            "map": 116,
            "monster": "ram",
            "how": "scene"
        }),
        new SceneMonsterBase(85, <SceneMonsterModel>{
            "map": 30,
            "monster": "acorn",
            "how": "scene"
        }),
        new SceneMonsterBase(86, <SceneMonsterModel>{
            "map": 117,
            "monster": "skele2",
            "how": "scene"
        }),
        new SceneMonsterBase(87, <SceneMonsterModel>{
            "map": 39,
            "monster": "frogG",
            "how": "scene"
        }),
        new SceneMonsterBase(88, <SceneMonsterModel>{
            "map": 39,
            "monster": "Critter1",
            "how": "scene"
        }),
        new SceneMonsterBase(89, <SceneMonsterModel>{
            "map": 40,
            "monster": "frogNest",
            "how": "scene"
        }),
        new SceneMonsterBase(90, <SceneMonsterModel>{
            "map": 40,
            "monster": "JungleTree",
            "how": "scene"
        }),
        new SceneMonsterBase(91, <SceneMonsterModel>{
            "map": 70,
            "monster": "mimicA",
            "how": "scene"
        }),
        new SceneMonsterBase(92, <SceneMonsterModel>{
            "map": 70,
            "monster": "Critter3",
            "how": "scene"
        }),
        new SceneMonsterBase(93, <SceneMonsterModel>{
            "map": 71,
            "monster": "rockS",
            "how": "scene"
        }),
        new SceneMonsterBase(94, <SceneMonsterModel>{
            "map": 114,
            "monster": "BossPart",
            "how": "scene"
        }),
        new SceneMonsterBase(95, <SceneMonsterModel>{
            "map": 119,
            "monster": "Tree7",
            "how": "scene"
        }),
        new SceneMonsterBase(96, <SceneMonsterModel>{
            "map": 119,
            "monster": "Plat",
            "how": "scene"
        }),
        new SceneMonsterBase(97, <SceneMonsterModel>{
            "map": 119,
            "monster": "FishSmall",
            "how": "scene"
        }),
        new SceneMonsterBase(98, <SceneMonsterModel>{
            "map": 118,
            "monster": "sheep",
            "how": "scene"
        }),
        new SceneMonsterBase(99, <SceneMonsterModel>{
            "map": 118,
            "monster": "Critter6",
            "how": "scene"
        }),
        new SceneMonsterBase(100, <SceneMonsterModel>{
            "map": 151,
            "monster": "mushP",
            "how": "scene"
        }),
        new SceneMonsterBase(101, <SceneMonsterModel>{
            "map": 152,
            "monster": "w4a2",
            "how": "scene"
        }),
        new SceneMonsterBase(102, <SceneMonsterModel>{
            "map": 153,
            "monster": "w4a3",
            "how": "scene"
        }),
        new SceneMonsterBase(103, <SceneMonsterModel>{
            "map": 154,
            "monster": "demonP",
            "how": "scene"
        }),
        new SceneMonsterBase(104, <SceneMonsterModel>{
            "map": 154,
            "monster": "AlienTree",
            "how": "scene"
        }),
        new SceneMonsterBase(105, <SceneMonsterModel>{
            "map": 155,
            "monster": "w4b2",
            "how": "scene"
        }),
        new SceneMonsterBase(106, <SceneMonsterModel>{
            "map": 156,
            "monster": "w4b1",
            "how": "scene"
        }),
        new SceneMonsterBase(107, <SceneMonsterModel>{
            "map": 157,
            "monster": "w4b3",
            "how": "scene"
        }),
        new SceneMonsterBase(108, <SceneMonsterModel>{
            "map": 157,
            "monster": "BugNest7",
            "how": "scene"
        }),
        new SceneMonsterBase(109, <SceneMonsterModel>{
            "map": 158,
            "monster": "Critter10",
            "how": "scene"
        }),
        new SceneMonsterBase(110, <SceneMonsterModel>{
            "map": 158,
            "monster": "w4b4",
            "how": "scene"
        }),
        new SceneMonsterBase(111, <SceneMonsterModel>{
            "map": 159,
            "monster": "w4b5",
            "how": "scene"
        }),
        new SceneMonsterBase(112, <SceneMonsterModel>{
            "map": 159,
            "monster": "Tree8",
            "how": "scene"
        }),
        new SceneMonsterBase(113, <SceneMonsterModel>{
            "map": 160,
            "monster": "w4c1",
            "how": "scene"
        }),
        new SceneMonsterBase(114, <SceneMonsterModel>{
            "map": 160,
            "monster": "BugNest8",
            "how": "scene"
        }),
        new SceneMonsterBase(115, <SceneMonsterModel>{
            "map": 161,
            "monster": "w4c2",
            "how": "scene"
        }),
        new SceneMonsterBase(116, <SceneMonsterModel>{
            "map": 162,
            "monster": "w4c3",
            "how": "scene"
        }),
        new SceneMonsterBase(117, <SceneMonsterModel>{
            "map": 163,
            "monster": "w4c4",
            "how": "scene"
        }),
        new SceneMonsterBase(118, <SceneMonsterModel>{
            "map": 61,
            "monster": "FishMed",
            "how": "scene"
        }),
        new SceneMonsterBase(119, <SceneMonsterModel>{
            "map": 165,
            "monster": "mushG",
            "how": "scene"
        }),
        new SceneMonsterBase(120, <SceneMonsterModel>{
            "map": 165,
            "monster": "crabcake",
            "how": "scene"
        }),
        new SceneMonsterBase(121, <SceneMonsterModel>{
            "map": 165,
            "monster": "BossPart",
            "how": "scene"
        }),
        new SceneMonsterBase(122, <SceneMonsterModel>{
            "map": 201,
            "monster": "w5a1",
            "how": "scene"
        }),
        new SceneMonsterBase(123, <SceneMonsterModel>{
            "map": 202,
            "monster": "w5a2",
            "how": "scene"
        }),
        new SceneMonsterBase(124, <SceneMonsterModel>{
            "map": 203,
            "monster": "mini5a",
            "how": "scene"
        }),
        new SceneMonsterBase(125, <SceneMonsterModel>{
            "map": 203,
            "monster": "w5a3",
            "how": "scene"
        }),
        new SceneMonsterBase(126, <SceneMonsterModel>{
            "map": 203,
            "monster": "Tree9",
            "how": "scene"
        }),
        new SceneMonsterBase(127, <SceneMonsterModel>{
            "map": 204,
            "monster": "w5a4",
            "how": "scene"
        }),
        new SceneMonsterBase(128, <SceneMonsterModel>{
            "map": 205,
            "monster": "w5a5",
            "how": "scene"
        }),
        new SceneMonsterBase(129, <SceneMonsterModel>{
            "map": 205,
            "monster": "BugNest9",
            "how": "scene"
        }),
        new SceneMonsterBase(130, <SceneMonsterModel>{
            "map": 206,
            "monster": "w5b1",
            "how": "scene"
        }),
        new SceneMonsterBase(131, <SceneMonsterModel>{
            "map": 206,
            "monster": "Tree10",
            "how": "scene"
        }),
        new SceneMonsterBase(132, <SceneMonsterModel>{
            "map": 207,
            "monster": "w5b2",
            "how": "scene"
        }),
        new SceneMonsterBase(133, <SceneMonsterModel>{
            "map": 207,
            "monster": "BugNest10",
            "how": "scene"
        }),
        new SceneMonsterBase(134, <SceneMonsterModel>{
            "map": 208,
            "monster": "w5b3",
            "how": "scene"
        }),
        new SceneMonsterBase(135, <SceneMonsterModel>{
            "map": 208,
            "monster": "Tree8",
            "how": "scene"
        }),
        new SceneMonsterBase(136, <SceneMonsterModel>{
            "map": 209,
            "monster": "w5b4",
            "how": "scene"
        }),
        new SceneMonsterBase(137, <SceneMonsterModel>{
            "map": 210,
            "monster": "w5b5",
            "how": "scene"
        }),
        new SceneMonsterBase(138, <SceneMonsterModel>{
            "map": 211,
            "monster": "w5b6",
            "how": "scene"
        }),
        new SceneMonsterBase(139, <SceneMonsterModel>{
            "map": 212,
            "monster": "w5c1",
            "how": "scene"
        }),
        new SceneMonsterBase(140, <SceneMonsterModel>{
            "map": 213,
            "monster": "w5c2",
            "how": "scene"
        }),
        new SceneMonsterBase(141, <SceneMonsterModel>{
            "map": 214,
            "monster": "w5b6",
            "how": "scene"
        }),
        new SceneMonsterBase(142, <SceneMonsterModel>{
            "map": 214,
            "monster": "BossPart",
            "how": "scene"
        }),
        new SceneMonsterBase(143, <SceneMonsterModel>{
            "map": 72,
            "monster": "FishBig",
            "how": "scene"
        }),
        new SceneMonsterBase(144, <SceneMonsterModel>{
            "map": 72,
            "monster": "FishMed",
            "how": "scene"
        }),
        new SceneMonsterBase(145, <SceneMonsterModel>{
            "map": 120,
            "monster": "ram",
            "how": "scene"
        }),
        new SceneMonsterBase(146, <SceneMonsterModel>{
            "map": 120,
            "monster": "Marble",
            "how": "scene"
        }),
        new SceneMonsterBase(147, <SceneMonsterModel>{
            "map": 120,
            "monster": "Tree11",
            "how": "scene"
        }),
        new SceneMonsterBase(148, <SceneMonsterModel>{
            "map": 120,
            "monster": "FishSmall",
            "how": "scene"
        }),
        new SceneMonsterBase(149, <SceneMonsterModel>{
            "map": 120,
            "monster": "Bug11",
            "how": "scene"
        }),
        new SceneMonsterBase(150, <SceneMonsterModel>{
            "map": 120,
            "monster": "Critter6",
            "how": "scene"
        }),
        new SceneMonsterBase(151, <SceneMonsterModel>{
            "map": 251,
            "monster": "w6a1",
            "how": "scene"
        }),
        new SceneMonsterBase(152, <SceneMonsterModel>{
            "map": 252,
            "monster": "w6a2",
            "how": "scene"
        }),
        new SceneMonsterBase(153, <SceneMonsterModel>{
            "map": 253,
            "monster": "w6a3",
            "how": "scene"
        }),
        new SceneMonsterBase(154, <SceneMonsterModel>{
            "map": 253,
            "monster": "Tree12",
            "how": "scene"
        }),
        new SceneMonsterBase(155, <SceneMonsterModel>{
            "map": 254,
            "monster": "w6a4",
            "how": "scene"
        }),
        new SceneMonsterBase(156, <SceneMonsterModel>{
            "map": 254,
            "monster": "Bug12",
            "how": "scene"
        }),
        new SceneMonsterBase(157, <SceneMonsterModel>{
            "map": 255,
            "monster": "w6a5",
            "how": "scene"
        }),
        new SceneMonsterBase(158, <SceneMonsterModel>{
            "map": 256,
            "monster": "w6b1",
            "how": "scene"
        }),
        new SceneMonsterBase(159, <SceneMonsterModel>{
            "map": 257,
            "monster": "w6b2",
            "how": "scene"
        }),
        new SceneMonsterBase(160, <SceneMonsterModel>{
            "map": 257,
            "monster": "Bug13",
            "how": "scene"
        }),
        new SceneMonsterBase(161, <SceneMonsterModel>{
            "map": 258,
            "monster": "mini6a",
            "how": "scene"
        }),
        new SceneMonsterBase(162, <SceneMonsterModel>{
            "map": 258,
            "monster": "w6b3",
            "how": "scene"
        }),
        new SceneMonsterBase(163, <SceneMonsterModel>{
            "map": 259,
            "monster": "w6b4",
            "how": "scene"
        }),
        new SceneMonsterBase(164, <SceneMonsterModel>{
            "map": 260,
            "monster": "w6c1",
            "how": "scene"
        }),
        new SceneMonsterBase(165, <SceneMonsterModel>{
            "map": 261,
            "monster": "w6c2",
            "how": "scene"
        }),
        new SceneMonsterBase(166, <SceneMonsterModel>{
            "map": 261,
            "monster": "Tree13",
            "how": "scene"
        }),
        new SceneMonsterBase(167, <SceneMonsterModel>{
            "map": 262,
            "monster": "w6d1",
            "how": "scene"
        }),
        new SceneMonsterBase(168, <SceneMonsterModel>{
            "map": 263,
            "monster": "w6d2",
            "how": "scene"
        }),
        new SceneMonsterBase(169, <SceneMonsterModel>{
            "map": 264,
            "monster": "w6d3",
            "how": "scene"
        }),
        new SceneMonsterBase(170, <SceneMonsterModel>{
            "map": 32,
            "monster": "Godshard",
            "how": "scene"
        }),
        new SceneMonsterBase(171, <SceneMonsterModel>{
            "map": 42,
            "monster": "mushR",
            "how": "scene"
        }),
        new SceneMonsterBase(172, <SceneMonsterModel>{
            "map": 73,
            "monster": "mimicA",
            "how": "scene"
        }),
        new SceneMonsterBase(173, <SceneMonsterModel>{
            "map": 216,
            "monster": "Motherlode",
            "how": "scene"
        }),
        new SceneMonsterBase(174, <SceneMonsterModel>{
            "map": 216,
            "monster": "Bug14",
            "how": "scene"
        }),
        new SceneMonsterBase(175, <SceneMonsterModel>{
            "map": 216,
            "monster": "MotherlodeTREE",
            "how": "scene"
        }),
        new SceneMonsterBase(176, <SceneMonsterModel>{
            "map": 216,
            "monster": "MotherlodeFISH",
            "how": "scene"
        }),
        new SceneMonsterBase(177, <SceneMonsterModel>{
            "map": 216,
            "monster": "caveB",
            "how": "scene"
        }),
        new SceneMonsterBase(178, <SceneMonsterModel>{
            "map": 216,
            "monster": "caveC",
            "how": "scene"
        }),
        new SceneMonsterBase(179, <SceneMonsterModel>{
            "map": 216,
            "monster": "caveD",
            "how": "scene"
        }),
        new SceneMonsterBase(180, <SceneMonsterModel>{
            "map": 216,
            "monster": "mimicA",
            "how": "scene"
        }),
        new SceneMonsterBase(181, <SceneMonsterModel>{
            "map": 266,
            "monster": "w6d3",
            "how": "scene"
        }),
        new SceneMonsterBase(182, <SceneMonsterModel>{
            "map": 266,
            "monster": "BossPart",
            "how": "scene"
        }),
        new SceneMonsterBase(183, <SceneMonsterModel>{
            "map": 301,
            "monster": "w7a1",
            "how": "scene"
        }),
        new SceneMonsterBase(184, <SceneMonsterModel>{
            "map": 302,
            "monster": "w7a2",
            "how": "scene"
        }),
        new SceneMonsterBase(185, <SceneMonsterModel>{
            "map": 302,
            "monster": "Tree14",
            "how": "scene"
        }),
        new SceneMonsterBase(186, <SceneMonsterModel>{
            "map": 303,
            "monster": "w7a3",
            "how": "scene"
        }),
        new SceneMonsterBase(187, <SceneMonsterModel>{
            "map": 304,
            "monster": "w7a4",
            "how": "scene"
        }),
        new SceneMonsterBase(188, <SceneMonsterModel>{
            "map": 305,
            "monster": "w7a5",
            "how": "scene"
        }),
        new SceneMonsterBase(189, <SceneMonsterModel>{
            "map": 305,
            "monster": "Prehistrium",
            "how": "scene"
        }),
        new SceneMonsterBase(190, <SceneMonsterModel>{
            "map": 306,
            "monster": "w7a6",
            "how": "scene"
        }),
        new SceneMonsterBase(191, <SceneMonsterModel>{
            "map": 307,
            "monster": "w7a7",
            "how": "scene"
        }),
        new SceneMonsterBase(192, <SceneMonsterModel>{
            "map": 307,
            "monster": "Bug15",
            "how": "scene"
        }),
        new SceneMonsterBase(193, <SceneMonsterModel>{
            "map": 308,
            "monster": "w7a8",
            "how": "scene"
        }),
        new SceneMonsterBase(194, <SceneMonsterModel>{
            "map": 309,
            "monster": "w7a9",
            "how": "scene"
        }),
        new SceneMonsterBase(195, <SceneMonsterModel>{
            "map": 310,
            "monster": "w7a10",
            "how": "scene"
        }),
        new SceneMonsterBase(196, <SceneMonsterModel>{
            "map": 311,
            "monster": "w7a11",
            "how": "scene"
        }),
        new SceneMonsterBase(197, <SceneMonsterModel>{
            "map": 312,
            "monster": "w7a12",
            "how": "scene"
        }),
        new SceneMonsterBase(198, <SceneMonsterModel>{
            "map": 315,
            "monster": "w7b1",
            "how": "scene"
        }),
        new SceneMonsterBase(199, <SceneMonsterModel>{
            "map": 316,
            "monster": "w7b2",
            "how": "scene"
        }),
        new SceneMonsterBase(200, <SceneMonsterModel>{
            "map": 317,
            "monster": "w7b3",
            "how": "scene"
        }),
        new SceneMonsterBase(201, <SceneMonsterModel>{
            "map": 318,
            "monster": "w7b4",
            "how": "scene"
        }),
        new SceneMonsterBase(202, <SceneMonsterModel>{
            "map": 319,
            "monster": "w7b5",
            "how": "scene"
        }),
        new SceneMonsterBase(203, <SceneMonsterModel>{
            "map": 320,
            "monster": "w7b6",
            "how": "scene"
        }),
        new SceneMonsterBase(204, <SceneMonsterModel>{
            "map": 320,
            "monster": "w7b1",
            "how": "scene"
        }),
        new SceneMonsterBase(205, <SceneMonsterModel>{
            "map": 325,
            "monster": "w7b11",
            "how": "scene"
        }),
        new SceneMonsterBase(206, <SceneMonsterModel>{
            "map": 321,
            "monster": "w7b7",
            "how": "scene"
        }),
        new SceneMonsterBase(207, <SceneMonsterModel>{
            "map": 326,
            "monster": "w7b12",
            "how": "scene"
        }),
        new SceneMonsterBase(208, <SceneMonsterModel>{
            "map": 322,
            "monster": "w7b8",
            "how": "scene"
        }),
        new SceneMonsterBase(209, <SceneMonsterModel>{
            "map": 43,
            "monster": "fm_rat",
            "how": "scene"
        }),
        new SceneMonsterBase(210, <SceneMonsterModel>{
            "map": 323,
            "monster": "w7b9",
            "how": "scene"
        }),
        new SceneMonsterBase(211, <SceneMonsterModel>{
            "map": 323,
            "monster": "w7b8",
            "how": "scene"
        }),
        new SceneMonsterBase(212, <SceneMonsterModel>{
            "map": 324,
            "monster": "w7b10",
            "how": "scene"
        }),
        new SceneMonsterBase(213, <SceneMonsterModel>{
            "map": 324,
            "monster": "w7b8",
            "how": "scene"
        }),
        new SceneMonsterBase(214, <SceneMonsterModel>{
            "map": 3,
            "monster": "Ore1",
            "how": "scene"
        }),
        new SceneMonsterBase(215, <SceneMonsterModel>{
            "map": 3,
            "monster": "Ore2",
            "how": "scene"
        }),
        new SceneMonsterBase(216, <SceneMonsterModel>{
            "map": 33,
            "monster": "Ore5",
            "how": "scene"
        }),
        new SceneMonsterBase(217, <SceneMonsterModel>{
            "map": 33,
            "monster": "Ore6",
            "how": "scene"
        }),
        new SceneMonsterBase(218, <SceneMonsterModel>{
            "map": 25,
            "monster": "Ore3",
            "how": "scene"
        }),
        new SceneMonsterBase(219, <SceneMonsterModel>{
            "map": 25,
            "monster": "Ore4",
            "how": "scene"
        }),
        new SceneMonsterBase(220, <SceneMonsterModel>{
            "map": 34,
            "monster": "Ore7",
            "how": "scene"
        }),
        new SceneMonsterBase(221, <SceneMonsterModel>{
            "map": 34,
            "monster": "Ore8",
            "how": "scene"
        }),
        new SceneMonsterBase(222, <SceneMonsterModel>{
            "map": 35,
            "monster": "Ore9",
            "how": "scene"
        }),
        new SceneMonsterBase(223, <SceneMonsterModel>{
            "map": 35,
            "monster": "Ore10",
            "how": "scene"
        }),
        new SceneMonsterBase(224, <SceneMonsterModel>{
            "map": 44,
            "monster": "Ore11",
            "how": "scene"
        }),
        new SceneMonsterBase(225, <SceneMonsterModel>{
            "map": 44,
            "monster": "Ore12",
            "how": "scene"
        }),
        new SceneMonsterBase(226, <SceneMonsterModel>{
            "map": 45,
            "monster": "Ore13",
            "how": "scene"
        }),
        new SceneMonsterBase(227, <SceneMonsterModel>{
            "map": 45,
            "monster": "Ore14",
            "how": "scene"
        }),
        new SceneMonsterBase(228, <SceneMonsterModel>{
            "map": 45,
            "monster": "Ore8",
            "how": "scene"
        }),
        new SceneMonsterBase(229, <SceneMonsterModel>{
            "map": 151,
            "monster": "mini4a",
            "how": "drop"
        }),
        new SceneMonsterBase(230, <SceneMonsterModel>{
            "map": 52,
            "monster": "babaHour",
            "how": "drop"
        }),
        new SceneMonsterBase(231, <SceneMonsterModel>{
            "map": 105,
            "monster": "mini3a",
            "how": "drop"
        }),
        new SceneMonsterBase(232, <SceneMonsterModel>{
            "map": 216,
            "monster": "caveA",
            "how": "drop"
        }),
        new SceneMonsterBase(233, <SceneMonsterModel>{
            "map": 16,
            "monster": "frogBIG",
            "how": "drop"
        })    
]
}
