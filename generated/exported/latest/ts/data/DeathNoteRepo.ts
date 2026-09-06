import { DeathNoteMobModel } from '../model/deathNoteMobModel';
import { GameText } from '../model/gameText';

export class DeathNoteMobBase { constructor(public index: number, public data: DeathNoteMobModel) { } }



export const initDeathNoteRepo = () => {
    return [    
        new DeathNoteMobBase(0, <DeathNoteMobModel>{
            "world": 1,
            "position": 0,
            "monster": "mushG",
            "displayName": new GameText("Green_Mushroom")
        }),
        new DeathNoteMobBase(1, <DeathNoteMobModel>{
            "world": 1,
            "position": 1,
            "monster": "mushR",
            "displayName": new GameText("Red_Mushroom")
        }),
        new DeathNoteMobBase(2, <DeathNoteMobModel>{
            "world": 1,
            "position": 2,
            "monster": "frogG",
            "displayName": new GameText("Frog")
        }),
        new DeathNoteMobBase(3, <DeathNoteMobModel>{
            "world": 1,
            "position": 3,
            "monster": "beanG",
            "displayName": new GameText("Bored_Bean")
        }),
        new DeathNoteMobBase(4, <DeathNoteMobModel>{
            "world": 1,
            "position": 4,
            "monster": "slimeG",
            "displayName": new GameText("Slime")
        }),
        new DeathNoteMobBase(5, <DeathNoteMobModel>{
            "world": 1,
            "position": 5,
            "monster": "snakeG",
            "displayName": new GameText("Baby_Boa")
        }),
        new DeathNoteMobBase(6, <DeathNoteMobModel>{
            "world": 1,
            "position": 6,
            "monster": "carrotO",
            "displayName": new GameText("Carrotman")
        }),
        new DeathNoteMobBase(7, <DeathNoteMobModel>{
            "world": 1,
            "position": 7,
            "monster": "goblinG",
            "displayName": new GameText("Glublin")
        }),
        new DeathNoteMobBase(8, <DeathNoteMobModel>{
            "world": 1,
            "position": 8,
            "monster": "plank",
            "displayName": new GameText("Wode_Board")
        }),
        new DeathNoteMobBase(9, <DeathNoteMobModel>{
            "world": 1,
            "position": 9,
            "monster": "frogBIG",
            "displayName": new GameText("Gigafrog")
        }),
        new DeathNoteMobBase(10, <DeathNoteMobModel>{
            "world": 1,
            "position": 10,
            "monster": "poopSmall",
            "displayName": new GameText("Poop")
        }),
        new DeathNoteMobBase(11, <DeathNoteMobModel>{
            "world": 1,
            "position": 11,
            "monster": "ratB",
            "displayName": new GameText("Rat")
        }),
        new DeathNoteMobBase(12, <DeathNoteMobModel>{
            "world": 1,
            "position": 12,
            "monster": "branch",
            "displayName": new GameText("Walking_Stick")
        }),
        new DeathNoteMobBase(13, <DeathNoteMobModel>{
            "world": 1,
            "position": 13,
            "monster": "acorn",
            "displayName": new GameText("Nutto")
        }),
        new DeathNoteMobBase(14, <DeathNoteMobModel>{
            "world": 1,
            "position": 14,
            "monster": "mushW",
            "displayName": new GameText("Wood_Mushroom")
        }),
        new DeathNoteMobBase(15, <DeathNoteMobModel>{
            "world": 2,
            "position": 0,
            "monster": "jarSand",
            "displayName": new GameText("Sandy_Pot")
        }),
        new DeathNoteMobBase(16, <DeathNoteMobModel>{
            "world": 2,
            "position": 1,
            "monster": "mimicA",
            "displayName": new GameText("Mimic")
        }),
        new DeathNoteMobBase(17, <DeathNoteMobModel>{
            "world": 2,
            "position": 2,
            "monster": "crabcake",
            "displayName": new GameText("Crabcake")
        }),
        new DeathNoteMobBase(18, <DeathNoteMobModel>{
            "world": 2,
            "position": 3,
            "monster": "coconut",
            "displayName": new GameText("Mafioso")
        }),
        new DeathNoteMobBase(19, <DeathNoteMobModel>{
            "world": 2,
            "position": 4,
            "monster": "sandcastle",
            "displayName": new GameText("Sand_Castle")
        }),
        new DeathNoteMobBase(20, <DeathNoteMobModel>{
            "world": 2,
            "position": 5,
            "monster": "pincermin",
            "displayName": new GameText("Pincermin")
        }),
        new DeathNoteMobBase(21, <DeathNoteMobModel>{
            "world": 2,
            "position": 6,
            "monster": "potato",
            "displayName": new GameText("Mashed_Potato")
        }),
        new DeathNoteMobBase(22, <DeathNoteMobModel>{
            "world": 2,
            "position": 7,
            "monster": "steak",
            "displayName": new GameText("Tyson")
        }),
        new DeathNoteMobBase(23, <DeathNoteMobModel>{
            "world": 2,
            "position": 8,
            "monster": "moonman",
            "displayName": new GameText("Moonmoon")
        }),
        new DeathNoteMobBase(24, <DeathNoteMobModel>{
            "world": 2,
            "position": 9,
            "monster": "sandgiant",
            "displayName": new GameText("Sand_Giant")
        }),
        new DeathNoteMobBase(25, <DeathNoteMobModel>{
            "world": 2,
            "position": 10,
            "monster": "snailZ",
            "displayName": new GameText("Snelbie")
        }),
        new DeathNoteMobBase(26, <DeathNoteMobModel>{
            "world": 3,
            "position": 0,
            "monster": "sheep",
            "displayName": new GameText("Sheepie")
        }),
        new DeathNoteMobBase(27, <DeathNoteMobModel>{
            "world": 3,
            "position": 1,
            "monster": "flake",
            "displayName": new GameText("Frost_Flake")
        }),
        new DeathNoteMobBase(28, <DeathNoteMobModel>{
            "world": 3,
            "position": 2,
            "monster": "stache",
            "displayName": new GameText("Sir_Stache")
        }),
        new DeathNoteMobBase(29, <DeathNoteMobModel>{
            "world": 3,
            "position": 3,
            "monster": "bloque",
            "displayName": new GameText("Bloque")
        }),
        new DeathNoteMobBase(30, <DeathNoteMobModel>{
            "world": 3,
            "position": 4,
            "monster": "mamoth",
            "displayName": new GameText("Mamooth")
        }),
        new DeathNoteMobBase(31, <DeathNoteMobModel>{
            "world": 3,
            "position": 5,
            "monster": "snowball",
            "displayName": new GameText("Snowman")
        }),
        new DeathNoteMobBase(32, <DeathNoteMobModel>{
            "world": 3,
            "position": 6,
            "monster": "penguin",
            "displayName": new GameText("Penguin")
        }),
        new DeathNoteMobBase(33, <DeathNoteMobModel>{
            "world": 3,
            "position": 7,
            "monster": "thermostat",
            "displayName": new GameText("Thermister")
        }),
        new DeathNoteMobBase(34, <DeathNoteMobModel>{
            "world": 3,
            "position": 8,
            "monster": "glass",
            "displayName": new GameText("Quenchie")
        }),
        new DeathNoteMobBase(35, <DeathNoteMobModel>{
            "world": 3,
            "position": 9,
            "monster": "snakeB",
            "displayName": new GameText("Cryosnake")
        }),
        new DeathNoteMobBase(36, <DeathNoteMobModel>{
            "world": 3,
            "position": 10,
            "monster": "speaker",
            "displayName": new GameText("Bop_Box")
        }),
        new DeathNoteMobBase(37, <DeathNoteMobModel>{
            "world": 3,
            "position": 11,
            "monster": "eye",
            "displayName": new GameText("Neyeptune")
        }),
        new DeathNoteMobBase(38, <DeathNoteMobModel>{
            "world": 3,
            "position": 12,
            "monster": "ram",
            "displayName": new GameText("Dedotated_Ram")
        }),
        new DeathNoteMobBase(39, <DeathNoteMobModel>{
            "world": 3,
            "position": 13,
            "monster": "skele2",
            "displayName": new GameText("Bloodbone")
        }),
        new DeathNoteMobBase(40, <DeathNoteMobModel>{
            "world": 4,
            "position": 0,
            "monster": "mushP",
            "displayName": new GameText("Purp_Mushroom")
        }),
        new DeathNoteMobBase(41, <DeathNoteMobModel>{
            "world": 4,
            "position": 1,
            "monster": "w4a2",
            "displayName": new GameText("TV")
        }),
        new DeathNoteMobBase(42, <DeathNoteMobModel>{
            "world": 4,
            "position": 2,
            "monster": "w4a3",
            "displayName": new GameText("Donut")
        }),
        new DeathNoteMobBase(43, <DeathNoteMobModel>{
            "world": 4,
            "position": 3,
            "monster": "demonP",
            "displayName": new GameText("Demon_Genie")
        }),
        new DeathNoteMobBase(44, <DeathNoteMobModel>{
            "world": 4,
            "position": 4,
            "monster": "w4b2",
            "displayName": new GameText("Soda_Can")
        }),
        new DeathNoteMobBase(45, <DeathNoteMobModel>{
            "world": 4,
            "position": 5,
            "monster": "w4b1",
            "displayName": new GameText("Flying_Worm")
        }),
        new DeathNoteMobBase(46, <DeathNoteMobModel>{
            "world": 4,
            "position": 6,
            "monster": "w4b3",
            "displayName": new GameText("Gelatinous_Cuboid")
        }),
        new DeathNoteMobBase(47, <DeathNoteMobModel>{
            "world": 4,
            "position": 7,
            "monster": "w4b4",
            "displayName": new GameText("Choccie")
        }),
        new DeathNoteMobBase(48, <DeathNoteMobModel>{
            "world": 4,
            "position": 8,
            "monster": "w4b5",
            "displayName": new GameText("Biggole_Wurm")
        }),
        new DeathNoteMobBase(49, <DeathNoteMobModel>{
            "world": 4,
            "position": 9,
            "monster": "w4c1",
            "displayName": new GameText("Clammie")
        }),
        new DeathNoteMobBase(50, <DeathNoteMobModel>{
            "world": 4,
            "position": 10,
            "monster": "w4c2",
            "displayName": new GameText("Octodar")
        }),
        new DeathNoteMobBase(51, <DeathNoteMobModel>{
            "world": 4,
            "position": 11,
            "monster": "w4c3",
            "displayName": new GameText("Flombeige")
        }),
        new DeathNoteMobBase(52, <DeathNoteMobModel>{
            "world": 4,
            "position": 12,
            "monster": "w4c4",
            "displayName": new GameText("Stilted_Seeker")
        }),
        new DeathNoteMobBase(53, <DeathNoteMobModel>{
            "world": 5,
            "position": 0,
            "monster": "w5a1",
            "displayName": new GameText("Suggma")
        }),
        new DeathNoteMobBase(54, <DeathNoteMobModel>{
            "world": 5,
            "position": 1,
            "monster": "w5a2",
            "displayName": new GameText("Maccie")
        }),
        new DeathNoteMobBase(55, <DeathNoteMobModel>{
            "world": 5,
            "position": 2,
            "monster": "w5a3",
            "displayName": new GameText("Mister_Brightside")
        }),
        new DeathNoteMobBase(56, <DeathNoteMobModel>{
            "world": 5,
            "position": 3,
            "monster": "w5a4",
            "displayName": new GameText("Cheese_Nub")
        }),
        new DeathNoteMobBase(57, <DeathNoteMobModel>{
            "world": 5,
            "position": 4,
            "monster": "w5a5",
            "displayName": new GameText("Stiltmole")
        }),
        new DeathNoteMobBase(58, <DeathNoteMobModel>{
            "world": 5,
            "position": 5,
            "monster": "w5b1",
            "displayName": new GameText("Molti")
        }),
        new DeathNoteMobBase(59, <DeathNoteMobModel>{
            "world": 5,
            "position": 6,
            "monster": "w5b2",
            "displayName": new GameText("Purgatory_Stalker")
        }),
        new DeathNoteMobBase(60, <DeathNoteMobModel>{
            "world": 5,
            "position": 7,
            "monster": "w5b3",
            "displayName": new GameText("Citringe")
        }),
        new DeathNoteMobBase(61, <DeathNoteMobModel>{
            "world": 5,
            "position": 8,
            "monster": "w5b4",
            "displayName": new GameText("Lampar")
        }),
        new DeathNoteMobBase(62, <DeathNoteMobModel>{
            "world": 5,
            "position": 9,
            "monster": "w5b5",
            "displayName": new GameText("Fire_Spirit")
        }),
        new DeathNoteMobBase(63, <DeathNoteMobModel>{
            "world": 5,
            "position": 10,
            "monster": "w5b6",
            "displayName": new GameText("Biggole_Mole")
        }),
        new DeathNoteMobBase(64, <DeathNoteMobModel>{
            "world": 5,
            "position": 11,
            "monster": "w5c1",
            "displayName": new GameText("Crawler")
        }),
        new DeathNoteMobBase(65, <DeathNoteMobModel>{
            "world": 5,
            "position": 12,
            "monster": "w5c2",
            "displayName": new GameText("Tremor_Wurm")
        }),
        new DeathNoteMobBase(66, <DeathNoteMobModel>{
            "world": 6,
            "position": 0,
            "monster": "w6a1",
            "displayName": new GameText("Sprout_Spirit")
        }),
        new DeathNoteMobBase(67, <DeathNoteMobModel>{
            "world": 6,
            "position": 1,
            "monster": "w6a2",
            "displayName": new GameText("Ricecake")
        }),
        new DeathNoteMobBase(68, <DeathNoteMobModel>{
            "world": 6,
            "position": 2,
            "monster": "w6a3",
            "displayName": new GameText("River_Spirit")
        }),
        new DeathNoteMobBase(69, <DeathNoteMobModel>{
            "world": 6,
            "position": 3,
            "monster": "w6a4",
            "displayName": new GameText("Baby_Troll")
        }),
        new DeathNoteMobBase(70, <DeathNoteMobModel>{
            "world": 6,
            "position": 4,
            "monster": "w6a5",
            "displayName": new GameText("Woodlin_Spirit")
        }),
        new DeathNoteMobBase(71, <DeathNoteMobModel>{
            "world": 6,
            "position": 5,
            "monster": "w6b1",
            "displayName": new GameText("Bamboo_Spirit")
        }),
        new DeathNoteMobBase(72, <DeathNoteMobModel>{
            "world": 6,
            "position": 6,
            "monster": "w6b2",
            "displayName": new GameText("Lantern_Spirit")
        }),
        new DeathNoteMobBase(73, <DeathNoteMobModel>{
            "world": 6,
            "position": 7,
            "monster": "w6b3",
            "displayName": new GameText("Mama_Troll")
        }),
        new DeathNoteMobBase(74, <DeathNoteMobModel>{
            "world": 6,
            "position": 8,
            "monster": "w6b4",
            "displayName": new GameText("Leek_Spirit")
        }),
        new DeathNoteMobBase(75, <DeathNoteMobModel>{
            "world": 6,
            "position": 9,
            "monster": "w6c1",
            "displayName": new GameText("Ceramic_Spirit")
        }),
        new DeathNoteMobBase(76, <DeathNoteMobModel>{
            "world": 6,
            "position": 10,
            "monster": "w6c2",
            "displayName": new GameText("Skydoggie_Spirit")
        }),
        new DeathNoteMobBase(77, <DeathNoteMobModel>{
            "world": 6,
            "position": 11,
            "monster": "w6d1",
            "displayName": new GameText("Royal_Egg")
        }),
        new DeathNoteMobBase(78, <DeathNoteMobModel>{
            "world": 6,
            "position": 12,
            "monster": "w6d2",
            "displayName": new GameText("Minichief_Spirit")
        }),
        new DeathNoteMobBase(79, <DeathNoteMobModel>{
            "world": 6,
            "position": 13,
            "monster": "w6d3",
            "displayName": new GameText("Samurai_Guardian")
        }),
        new DeathNoteMobBase(80, <DeathNoteMobModel>{
            "world": 7,
            "position": 0,
            "monster": "w7a1",
            "displayName": new GameText("Equinox_Broadbass")
        }),
        new DeathNoteMobBase(81, <DeathNoteMobModel>{
            "world": 7,
            "position": 1,
            "monster": "w7a2",
            "displayName": new GameText("Doodlefish")
        }),
        new DeathNoteMobBase(82, <DeathNoteMobModel>{
            "world": 7,
            "position": 2,
            "monster": "w7a3",
            "displayName": new GameText("Eamsy_Earl")
        }),
        new DeathNoteMobBase(83, <DeathNoteMobModel>{
            "world": 7,
            "position": 3,
            "monster": "w7a4",
            "displayName": new GameText("Shellslug")
        }),
        new DeathNoteMobBase(84, <DeathNoteMobModel>{
            "world": 7,
            "position": 4,
            "monster": "w7a5",
            "displayName": new GameText("Balloonfish")
        }),
        new DeathNoteMobBase(85, <DeathNoteMobModel>{
            "world": 7,
            "position": 5,
            "monster": "w7a6",
            "displayName": new GameText("Noble_Clam")
        }),
        new DeathNoteMobBase(86, <DeathNoteMobModel>{
            "world": 7,
            "position": 6,
            "monster": "w7a7",
            "displayName": new GameText("Litterfish")
        }),
        new DeathNoteMobBase(87, <DeathNoteMobModel>{
            "world": 7,
            "position": 7,
            "monster": "w7a8",
            "displayName": new GameText("Pufferblob")
        }),
        new DeathNoteMobBase(88, <DeathNoteMobModel>{
            "world": 7,
            "position": 8,
            "monster": "w7a9",
            "displayName": new GameText("Demonblub")
        }),
        new DeathNoteMobBase(89, <DeathNoteMobModel>{
            "world": 7,
            "position": 9,
            "monster": "w7a10",
            "displayName": new GameText("Spearfish")
        }),
        new DeathNoteMobBase(90, <DeathNoteMobModel>{
            "world": 7,
            "position": 10,
            "monster": "w7a11",
            "displayName": new GameText("Coralcave_Crab")
        }),
        new DeathNoteMobBase(91, <DeathNoteMobModel>{
            "world": 7,
            "position": 11,
            "monster": "w7a12",
            "displayName": new GameText("Coralcave_Guardian")
        }),
        new DeathNoteMobBase(92, <DeathNoteMobModel>{
            "world": 7,
            "position": 12,
            "monster": "w7b1",
            "displayName": new GameText("Trench_Fish")
        }),
        new DeathNoteMobBase(93, <DeathNoteMobModel>{
            "world": 7,
            "position": 13,
            "monster": "w7b2",
            "displayName": new GameText("Boomy_Mine")
        }),
        new DeathNoteMobBase(94, <DeathNoteMobModel>{
            "world": 7,
            "position": 14,
            "monster": "w7b3",
            "displayName": new GameText("Pirate_Underling")
        }),
        new DeathNoteMobBase(95, <DeathNoteMobModel>{
            "world": 7,
            "position": 15,
            "monster": "w7b11",
            "displayName": new GameText("Pirate_Deckhand")
        }),
        new DeathNoteMobBase(96, <DeathNoteMobModel>{
            "world": 7,
            "position": 16,
            "monster": "w7b12",
            "displayName": new GameText("Dreadnaught_Captain")
        }),
        new DeathNoteMobBase(97, <DeathNoteMobModel>{
            "world": 7,
            "position": 17,
            "monster": "w7b4",
            "displayName": new GameText("Eggroll")
        }),
        new DeathNoteMobBase(98, <DeathNoteMobModel>{
            "world": 7,
            "position": 18,
            "monster": "w7b5",
            "displayName": new GameText("Jellofish")
        }),
        new DeathNoteMobBase(99, <DeathNoteMobModel>{
            "world": 7,
            "position": 19,
            "monster": "w7b6",
            "displayName": new GameText("Kelpfish")
        }),
        new DeathNoteMobBase(100, <DeathNoteMobModel>{
            "world": 7,
            "position": 20,
            "monster": "w7b7",
            "displayName": new GameText("Mantaray")
        }),
        new DeathNoteMobBase(101, <DeathNoteMobModel>{
            "world": 7,
            "position": 21,
            "monster": "w7b8",
            "displayName": new GameText("Glowfish")
        }),
        new DeathNoteMobBase(102, <DeathNoteMobModel>{
            "world": 7,
            "position": 22,
            "monster": "w7b9",
            "displayName": new GameText("Ancientfish")
        }),
        new DeathNoteMobBase(103, <DeathNoteMobModel>{
            "world": 7,
            "position": 23,
            "monster": "w7b10",
            "displayName": new GameText("Magni_Pufferfin")
        })    
]
}
