import { DeathNoteMobModel } from '../model/deathNoteMobModel';

export class DeathNoteMobBase { constructor(public index: number, public data: DeathNoteMobModel) { } }



export const initDeathNoteMonsterRepo = () => {
    return [    
        new DeathNoteMobBase(0, <DeathNoteMobModel>{
            "world": 1,
            "position": 0,
            "monster": "mushG",
            "displayName": "Green Mushroom"
        }),
        new DeathNoteMobBase(1, <DeathNoteMobModel>{
            "world": 1,
            "position": 1,
            "monster": "mushR",
            "displayName": "Red Mushroom"
        }),
        new DeathNoteMobBase(2, <DeathNoteMobModel>{
            "world": 1,
            "position": 2,
            "monster": "frogG",
            "displayName": "Frog"
        }),
        new DeathNoteMobBase(3, <DeathNoteMobModel>{
            "world": 1,
            "position": 3,
            "monster": "beanG",
            "displayName": "Bored Bean"
        }),
        new DeathNoteMobBase(4, <DeathNoteMobModel>{
            "world": 1,
            "position": 4,
            "monster": "slimeG",
            "displayName": "Slime"
        }),
        new DeathNoteMobBase(5, <DeathNoteMobModel>{
            "world": 1,
            "position": 5,
            "monster": "snakeG",
            "displayName": "Baby Boa"
        }),
        new DeathNoteMobBase(6, <DeathNoteMobModel>{
            "world": 1,
            "position": 6,
            "monster": "carrotO",
            "displayName": "Carrotman"
        }),
        new DeathNoteMobBase(7, <DeathNoteMobModel>{
            "world": 1,
            "position": 7,
            "monster": "goblinG",
            "displayName": "Glublin"
        }),
        new DeathNoteMobBase(8, <DeathNoteMobModel>{
            "world": 1,
            "position": 8,
            "monster": "plank",
            "displayName": "Wode Board"
        }),
        new DeathNoteMobBase(9, <DeathNoteMobModel>{
            "world": 1,
            "position": 9,
            "monster": "frogBIG",
            "displayName": "Gigafrog"
        }),
        new DeathNoteMobBase(10, <DeathNoteMobModel>{
            "world": 1,
            "position": 10,
            "monster": "poopSmall",
            "displayName": "Poop"
        }),
        new DeathNoteMobBase(11, <DeathNoteMobModel>{
            "world": 1,
            "position": 11,
            "monster": "ratB",
            "displayName": "Rat"
        }),
        new DeathNoteMobBase(12, <DeathNoteMobModel>{
            "world": 1,
            "position": 12,
            "monster": "branch",
            "displayName": "Walking Stick"
        }),
        new DeathNoteMobBase(13, <DeathNoteMobModel>{
            "world": 1,
            "position": 13,
            "monster": "acorn",
            "displayName": "Nutto"
        }),
        new DeathNoteMobBase(14, <DeathNoteMobModel>{
            "world": 1,
            "position": 14,
            "monster": "mushW",
            "displayName": "Wood Mushroom"
        }),
        new DeathNoteMobBase(15, <DeathNoteMobModel>{
            "world": 2,
            "position": 0,
            "monster": "jarSand",
            "displayName": "Sandy Pot"
        }),
        new DeathNoteMobBase(16, <DeathNoteMobModel>{
            "world": 2,
            "position": 1,
            "monster": "mimicA",
            "displayName": "Mimic"
        }),
        new DeathNoteMobBase(17, <DeathNoteMobModel>{
            "world": 2,
            "position": 2,
            "monster": "crabcake",
            "displayName": "Crabcake"
        }),
        new DeathNoteMobBase(18, <DeathNoteMobModel>{
            "world": 2,
            "position": 3,
            "monster": "coconut",
            "displayName": "Mafioso"
        }),
        new DeathNoteMobBase(19, <DeathNoteMobModel>{
            "world": 2,
            "position": 4,
            "monster": "sandcastle",
            "displayName": "Sand Castle"
        }),
        new DeathNoteMobBase(20, <DeathNoteMobModel>{
            "world": 2,
            "position": 5,
            "monster": "pincermin",
            "displayName": "Pincermin"
        }),
        new DeathNoteMobBase(21, <DeathNoteMobModel>{
            "world": 2,
            "position": 6,
            "monster": "potato",
            "displayName": "Mashed Potato"
        }),
        new DeathNoteMobBase(22, <DeathNoteMobModel>{
            "world": 2,
            "position": 7,
            "monster": "steak",
            "displayName": "Tyson"
        }),
        new DeathNoteMobBase(23, <DeathNoteMobModel>{
            "world": 2,
            "position": 8,
            "monster": "moonman",
            "displayName": "Moonmoon"
        }),
        new DeathNoteMobBase(24, <DeathNoteMobModel>{
            "world": 2,
            "position": 9,
            "monster": "sandgiant",
            "displayName": "Sand Giant"
        }),
        new DeathNoteMobBase(25, <DeathNoteMobModel>{
            "world": 2,
            "position": 10,
            "monster": "snailZ",
            "displayName": "Snelbie"
        }),
        new DeathNoteMobBase(26, <DeathNoteMobModel>{
            "world": 3,
            "position": 0,
            "monster": "sheep",
            "displayName": "Sheepie"
        }),
        new DeathNoteMobBase(27, <DeathNoteMobModel>{
            "world": 3,
            "position": 1,
            "monster": "flake",
            "displayName": "Frost Flake"
        }),
        new DeathNoteMobBase(28, <DeathNoteMobModel>{
            "world": 3,
            "position": 2,
            "monster": "stache",
            "displayName": "Sir Stache"
        }),
        new DeathNoteMobBase(29, <DeathNoteMobModel>{
            "world": 3,
            "position": 3,
            "monster": "bloque",
            "displayName": "Bloque"
        }),
        new DeathNoteMobBase(30, <DeathNoteMobModel>{
            "world": 3,
            "position": 4,
            "monster": "mamoth",
            "displayName": "Mamooth"
        }),
        new DeathNoteMobBase(31, <DeathNoteMobModel>{
            "world": 3,
            "position": 5,
            "monster": "snowball",
            "displayName": "Snowman"
        }),
        new DeathNoteMobBase(32, <DeathNoteMobModel>{
            "world": 3,
            "position": 6,
            "monster": "penguin",
            "displayName": "Penguin"
        }),
        new DeathNoteMobBase(33, <DeathNoteMobModel>{
            "world": 3,
            "position": 7,
            "monster": "thermostat",
            "displayName": "Thermister"
        }),
        new DeathNoteMobBase(34, <DeathNoteMobModel>{
            "world": 3,
            "position": 8,
            "monster": "glass",
            "displayName": "Quenchie"
        }),
        new DeathNoteMobBase(35, <DeathNoteMobModel>{
            "world": 3,
            "position": 9,
            "monster": "snakeB",
            "displayName": "Cryosnake"
        }),
        new DeathNoteMobBase(36, <DeathNoteMobModel>{
            "world": 3,
            "position": 10,
            "monster": "speaker",
            "displayName": "Bop Box"
        }),
        new DeathNoteMobBase(37, <DeathNoteMobModel>{
            "world": 3,
            "position": 11,
            "monster": "eye",
            "displayName": "Neyeptune"
        }),
        new DeathNoteMobBase(38, <DeathNoteMobModel>{
            "world": 3,
            "position": 12,
            "monster": "ram",
            "displayName": "Dedotated Ram"
        }),
        new DeathNoteMobBase(39, <DeathNoteMobModel>{
            "world": 3,
            "position": 13,
            "monster": "skele2",
            "displayName": "Bloodbone"
        }),
        new DeathNoteMobBase(40, <DeathNoteMobModel>{
            "world": 4,
            "position": 0,
            "monster": "mushP",
            "displayName": "Purp Mushroom"
        }),
        new DeathNoteMobBase(41, <DeathNoteMobModel>{
            "world": 4,
            "position": 1,
            "monster": "w4a2",
            "displayName": "TV"
        }),
        new DeathNoteMobBase(42, <DeathNoteMobModel>{
            "world": 4,
            "position": 2,
            "monster": "w4a3",
            "displayName": "Donut"
        }),
        new DeathNoteMobBase(43, <DeathNoteMobModel>{
            "world": 4,
            "position": 3,
            "monster": "demonP",
            "displayName": "Demon Genie"
        }),
        new DeathNoteMobBase(44, <DeathNoteMobModel>{
            "world": 4,
            "position": 4,
            "monster": "w4b2",
            "displayName": "Soda Can"
        }),
        new DeathNoteMobBase(45, <DeathNoteMobModel>{
            "world": 4,
            "position": 5,
            "monster": "w4b1",
            "displayName": "Flying Worm"
        }),
        new DeathNoteMobBase(46, <DeathNoteMobModel>{
            "world": 4,
            "position": 6,
            "monster": "w4b3",
            "displayName": "Gelatinous Cuboid"
        }),
        new DeathNoteMobBase(47, <DeathNoteMobModel>{
            "world": 4,
            "position": 7,
            "monster": "w4b4",
            "displayName": "Choccie"
        }),
        new DeathNoteMobBase(48, <DeathNoteMobModel>{
            "world": 4,
            "position": 8,
            "monster": "w4b5",
            "displayName": "Biggole Wurm"
        }),
        new DeathNoteMobBase(49, <DeathNoteMobModel>{
            "world": 4,
            "position": 9,
            "monster": "w4c1",
            "displayName": "Clammie"
        }),
        new DeathNoteMobBase(50, <DeathNoteMobModel>{
            "world": 4,
            "position": 10,
            "monster": "w4c2",
            "displayName": "Octodar"
        }),
        new DeathNoteMobBase(51, <DeathNoteMobModel>{
            "world": 4,
            "position": 11,
            "monster": "w4c3",
            "displayName": "Flombeige"
        }),
        new DeathNoteMobBase(52, <DeathNoteMobModel>{
            "world": 4,
            "position": 12,
            "monster": "w4c4",
            "displayName": "Stilted Seeker"
        }),
        new DeathNoteMobBase(53, <DeathNoteMobModel>{
            "world": 5,
            "position": 0,
            "monster": "w5a1",
            "displayName": "Suggma"
        }),
        new DeathNoteMobBase(54, <DeathNoteMobModel>{
            "world": 5,
            "position": 1,
            "monster": "w5a2",
            "displayName": "Maccie"
        }),
        new DeathNoteMobBase(55, <DeathNoteMobModel>{
            "world": 5,
            "position": 2,
            "monster": "w5a3",
            "displayName": "Mister Brightside"
        }),
        new DeathNoteMobBase(56, <DeathNoteMobModel>{
            "world": 5,
            "position": 3,
            "monster": "w5a4",
            "displayName": "Cheese Nub"
        }),
        new DeathNoteMobBase(57, <DeathNoteMobModel>{
            "world": 5,
            "position": 4,
            "monster": "w5a5",
            "displayName": "Stiltmole"
        }),
        new DeathNoteMobBase(58, <DeathNoteMobModel>{
            "world": 5,
            "position": 5,
            "monster": "w5b1",
            "displayName": "Molti"
        }),
        new DeathNoteMobBase(59, <DeathNoteMobModel>{
            "world": 5,
            "position": 6,
            "monster": "w5b2",
            "displayName": "Purgatory Stalker"
        }),
        new DeathNoteMobBase(60, <DeathNoteMobModel>{
            "world": 5,
            "position": 7,
            "monster": "w5b3",
            "displayName": "Citringe"
        }),
        new DeathNoteMobBase(61, <DeathNoteMobModel>{
            "world": 5,
            "position": 8,
            "monster": "w5b4",
            "displayName": "Lampar"
        }),
        new DeathNoteMobBase(62, <DeathNoteMobModel>{
            "world": 5,
            "position": 9,
            "monster": "w5b5",
            "displayName": "Fire Spirit"
        }),
        new DeathNoteMobBase(63, <DeathNoteMobModel>{
            "world": 5,
            "position": 10,
            "monster": "w5b6",
            "displayName": "Biggole Mole"
        }),
        new DeathNoteMobBase(64, <DeathNoteMobModel>{
            "world": 5,
            "position": 11,
            "monster": "w5c1",
            "displayName": "Crawler"
        }),
        new DeathNoteMobBase(65, <DeathNoteMobModel>{
            "world": 5,
            "position": 12,
            "monster": "w5c2",
            "displayName": "Tremor Wurm"
        }),
        new DeathNoteMobBase(66, <DeathNoteMobModel>{
            "world": 6,
            "position": 0,
            "monster": "w6a1",
            "displayName": "Sprout Spirit"
        }),
        new DeathNoteMobBase(67, <DeathNoteMobModel>{
            "world": 6,
            "position": 1,
            "monster": "w6a2",
            "displayName": "Ricecake"
        }),
        new DeathNoteMobBase(68, <DeathNoteMobModel>{
            "world": 6,
            "position": 2,
            "monster": "w6a3",
            "displayName": "River Spirit"
        }),
        new DeathNoteMobBase(69, <DeathNoteMobModel>{
            "world": 6,
            "position": 3,
            "monster": "w6a4",
            "displayName": "Baby Troll"
        }),
        new DeathNoteMobBase(70, <DeathNoteMobModel>{
            "world": 6,
            "position": 4,
            "monster": "w6a5",
            "displayName": "Woodlin Spirit"
        }),
        new DeathNoteMobBase(71, <DeathNoteMobModel>{
            "world": 6,
            "position": 5,
            "monster": "w6b1",
            "displayName": "Bamboo Spirit"
        }),
        new DeathNoteMobBase(72, <DeathNoteMobModel>{
            "world": 6,
            "position": 6,
            "monster": "w6b2",
            "displayName": "Lantern Spirit"
        }),
        new DeathNoteMobBase(73, <DeathNoteMobModel>{
            "world": 6,
            "position": 7,
            "monster": "w6b3",
            "displayName": "Mama Troll"
        }),
        new DeathNoteMobBase(74, <DeathNoteMobModel>{
            "world": 6,
            "position": 8,
            "monster": "w6b4",
            "displayName": "Leek Spirit"
        }),
        new DeathNoteMobBase(75, <DeathNoteMobModel>{
            "world": 6,
            "position": 9,
            "monster": "w6c1",
            "displayName": "Ceramic Spirit"
        }),
        new DeathNoteMobBase(76, <DeathNoteMobModel>{
            "world": 6,
            "position": 10,
            "monster": "w6c2",
            "displayName": "Skydoggie Spirit"
        }),
        new DeathNoteMobBase(77, <DeathNoteMobModel>{
            "world": 6,
            "position": 11,
            "monster": "w6d1",
            "displayName": "Royal Egg"
        }),
        new DeathNoteMobBase(78, <DeathNoteMobModel>{
            "world": 6,
            "position": 12,
            "monster": "w6d2",
            "displayName": "Minichief Spirit"
        }),
        new DeathNoteMobBase(79, <DeathNoteMobModel>{
            "world": 6,
            "position": 13,
            "monster": "w6d3",
            "displayName": "Samurai Guardian"
        }),
        new DeathNoteMobBase(80, <DeathNoteMobModel>{
            "world": 7,
            "position": 0,
            "monster": "w7a1",
            "displayName": "Equinox Broadbass"
        }),
        new DeathNoteMobBase(81, <DeathNoteMobModel>{
            "world": 7,
            "position": 1,
            "monster": "w7a2",
            "displayName": "Doodlefish"
        }),
        new DeathNoteMobBase(82, <DeathNoteMobModel>{
            "world": 7,
            "position": 2,
            "monster": "w7a3",
            "displayName": "Eamsy Earl"
        }),
        new DeathNoteMobBase(83, <DeathNoteMobModel>{
            "world": 7,
            "position": 3,
            "monster": "w7a4",
            "displayName": "Shellslug"
        }),
        new DeathNoteMobBase(84, <DeathNoteMobModel>{
            "world": 7,
            "position": 4,
            "monster": "w7a5",
            "displayName": "Balloonfish"
        }),
        new DeathNoteMobBase(85, <DeathNoteMobModel>{
            "world": 7,
            "position": 5,
            "monster": "w7a6",
            "displayName": "Noble Clam"
        }),
        new DeathNoteMobBase(86, <DeathNoteMobModel>{
            "world": 7,
            "position": 6,
            "monster": "w7a7",
            "displayName": "Litterfish"
        }),
        new DeathNoteMobBase(87, <DeathNoteMobModel>{
            "world": 7,
            "position": 7,
            "monster": "w7a8",
            "displayName": "Pufferblob"
        }),
        new DeathNoteMobBase(88, <DeathNoteMobModel>{
            "world": 7,
            "position": 8,
            "monster": "w7a9",
            "displayName": "Demonblub"
        }),
        new DeathNoteMobBase(89, <DeathNoteMobModel>{
            "world": 7,
            "position": 9,
            "monster": "w7a10",
            "displayName": "Spearfish"
        }),
        new DeathNoteMobBase(90, <DeathNoteMobModel>{
            "world": 7,
            "position": 10,
            "monster": "w7a11",
            "displayName": "Coralcave Crab"
        }),
        new DeathNoteMobBase(91, <DeathNoteMobModel>{
            "world": 7,
            "position": 11,
            "monster": "w7a12",
            "displayName": "Coralcave Guardian"
        }),
        new DeathNoteMobBase(92, <DeathNoteMobModel>{
            "world": 7,
            "position": 12,
            "monster": "w7b1",
            "displayName": "Trench Fish"
        }),
        new DeathNoteMobBase(93, <DeathNoteMobModel>{
            "world": 7,
            "position": 13,
            "monster": "w7b2",
            "displayName": "Boomy Mine"
        }),
        new DeathNoteMobBase(94, <DeathNoteMobModel>{
            "world": 7,
            "position": 14,
            "monster": "w7b3",
            "displayName": "Pirate Underling"
        }),
        new DeathNoteMobBase(95, <DeathNoteMobModel>{
            "world": 7,
            "position": 15,
            "monster": "w7b11",
            "displayName": "Pirate Deckhand"
        }),
        new DeathNoteMobBase(96, <DeathNoteMobModel>{
            "world": 7,
            "position": 16,
            "monster": "w7b12",
            "displayName": "Dreadnaught Captain"
        }),
        new DeathNoteMobBase(97, <DeathNoteMobModel>{
            "world": 7,
            "position": 17,
            "monster": "w7b4",
            "displayName": "Eggroll"
        }),
        new DeathNoteMobBase(98, <DeathNoteMobModel>{
            "world": 7,
            "position": 18,
            "monster": "w7b5",
            "displayName": "Jellofish"
        }),
        new DeathNoteMobBase(99, <DeathNoteMobModel>{
            "world": 7,
            "position": 19,
            "monster": "w7b6",
            "displayName": "Kelpfish"
        }),
        new DeathNoteMobBase(100, <DeathNoteMobModel>{
            "world": 7,
            "position": 20,
            "monster": "w7b7",
            "displayName": "Mantaray"
        }),
        new DeathNoteMobBase(101, <DeathNoteMobModel>{
            "world": 7,
            "position": 21,
            "monster": "w7b8",
            "displayName": "Glowfish"
        }),
        new DeathNoteMobBase(102, <DeathNoteMobModel>{
            "world": 7,
            "position": 22,
            "monster": "w7b9",
            "displayName": "Ancientfish"
        }),
        new DeathNoteMobBase(103, <DeathNoteMobModel>{
            "world": 7,
            "position": 23,
            "monster": "w7b10",
            "displayName": "Magni Pufferfin"
        })    
]
}
