import { GameText } from '../model/gameText';
import { RiftMonsterModel } from '../model/riftMonsterModel';

export class RiftMonsterBase { constructor(public index: number, public data: RiftMonsterModel) { } }



export const initRiftMonsterRepo = () => {
    return [    
        new RiftMonsterBase(0, <RiftMonsterModel>{
            "index": 0,
            "monster": "slimeG",
            "hue": 80,
            "displayName": new GameText("Slime")
        }),
        new RiftMonsterBase(1, <RiftMonsterModel>{
            "index": 1,
            "monster": "frogG",
            "hue": 80,
            "displayName": new GameText("Frog")
        }),
        new RiftMonsterBase(2, <RiftMonsterModel>{
            "index": 2,
            "monster": "crabcakeB",
            "hue": 10,
            "displayName": new GameText("Mr_Blueberry")
        }),
        new RiftMonsterBase(3, <RiftMonsterModel>{
            "index": 3,
            "monster": "potato",
            "hue": 170,
            "displayName": new GameText("Mashed_Potato")
        }),
        new RiftMonsterBase(4, <RiftMonsterModel>{
            "index": 4,
            "monster": "rift1",
            "hue": 0,
            "displayName": new GameText("Rift_Spooker")
        }),
        new RiftMonsterBase(5, <RiftMonsterModel>{
            "index": 5,
            "monster": "bloque",
            "hue": 150,
            "displayName": new GameText("Bloque")
        }),
        new RiftMonsterBase(6, <RiftMonsterModel>{
            "index": 6,
            "monster": "glass",
            "hue": 150,
            "displayName": new GameText("Quenchie")
        }),
        new RiftMonsterBase(7, <RiftMonsterModel>{
            "index": 7,
            "monster": "snakeG",
            "hue": 270,
            "displayName": new GameText("Baby_Boa")
        }),
        new RiftMonsterBase(8, <RiftMonsterModel>{
            "index": 8,
            "monster": "w4b2",
            "hue": 90,
            "displayName": new GameText("Soda_Can")
        }),
        new RiftMonsterBase(9, <RiftMonsterModel>{
            "index": 9,
            "monster": "rift2",
            "hue": 0,
            "displayName": new GameText("Rift_Slug")
        }),
        new RiftMonsterBase(10, <RiftMonsterModel>{
            "index": 10,
            "monster": "mamoth",
            "hue": 90,
            "displayName": new GameText("Mamooth")
        }),
        new RiftMonsterBase(11, <RiftMonsterModel>{
            "index": 11,
            "monster": "w5a1",
            "hue": 215,
            "displayName": new GameText("Suggma")
        }),
        new RiftMonsterBase(12, <RiftMonsterModel>{
            "index": 12,
            "monster": "sandcastle",
            "hue": 210,
            "displayName": new GameText("Sand_Castle")
        }),
        new RiftMonsterBase(13, <RiftMonsterModel>{
            "index": 13,
            "monster": "frogBIG",
            "hue": 163,
            "displayName": new GameText("Gigafrog")
        }),
        new RiftMonsterBase(14, <RiftMonsterModel>{
            "index": 14,
            "monster": "rift1",
            "hue": 60,
            "displayName": new GameText("Rift_Spooker")
        }),
        new RiftMonsterBase(15, <RiftMonsterModel>{
            "index": 15,
            "monster": "jarSand",
            "hue": 80,
            "displayName": new GameText("Sandy_Pot")
        }),
        new RiftMonsterBase(16, <RiftMonsterModel>{
            "index": 16,
            "monster": "flake",
            "hue": 300,
            "displayName": new GameText("Frost_Flake")
        }),
        new RiftMonsterBase(17, <RiftMonsterModel>{
            "index": 17,
            "monster": "w4c2",
            "hue": 220,
            "displayName": new GameText("Octodar")
        }),
        new RiftMonsterBase(18, <RiftMonsterModel>{
            "index": 18,
            "monster": "eye",
            "hue": 260,
            "displayName": new GameText("Neyeptune")
        }),
        new RiftMonsterBase(19, <RiftMonsterModel>{
            "index": 19,
            "monster": "rift3",
            "hue": 0,
            "displayName": new GameText("Rift_Jocund")
        }),
        new RiftMonsterBase(20, <RiftMonsterModel>{
            "index": 20,
            "monster": "w5b1",
            "hue": 280,
            "displayName": new GameText("Molti")
        }),
        new RiftMonsterBase(21, <RiftMonsterModel>{
            "index": 21,
            "monster": "sheepB",
            "hue": 0,
            "displayName": new GameText("Floofie")
        }),
        new RiftMonsterBase(22, <RiftMonsterModel>{
            "index": 22,
            "monster": "moonman",
            "hue": 250,
            "displayName": new GameText("Moonmoon")
        }),
        new RiftMonsterBase(23, <RiftMonsterModel>{
            "index": 23,
            "monster": "carrotO",
            "hue": 270,
            "displayName": new GameText("Carrotman")
        }),
        new RiftMonsterBase(24, <RiftMonsterModel>{
            "index": 24,
            "monster": "rift2",
            "hue": 290,
            "displayName": new GameText("Rift_Slug")
        }),
        new RiftMonsterBase(25, <RiftMonsterModel>{
            "index": 25,
            "monster": "w4c1",
            "hue": 70,
            "displayName": new GameText("Clammie")
        }),
        new RiftMonsterBase(26, <RiftMonsterModel>{
            "index": 26,
            "monster": "beanG",
            "hue": 255,
            "displayName": new GameText("Bored_Bean")
        }),
        new RiftMonsterBase(27, <RiftMonsterModel>{
            "index": 27,
            "monster": "snowball",
            "hue": 155,
            "displayName": new GameText("Snowman")
        }),
        new RiftMonsterBase(28, <RiftMonsterModel>{
            "index": 28,
            "monster": "sandgiant",
            "hue": 295,
            "displayName": new GameText("Sand_Giant")
        }),
        new RiftMonsterBase(29, <RiftMonsterModel>{
            "index": 29,
            "monster": "rift4",
            "hue": 0,
            "displayName": new GameText("Rift_Hivemind")
        }),
        new RiftMonsterBase(30, <RiftMonsterModel>{
            "index": 30,
            "monster": "mushG",
            "hue": 285,
            "displayName": new GameText("Green_Mushroom")
        }),
        new RiftMonsterBase(31, <RiftMonsterModel>{
            "index": 31,
            "monster": "snakeB",
            "hue": 210,
            "displayName": new GameText("Cryosnake")
        }),
        new RiftMonsterBase(32, <RiftMonsterModel>{
            "index": 32,
            "monster": "ram",
            "hue": 215,
            "displayName": new GameText("Dedotated_Ram")
        }),
        new RiftMonsterBase(33, <RiftMonsterModel>{
            "index": 33,
            "monster": "w4b3",
            "hue": 138,
            "displayName": new GameText("Gelatinous_Cuboid")
        }),
        new RiftMonsterBase(34, <RiftMonsterModel>{
            "index": 34,
            "monster": "rift1",
            "hue": 200,
            "displayName": new GameText("Rift_Spooker")
        }),
        new RiftMonsterBase(35, <RiftMonsterModel>{
            "index": 35,
            "monster": "coconut",
            "hue": 140,
            "displayName": new GameText("Mafioso")
        }),
        new RiftMonsterBase(36, <RiftMonsterModel>{
            "index": 36,
            "monster": "w5a4",
            "hue": 130,
            "displayName": new GameText("Cheese_Nub")
        }),
        new RiftMonsterBase(37, <RiftMonsterModel>{
            "index": 37,
            "monster": "w4b1",
            "hue": 250,
            "displayName": new GameText("Flying_Worm")
        }),
        new RiftMonsterBase(38, <RiftMonsterModel>{
            "index": 38,
            "monster": "w5b5",
            "hue": 136,
            "displayName": new GameText("Fire_Spirit")
        }),
        new RiftMonsterBase(39, <RiftMonsterModel>{
            "index": 39,
            "monster": "rift3",
            "hue": 20,
            "displayName": new GameText("Rift_Jocund")
        }),
        new RiftMonsterBase(40, <RiftMonsterModel>{
            "index": 40,
            "monster": "ghost",
            "hue": 0,
            "displayName": new GameText("Ghost")
        }),
        new RiftMonsterBase(41, <RiftMonsterModel>{
            "index": 41,
            "monster": "potatoB",
            "hue": 0,
            "displayName": new GameText("Crescent_Spud")
        }),
        new RiftMonsterBase(42, <RiftMonsterModel>{
            "index": 42,
            "monster": "penguin",
            "hue": 0,
            "displayName": new GameText("Penguin")
        }),
        new RiftMonsterBase(43, <RiftMonsterModel>{
            "index": 43,
            "monster": "w5c2",
            "hue": 0,
            "displayName": new GameText("Tremor_Wurm")
        }),
        new RiftMonsterBase(44, <RiftMonsterModel>{
            "index": 44,
            "monster": "rift5",
            "hue": 0,
            "displayName": new GameText("Rift_Stalker")
        }),
        new RiftMonsterBase(45, <RiftMonsterModel>{
            "index": 45,
            "monster": "w5b4",
            "hue": 170,
            "displayName": new GameText("Lampar")
        }),
        new RiftMonsterBase(46, <RiftMonsterModel>{
            "index": 46,
            "monster": "w5a5",
            "hue": 165,
            "displayName": new GameText("Stiltmole")
        }),
        new RiftMonsterBase(47, <RiftMonsterModel>{
            "index": 47,
            "monster": "w4b4",
            "hue": 260,
            "displayName": new GameText("Choccie")
        }),
        new RiftMonsterBase(48, <RiftMonsterModel>{
            "index": 48,
            "monster": "w4c4",
            "hue": 240,
            "displayName": new GameText("Stilted_Seeker")
        }),
        new RiftMonsterBase(49, <RiftMonsterModel>{
            "index": 49,
            "monster": "rift4",
            "hue": 200,
            "displayName": new GameText("Rift_Hivemind")
        }),
        new RiftMonsterBase(50, <RiftMonsterModel>{
            "index": 50,
            "monster": "w6a1",
            "hue": 0,
            "displayName": new GameText("Sprout_Spirit")
        }),
        new RiftMonsterBase(51, <RiftMonsterModel>{
            "index": 51,
            "monster": "w5a2",
            "hue": 125,
            "displayName": new GameText("Maccie")
        }),
        new RiftMonsterBase(52, <RiftMonsterModel>{
            "index": 52,
            "monster": "ratB",
            "hue": 30,
            "displayName": new GameText("Rat")
        }),
        new RiftMonsterBase(53, <RiftMonsterModel>{
            "index": 53,
            "monster": "frogG",
            "hue": 70,
            "displayName": new GameText("Frog")
        }),
        new RiftMonsterBase(54, <RiftMonsterModel>{
            "index": 54,
            "monster": "rift2",
            "hue": 150,
            "displayName": new GameText("Rift_Slug")
        }),
        new RiftMonsterBase(55, <RiftMonsterModel>{
            "index": 55,
            "monster": "w4a3",
            "hue": 210,
            "displayName": new GameText("Donut")
        }),
        new RiftMonsterBase(56, <RiftMonsterModel>{
            "index": 56,
            "monster": "w6a4",
            "hue": 240,
            "displayName": new GameText("Baby_Troll")
        }),
        new RiftMonsterBase(57, <RiftMonsterModel>{
            "index": 57,
            "monster": "w6a2",
            "hue": 320,
            "displayName": new GameText("Ricecake")
        }),
        new RiftMonsterBase(58, <RiftMonsterModel>{
            "index": 58,
            "monster": "w4c3",
            "hue": 175,
            "displayName": new GameText("Flombeige")
        }),
        new RiftMonsterBase(59, <RiftMonsterModel>{
            "index": 59,
            "monster": "rift1",
            "hue": 150,
            "displayName": new GameText("Rift_Spooker")
        }),
        new RiftMonsterBase(60, <RiftMonsterModel>{
            "index": 60,
            "monster": "w6a3",
            "hue": 100,
            "displayName": new GameText("River_Spirit")
        }),
        new RiftMonsterBase(61, <RiftMonsterModel>{
            "index": 61,
            "monster": "w5b2",
            "hue": 260,
            "displayName": new GameText("Purgatory_Stalker")
        }),
        new RiftMonsterBase(62, <RiftMonsterModel>{
            "index": 62,
            "monster": "w6b2",
            "hue": 240,
            "displayName": new GameText("Lantern_Spirit")
        }),
        new RiftMonsterBase(63, <RiftMonsterModel>{
            "index": 63,
            "monster": "w6b3",
            "hue": 200,
            "displayName": new GameText("Mama_Troll")
        }),
        new RiftMonsterBase(64, <RiftMonsterModel>{
            "index": 64,
            "monster": "rift3",
            "hue": 110,
            "displayName": new GameText("Rift_Jocund")
        }),
        new RiftMonsterBase(65, <RiftMonsterModel>{
            "index": 65,
            "monster": "w6b4",
            "hue": 50,
            "displayName": new GameText("Leek_Spirit")
        }),
        new RiftMonsterBase(66, <RiftMonsterModel>{
            "index": 66,
            "monster": "w6c1",
            "hue": 0,
            "displayName": new GameText("Ceramic_Spirit")
        }),
        new RiftMonsterBase(67, <RiftMonsterModel>{
            "index": 67,
            "monster": "w6c2",
            "hue": 0,
            "displayName": new GameText("Skydoggie_Spirit")
        }),
        new RiftMonsterBase(68, <RiftMonsterModel>{
            "index": 68,
            "monster": "w6d3",
            "hue": 0,
            "displayName": new GameText("Samurai_Guardian")
        }),
        new RiftMonsterBase(69, <RiftMonsterModel>{
            "index": 69,
            "monster": "rift5",
            "hue": 0,
            "displayName": new GameText("Rift_Stalker")
        })    
]
}
