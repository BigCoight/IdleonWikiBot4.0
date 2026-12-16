import { CelestialSkullModel } from '../model/celestialSkullModel';
import { GameText } from '../model/gameText';

export class CelestialSkullBase { constructor(public index: number, public data: CelestialSkullModel) { } }



export const initCelestialSkullRepo = () => {
    return [    
        new CelestialSkullBase(0, <CelestialSkullModel>{
            "number": 1,
            "claimed": 0,
            "monster": "mushG",
            "name": new GameText("Green Mushroom")
        }),
        new CelestialSkullBase(1, <CelestialSkullModel>{
            "number": 2,
            "claimed": 1,
            "monster": "mushR",
            "name": new GameText("Red Mushroom")
        }),
        new CelestialSkullBase(2, <CelestialSkullModel>{
            "number": 3,
            "claimed": 2,
            "monster": "frogG",
            "name": new GameText("Frog")
        }),
        new CelestialSkullBase(3, <CelestialSkullModel>{
            "number": 4,
            "claimed": 3,
            "monster": "beanG",
            "name": new GameText("Bored Bean")
        }),
        new CelestialSkullBase(4, <CelestialSkullModel>{
            "number": 5,
            "claimed": 4,
            "monster": "slimeG",
            "name": new GameText("Slime")
        }),
        new CelestialSkullBase(5, <CelestialSkullModel>{
            "number": 6,
            "claimed": 5,
            "monster": "snakeG",
            "name": new GameText("Baby Boa")
        }),
        new CelestialSkullBase(6, <CelestialSkullModel>{
            "number": 7,
            "claimed": 6,
            "monster": "carrotO",
            "name": new GameText("Carrotman")
        }),
        new CelestialSkullBase(7, <CelestialSkullModel>{
            "number": 8,
            "claimed": 7,
            "monster": "goblinG",
            "name": new GameText("Glublin")
        }),
        new CelestialSkullBase(8, <CelestialSkullModel>{
            "number": 9,
            "claimed": 8,
            "monster": "plank",
            "name": new GameText("Wode Board")
        }),
        new CelestialSkullBase(9, <CelestialSkullModel>{
            "number": 10,
            "claimed": 9,
            "monster": "frogBIG",
            "name": new GameText("Gigafrog")
        }),
        new CelestialSkullBase(10, <CelestialSkullModel>{
            "number": 11,
            "claimed": 10,
            "monster": "poopSmall",
            "name": new GameText("Poop")
        }),
        new CelestialSkullBase(11, <CelestialSkullModel>{
            "number": 12,
            "claimed": 11,
            "monster": "ratB",
            "name": new GameText("Rat")
        }),
        new CelestialSkullBase(12, <CelestialSkullModel>{
            "number": 13,
            "claimed": 12,
            "monster": "branch",
            "name": new GameText("Walking Stick")
        }),
        new CelestialSkullBase(13, <CelestialSkullModel>{
            "number": 14,
            "claimed": 13,
            "monster": "acorn",
            "name": new GameText("Nutto")
        }),
        new CelestialSkullBase(14, <CelestialSkullModel>{
            "number": 15,
            "claimed": 14,
            "monster": "mushW",
            "name": new GameText("Wood Mushroom")
        }),
        new CelestialSkullBase(15, <CelestialSkullModel>{
            "number": 16,
            "claimed": 15,
            "monster": "jarSand",
            "name": new GameText("Sandy Pot")
        }),
        new CelestialSkullBase(16, <CelestialSkullModel>{
            "number": 17,
            "claimed": 16,
            "monster": "mimicA",
            "name": new GameText("Mimic")
        }),
        new CelestialSkullBase(17, <CelestialSkullModel>{
            "number": 18,
            "claimed": 17,
            "monster": "crabcake",
            "name": new GameText("Crabcake")
        }),
        new CelestialSkullBase(18, <CelestialSkullModel>{
            "number": 19,
            "claimed": 18,
            "monster": "coconut",
            "name": new GameText("Mafioso")
        }),
        new CelestialSkullBase(19, <CelestialSkullModel>{
            "number": 20,
            "claimed": 19,
            "monster": "sandcastle",
            "name": new GameText("Sand Castle")
        }),
        new CelestialSkullBase(20, <CelestialSkullModel>{
            "number": 21,
            "claimed": 20,
            "monster": "pincermin",
            "name": new GameText("Pincermin")
        }),
        new CelestialSkullBase(21, <CelestialSkullModel>{
            "number": 22,
            "claimed": 21,
            "monster": "potato",
            "name": new GameText("Mashed Potato")
        }),
        new CelestialSkullBase(22, <CelestialSkullModel>{
            "number": 23,
            "claimed": 22,
            "monster": "steak",
            "name": new GameText("Tyson")
        }),
        new CelestialSkullBase(23, <CelestialSkullModel>{
            "number": 24,
            "claimed": 23,
            "monster": "moonman",
            "name": new GameText("Moonmoon")
        }),
        new CelestialSkullBase(24, <CelestialSkullModel>{
            "number": 25,
            "claimed": 24,
            "monster": "sandgiant",
            "name": new GameText("Sand Giant")
        }),
        new CelestialSkullBase(25, <CelestialSkullModel>{
            "number": 26,
            "claimed": 25,
            "monster": "snailZ",
            "name": new GameText("Snelbie")
        }),
        new CelestialSkullBase(26, <CelestialSkullModel>{
            "number": 27,
            "claimed": 26,
            "monster": "sheep",
            "name": new GameText("Sheepie")
        }),
        new CelestialSkullBase(27, <CelestialSkullModel>{
            "number": 28,
            "claimed": 27,
            "monster": "flake",
            "name": new GameText("Frost Flake")
        }),
        new CelestialSkullBase(28, <CelestialSkullModel>{
            "number": 29,
            "claimed": 28,
            "monster": "stache",
            "name": new GameText("Sir Stache")
        }),
        new CelestialSkullBase(29, <CelestialSkullModel>{
            "number": 30,
            "claimed": 29,
            "monster": "bloque",
            "name": new GameText("Bloque")
        }),
        new CelestialSkullBase(30, <CelestialSkullModel>{
            "number": 31,
            "claimed": 30,
            "monster": "mamoth",
            "name": new GameText("Mamooth")
        }),
        new CelestialSkullBase(31, <CelestialSkullModel>{
            "number": 32,
            "claimed": 31,
            "monster": "snowball",
            "name": new GameText("Snowman")
        }),
        new CelestialSkullBase(32, <CelestialSkullModel>{
            "number": 33,
            "claimed": 32,
            "monster": "penguin",
            "name": new GameText("Penguin")
        }),
        new CelestialSkullBase(33, <CelestialSkullModel>{
            "number": 34,
            "claimed": 33,
            "monster": "thermostat",
            "name": new GameText("Thermister")
        }),
        new CelestialSkullBase(34, <CelestialSkullModel>{
            "number": 35,
            "claimed": 34,
            "monster": "glass",
            "name": new GameText("Quenchie")
        }),
        new CelestialSkullBase(35, <CelestialSkullModel>{
            "number": 36,
            "claimed": 35,
            "monster": "snakeB",
            "name": new GameText("Cryosnake")
        }),
        new CelestialSkullBase(36, <CelestialSkullModel>{
            "number": 37,
            "claimed": 36,
            "monster": "speaker",
            "name": new GameText("Bop Box")
        }),
        new CelestialSkullBase(37, <CelestialSkullModel>{
            "number": 38,
            "claimed": 37,
            "monster": "eye",
            "name": new GameText("Neyeptune")
        }),
        new CelestialSkullBase(38, <CelestialSkullModel>{
            "number": 39,
            "claimed": 38,
            "monster": "ram",
            "name": new GameText("Dedotated Ram")
        }),
        new CelestialSkullBase(39, <CelestialSkullModel>{
            "number": 40,
            "claimed": 39,
            "monster": "skele2",
            "name": new GameText("Bloodbone")
        }),
        new CelestialSkullBase(40, <CelestialSkullModel>{
            "number": 41,
            "claimed": 40,
            "monster": "mushP",
            "name": new GameText("Purp Mushroom")
        }),
        new CelestialSkullBase(41, <CelestialSkullModel>{
            "number": 42,
            "claimed": 41,
            "monster": "w4a2",
            "name": new GameText("TV")
        }),
        new CelestialSkullBase(42, <CelestialSkullModel>{
            "number": 43,
            "claimed": 42,
            "monster": "w4a3",
            "name": new GameText("Donut")
        }),
        new CelestialSkullBase(43, <CelestialSkullModel>{
            "number": 44,
            "claimed": 43,
            "monster": "demonP",
            "name": new GameText("Demon Genie")
        }),
        new CelestialSkullBase(44, <CelestialSkullModel>{
            "number": 45,
            "claimed": 44,
            "monster": "w4b2",
            "name": new GameText("Soda Can")
        }),
        new CelestialSkullBase(45, <CelestialSkullModel>{
            "number": 46,
            "claimed": 45,
            "monster": "w4b1",
            "name": new GameText("Flying Worm")
        }),
        new CelestialSkullBase(46, <CelestialSkullModel>{
            "number": 47,
            "claimed": 46,
            "monster": "w4b3",
            "name": new GameText("Gelatinous Cuboid")
        }),
        new CelestialSkullBase(47, <CelestialSkullModel>{
            "number": 48,
            "claimed": 47,
            "monster": "w4b4",
            "name": new GameText("Choccie")
        }),
        new CelestialSkullBase(48, <CelestialSkullModel>{
            "number": 49,
            "claimed": 48,
            "monster": "w4b5",
            "name": new GameText("Biggole Wurm")
        }),
        new CelestialSkullBase(49, <CelestialSkullModel>{
            "number": 50,
            "claimed": 49,
            "monster": "w4c1",
            "name": new GameText("Clammie")
        }),
        new CelestialSkullBase(50, <CelestialSkullModel>{
            "number": 51,
            "claimed": 50,
            "monster": "w4c2",
            "name": new GameText("Octodar")
        }),
        new CelestialSkullBase(51, <CelestialSkullModel>{
            "number": 52,
            "claimed": 51,
            "monster": "w4c3",
            "name": new GameText("Flombeige")
        }),
        new CelestialSkullBase(52, <CelestialSkullModel>{
            "number": 53,
            "claimed": 52,
            "monster": "w4c4",
            "name": new GameText("Stilted Seeker")
        }),
        new CelestialSkullBase(53, <CelestialSkullModel>{
            "number": 54,
            "claimed": 53,
            "monster": "w5a1",
            "name": new GameText("Suggma")
        }),
        new CelestialSkullBase(54, <CelestialSkullModel>{
            "number": 55,
            "claimed": 54,
            "monster": "w5a2",
            "name": new GameText("Maccie")
        }),
        new CelestialSkullBase(55, <CelestialSkullModel>{
            "number": 56,
            "claimed": 55,
            "monster": "w5a3",
            "name": new GameText("Mister Brightside")
        }),
        new CelestialSkullBase(56, <CelestialSkullModel>{
            "number": 57,
            "claimed": 56,
            "monster": "w5a4",
            "name": new GameText("Cheese Nub")
        }),
        new CelestialSkullBase(57, <CelestialSkullModel>{
            "number": 58,
            "claimed": 57,
            "monster": "w5a5",
            "name": new GameText("Stiltmole")
        }),
        new CelestialSkullBase(58, <CelestialSkullModel>{
            "number": 59,
            "claimed": 58,
            "monster": "w5b1",
            "name": new GameText("Molti")
        }),
        new CelestialSkullBase(59, <CelestialSkullModel>{
            "number": 60,
            "claimed": 59,
            "monster": "w5b2",
            "name": new GameText("Purgatory Stalker")
        }),
        new CelestialSkullBase(60, <CelestialSkullModel>{
            "number": 61,
            "claimed": 60,
            "monster": "w5b3",
            "name": new GameText("Citringe")
        }),
        new CelestialSkullBase(61, <CelestialSkullModel>{
            "number": 62,
            "claimed": 61,
            "monster": "w5b4",
            "name": new GameText("Lampar")
        }),
        new CelestialSkullBase(62, <CelestialSkullModel>{
            "number": 63,
            "claimed": 62,
            "monster": "w5b5",
            "name": new GameText("Fire Spirit")
        }),
        new CelestialSkullBase(63, <CelestialSkullModel>{
            "number": 64,
            "claimed": 63,
            "monster": "w5b6",
            "name": new GameText("Biggole Mole")
        }),
        new CelestialSkullBase(64, <CelestialSkullModel>{
            "number": 65,
            "claimed": 64,
            "monster": "w5c1",
            "name": new GameText("Crawler")
        }),
        new CelestialSkullBase(65, <CelestialSkullModel>{
            "number": 66,
            "claimed": 65,
            "monster": "w5c2",
            "name": new GameText("Tremor Wurm")
        }),
        new CelestialSkullBase(66, <CelestialSkullModel>{
            "number": 67,
            "claimed": 66,
            "monster": "w6a1",
            "name": new GameText("Sprout Spirit")
        }),
        new CelestialSkullBase(67, <CelestialSkullModel>{
            "number": 68,
            "claimed": 67,
            "monster": "w6a2",
            "name": new GameText("Ricecake")
        }),
        new CelestialSkullBase(68, <CelestialSkullModel>{
            "number": 69,
            "claimed": 68,
            "monster": "w6a3",
            "name": new GameText("River Spirit")
        }),
        new CelestialSkullBase(69, <CelestialSkullModel>{
            "number": 70,
            "claimed": 69,
            "monster": "w6a4",
            "name": new GameText("Baby Troll")
        }),
        new CelestialSkullBase(70, <CelestialSkullModel>{
            "number": 71,
            "claimed": 70,
            "monster": "w6a5",
            "name": new GameText("Woodlin Spirit")
        }),
        new CelestialSkullBase(71, <CelestialSkullModel>{
            "number": 72,
            "claimed": 71,
            "monster": "w6b1",
            "name": new GameText("Bamboo Spirit")
        }),
        new CelestialSkullBase(72, <CelestialSkullModel>{
            "number": 73,
            "claimed": 72,
            "monster": "w6b2",
            "name": new GameText("Lantern Spirit")
        }),
        new CelestialSkullBase(73, <CelestialSkullModel>{
            "number": 74,
            "claimed": 73,
            "monster": "w6b3",
            "name": new GameText("Mama Troll")
        }),
        new CelestialSkullBase(74, <CelestialSkullModel>{
            "number": 75,
            "claimed": 74,
            "monster": "w6b4",
            "name": new GameText("Leek Spirit")
        }),
        new CelestialSkullBase(75, <CelestialSkullModel>{
            "number": 76,
            "claimed": 75,
            "monster": "w6c1",
            "name": new GameText("Ceramic Spirit")
        }),
        new CelestialSkullBase(76, <CelestialSkullModel>{
            "number": 77,
            "claimed": 76,
            "monster": "w6c2",
            "name": new GameText("Skydoggie Spirit")
        }),
        new CelestialSkullBase(77, <CelestialSkullModel>{
            "number": 78,
            "claimed": 77,
            "monster": "w6d1",
            "name": new GameText("Royal Egg")
        }),
        new CelestialSkullBase(78, <CelestialSkullModel>{
            "number": 79,
            "claimed": 78,
            "monster": "w6d2",
            "name": new GameText("Minichief Spirit")
        }),
        new CelestialSkullBase(79, <CelestialSkullModel>{
            "number": 80,
            "claimed": 79,
            "monster": "w6d3",
            "name": new GameText("Samurai Guardian")
        }),
        new CelestialSkullBase(80, <CelestialSkullModel>{
            "number": 81,
            "claimed": 80,
            "monster": "w7a1",
            "name": new GameText("Equinox Broadbass")
        }),
        new CelestialSkullBase(81, <CelestialSkullModel>{
            "number": 82,
            "claimed": 81,
            "monster": "w7a2",
            "name": new GameText("Doodlefish")
        }),
        new CelestialSkullBase(82, <CelestialSkullModel>{
            "number": 83,
            "claimed": 82,
            "monster": "w7a3",
            "name": new GameText("Eamsy Earl")
        }),
        new CelestialSkullBase(83, <CelestialSkullModel>{
            "number": 84,
            "claimed": 83,
            "monster": "w7a4",
            "name": new GameText("Shellslug")
        }),
        new CelestialSkullBase(84, <CelestialSkullModel>{
            "number": 85,
            "claimed": 84,
            "monster": "w7a5",
            "name": new GameText("Balloonfish")
        }),
        new CelestialSkullBase(85, <CelestialSkullModel>{
            "number": 86,
            "claimed": 85,
            "monster": "w7a6",
            "name": new GameText("Noble Clam")
        }),
        new CelestialSkullBase(86, <CelestialSkullModel>{
            "number": 87,
            "claimed": 86,
            "monster": "w7a7",
            "name": new GameText("Litterfish")
        }),
        new CelestialSkullBase(87, <CelestialSkullModel>{
            "number": 88,
            "claimed": 87,
            "monster": "w7a8",
            "name": new GameText("Pufferblob")
        }),
        new CelestialSkullBase(88, <CelestialSkullModel>{
            "number": 89,
            "claimed": 88,
            "monster": "w7a9",
            "name": new GameText("Demonblub")
        }),
        new CelestialSkullBase(89, <CelestialSkullModel>{
            "number": 90,
            "claimed": 89,
            "monster": "w7a10",
            "name": new GameText("Spearfish")
        }),
        new CelestialSkullBase(90, <CelestialSkullModel>{
            "number": 91,
            "claimed": 90,
            "monster": "w7a11",
            "name": new GameText("Coralcave Crab")
        }),
        new CelestialSkullBase(91, <CelestialSkullModel>{
            "number": 92,
            "claimed": 91,
            "monster": "w7a12",
            "name": new GameText("Coralcave Guardian")
        }),
        new CelestialSkullBase(92, <CelestialSkullModel>{
            "number": 93,
            "claimed": 92,
            "monster": "w7b1",
            "name": new GameText("Trench Fish")
        }),
        new CelestialSkullBase(93, <CelestialSkullModel>{
            "number": 94,
            "claimed": 93,
            "monster": "w7b2",
            "name": new GameText("Boomy Mine")
        }),
        new CelestialSkullBase(94, <CelestialSkullModel>{
            "number": 95,
            "claimed": 94,
            "monster": "w7b3",
            "name": new GameText("Pirate Underling")
        }),
        new CelestialSkullBase(95, <CelestialSkullModel>{
            "number": 96,
            "claimed": 95,
            "monster": "w7b11",
            "name": new GameText("Pirate Deckhand")
        }),
        new CelestialSkullBase(96, <CelestialSkullModel>{
            "number": 97,
            "claimed": 96,
            "monster": "w7b12",
            "name": new GameText("Dreadnaught Captain")
        }),
        new CelestialSkullBase(97, <CelestialSkullModel>{
            "number": 98,
            "claimed": 97,
            "monster": "w7b4",
            "name": new GameText("Eggroll")
        }),
        new CelestialSkullBase(98, <CelestialSkullModel>{
            "number": 99,
            "claimed": 98,
            "monster": "w7b5",
            "name": new GameText("Jellofish")
        }),
        new CelestialSkullBase(99, <CelestialSkullModel>{
            "number": 100,
            "claimed": 99,
            "monster": "w7b6",
            "name": new GameText("Kelpfish")
        }),
        new CelestialSkullBase(100, <CelestialSkullModel>{
            "number": 101,
            "claimed": 100,
            "monster": "w7b7",
            "name": new GameText("Mantaray")
        }),
        new CelestialSkullBase(101, <CelestialSkullModel>{
            "number": 102,
            "claimed": 101,
            "monster": "w7b8",
            "name": new GameText("Glowfish")
        }),
        new CelestialSkullBase(102, <CelestialSkullModel>{
            "number": 103,
            "claimed": 102,
            "monster": "w7b9",
            "name": new GameText("Ancientfish")
        }),
        new CelestialSkullBase(103, <CelestialSkullModel>{
            "number": 104,
            "claimed": 103,
            "monster": "w7b10",
            "name": new GameText("Magni Pufferfin")
        })    
]
}
