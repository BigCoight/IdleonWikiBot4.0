import { PetStatModel } from '../model/petStatModel';

export class PetStatBase { constructor(public index: number, public data: PetStatModel) { } }



export const initPetStatRepo = () => {
    return [    
        new PetStatBase(0, <PetStatModel>{
            "petId": "mushG",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 1,
            "world": 0,
            "displayName": "Green Mushroom"
        }),
        new PetStatBase(1, <PetStatModel>{
            "petId": "Pet0",
            "baseGeneType": undefined,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 2,
            "world": 0,
            "displayName": "Squirrel"
        }),
        new PetStatBase(2, <PetStatModel>{
            "petId": "frogG",
            "baseGeneType": 1,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 3,
            "world": 0,
            "displayName": "Frog"
        }),
        new PetStatBase(3, <PetStatModel>{
            "petId": "beanG",
            "baseGeneType": 2,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 4,
            "world": 0,
            "displayName": "Bored Bean"
        }),
        new PetStatBase(4, <PetStatModel>{
            "petId": "mushR",
            "baseGeneType": 3,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 5,
            "world": 0,
            "displayName": "Red Mushroom"
        }),
        new PetStatBase(5, <PetStatModel>{
            "petId": "slimeG",
            "baseGeneType": 4,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 6,
            "world": 0,
            "displayName": "Slime"
        }),
        new PetStatBase(6, <PetStatModel>{
            "petId": "Pet1",
            "baseGeneType": undefined,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 8,
            "world": 0,
            "displayName": "Mr Pig"
        }),
        new PetStatBase(7, <PetStatModel>{
            "petId": "snakeG",
            "baseGeneType": 12,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 9,
            "world": 0,
            "displayName": "Baby Boa"
        }),
        new PetStatBase(8, <PetStatModel>{
            "petId": "carrotO",
            "baseGeneType": 12,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 11,
            "world": 0,
            "displayName": "Carrotman"
        }),
        new PetStatBase(9, <PetStatModel>{
            "petId": "goblinG",
            "baseGeneType": 12,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 13,
            "world": 0,
            "displayName": "Glublin"
        }),
        new PetStatBase(10, <PetStatModel>{
            "petId": "plank",
            "baseGeneType": 13,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 16,
            "world": 0,
            "displayName": "Wode Board"
        }),
        new PetStatBase(11, <PetStatModel>{
            "petId": "frogBIG",
            "baseGeneType": 13,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 19,
            "world": 0,
            "displayName": "Gigafrog"
        }),
        new PetStatBase(12, <PetStatModel>{
            "petId": "Pet2",
            "baseGeneType": 14,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 22,
            "world": 0,
            "displayName": "Wild Boar"
        }),
        new PetStatBase(13, <PetStatModel>{
            "petId": "branch",
            "baseGeneType": 14,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 28,
            "world": 0,
            "displayName": "Walking Stick"
        }),
        new PetStatBase(14, <PetStatModel>{
            "petId": "acorn",
            "baseGeneType": 15,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 33,
            "world": 0,
            "displayName": "Nutto"
        }),
        new PetStatBase(15, <PetStatModel>{
            "petId": "poopSmall",
            "baseGeneType": 15,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 38,
            "world": 0,
            "displayName": "Poop"
        }),
        new PetStatBase(16, <PetStatModel>{
            "petId": "ratB",
            "baseGeneType": undefined,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 44,
            "world": 0,
            "displayName": "Rat"
        }),
        new PetStatBase(17, <PetStatModel>{
            "petId": "jarSand",
            "baseGeneType": 16,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 7,
            "world": 1,
            "displayName": "Sandy Pot"
        }),
        new PetStatBase(18, <PetStatModel>{
            "petId": "mimicA",
            "baseGeneType": 16,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 10,
            "world": 1,
            "displayName": "Mimic"
        }),
        new PetStatBase(19, <PetStatModel>{
            "petId": "crabcake",
            "baseGeneType": 17,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 12,
            "world": 1,
            "displayName": "Crabcake"
        }),
        new PetStatBase(20, <PetStatModel>{
            "petId": "coconut",
            "baseGeneType": 18,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 14,
            "world": 1,
            "displayName": "Mafioso"
        }),
        new PetStatBase(21, <PetStatModel>{
            "petId": "Pet3",
            "baseGeneType": undefined,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 15,
            "world": 1,
            "displayName": "Mallay"
        }),
        new PetStatBase(22, <PetStatModel>{
            "petId": "sandcastle",
            "baseGeneType": 19,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 17,
            "world": 1,
            "displayName": "Sand Castle"
        }),
        new PetStatBase(23, <PetStatModel>{
            "petId": "pincermin",
            "baseGeneType": 19,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 18,
            "world": 1,
            "displayName": "Pincermin"
        }),
        new PetStatBase(24, <PetStatModel>{
            "petId": "potato",
            "baseGeneType": 20,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 19,
            "world": 1,
            "displayName": "Mashed Potato"
        }),
        new PetStatBase(25, <PetStatModel>{
            "petId": "steak",
            "baseGeneType": 18,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 20,
            "world": 1,
            "displayName": "Tyson"
        }),
        new PetStatBase(26, <PetStatModel>{
            "petId": "Pet4",
            "baseGeneType": undefined,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 24,
            "world": 1,
            "displayName": "Whale"
        }),
        new PetStatBase(27, <PetStatModel>{
            "petId": "moonman",
            "baseGeneType": 20,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 26,
            "world": 1,
            "displayName": "Moonmoon"
        }),
        new PetStatBase(28, <PetStatModel>{
            "petId": "sandgiant",
            "baseGeneType": 7,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 30,
            "world": 1,
            "displayName": "Sand Giant"
        }),
        new PetStatBase(29, <PetStatModel>{
            "petId": "snailZ",
            "baseGeneType": 7,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 35,
            "world": 1,
            "displayName": "Snelbie"
        }),
        new PetStatBase(30, <PetStatModel>{
            "petId": "shovelR",
            "baseGeneType": 7,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 46,
            "world": 1,
            "displayName": "Dig Doug"
        }),
        new PetStatBase(31, <PetStatModel>{
            "petId": "steakR",
            "baseGeneType": 7,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 53,
            "world": 1,
            "displayName": "Beefie"
        }),
        new PetStatBase(32, <PetStatModel>{
            "petId": "potatoB",
            "baseGeneType": 7,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 60,
            "world": 1,
            "displayName": "Crescent Spud"
        }),
        new PetStatBase(33, <PetStatModel>{
            "petId": "Pet5",
            "baseGeneType": undefined,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 62,
            "world": 1,
            "displayName": "Chippy"
        }),
        new PetStatBase(34, <PetStatModel>{
            "petId": "sheep",
            "baseGeneType": 7,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 21,
            "world": 2,
            "displayName": "Sheepie"
        }),
        new PetStatBase(35, <PetStatModel>{
            "petId": "flake",
            "baseGeneType": 8,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 23,
            "world": 2,
            "displayName": "Frost Flake"
        }),
        new PetStatBase(36, <PetStatModel>{
            "petId": "stache",
            "baseGeneType": 8,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 25,
            "world": 2,
            "displayName": "Sir Stache"
        }),
        new PetStatBase(37, <PetStatModel>{
            "petId": "skele",
            "baseGeneType": 9,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 27,
            "world": 2,
            "displayName": "Xylobone"
        }),
        new PetStatBase(38, <PetStatModel>{
            "petId": "Pet6",
            "baseGeneType": undefined,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 29,
            "world": 2,
            "displayName": "Bunny"
        }),
        new PetStatBase(39, <PetStatModel>{
            "petId": "bloque",
            "baseGeneType": 9,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 31,
            "world": 2,
            "displayName": "Bloque"
        }),
        new PetStatBase(40, <PetStatModel>{
            "petId": "mamoth",
            "baseGeneType": 10,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 32,
            "world": 2,
            "displayName": "Mamooth"
        }),
        new PetStatBase(41, <PetStatModel>{
            "petId": "snowball",
            "baseGeneType": 10,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 34,
            "world": 2,
            "displayName": "Snowman"
        }),
        new PetStatBase(42, <PetStatModel>{
            "petId": "penguin",
            "baseGeneType": 11,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 36,
            "world": 2,
            "displayName": "Penguin"
        }),
        new PetStatBase(43, <PetStatModel>{
            "petId": "thermostat",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 37,
            "world": 2,
            "displayName": "Thermister"
        }),
        new PetStatBase(44, <PetStatModel>{
            "petId": "glass",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 39,
            "world": 2,
            "displayName": "Quenchie"
        }),
        new PetStatBase(45, <PetStatModel>{
            "petId": "snakeB",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 40,
            "world": 2,
            "displayName": "Cryosnake"
        }),
        new PetStatBase(46, <PetStatModel>{
            "petId": "Pet7",
            "baseGeneType": undefined,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 43,
            "world": 2,
            "displayName": "Mechanical Mouse"
        }),
        new PetStatBase(47, <PetStatModel>{
            "petId": "speaker",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 51,
            "world": 2,
            "displayName": "Bop Box"
        }),
        new PetStatBase(48, <PetStatModel>{
            "petId": "eye",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 54,
            "world": 2,
            "displayName": "Neyeptune"
        }),
        new PetStatBase(49, <PetStatModel>{
            "petId": "ram",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 58,
            "world": 2,
            "displayName": "Dedotated Ram"
        }),
        new PetStatBase(50, <PetStatModel>{
            "petId": "skele2",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 61,
            "world": 2,
            "displayName": "Bloodbone"
        }),
        new PetStatBase(51, <PetStatModel>{
            "petId": "Pet8",
            "baseGeneType": undefined,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 64,
            "world": 2,
            "displayName": "Panda"
        }),
        new PetStatBase(52, <PetStatModel>{
            "petId": "mushP",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 38,
            "world": 3,
            "displayName": "Purp Mushroom"
        }),
        new PetStatBase(53, <PetStatModel>{
            "petId": "w4a2",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 41,
            "world": 3,
            "displayName": "TV"
        }),
        new PetStatBase(54, <PetStatModel>{
            "petId": "w4a3",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 42,
            "world": 3,
            "displayName": "Donut"
        }),
        new PetStatBase(55, <PetStatModel>{
            "petId": "demonP",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 45,
            "world": 3,
            "displayName": "Demon Genie"
        }),
        new PetStatBase(56, <PetStatModel>{
            "petId": "w4b1",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 47,
            "world": 3,
            "displayName": "Flying Worm"
        }),
        new PetStatBase(57, <PetStatModel>{
            "petId": "Pet9",
            "baseGeneType": undefined,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 48,
            "world": 3,
            "displayName": "Dog"
        }),
        new PetStatBase(58, <PetStatModel>{
            "petId": "w4b2",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 49,
            "world": 3,
            "displayName": "Soda Can"
        }),
        new PetStatBase(59, <PetStatModel>{
            "petId": "w4b3",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 50,
            "world": 3,
            "displayName": "Gelatinous Cuboid"
        }),
        new PetStatBase(60, <PetStatModel>{
            "petId": "w4b4",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 52,
            "world": 3,
            "displayName": "Choccie"
        }),
        new PetStatBase(61, <PetStatModel>{
            "petId": "w4b5",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 55,
            "world": 3,
            "displayName": "Biggole Wurm"
        }),
        new PetStatBase(62, <PetStatModel>{
            "petId": "Pet10",
            "baseGeneType": undefined,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 56,
            "world": 3,
            "displayName": "Cool Bird"
        }),
        new PetStatBase(63, <PetStatModel>{
            "petId": "w4c1",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 57,
            "world": 3,
            "displayName": "Clammie"
        }),
        new PetStatBase(64, <PetStatModel>{
            "petId": "w4c2",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 59,
            "world": 3,
            "displayName": "Octodar"
        }),
        new PetStatBase(65, <PetStatModel>{
            "petId": "w4c3",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 63,
            "world": 3,
            "displayName": "Flombeige"
        }),
        new PetStatBase(66, <PetStatModel>{
            "petId": "w4c4",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 65,
            "world": 3,
            "displayName": "Stilted Seeker"
        }),
        new PetStatBase(67, <PetStatModel>{
            "petId": "Pet11",
            "baseGeneType": undefined,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 66,
            "world": 3,
            "displayName": "Hedgehog"
        }),
        new PetStatBase(68, <PetStatModel>{
            "petId": "_",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 10,
            "world": 4,
            "displayName": undefined
        }),
        new PetStatBase(69, <PetStatModel>{
            "petId": "_",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 10,
            "world": 5,
            "displayName": undefined
        }),
        new PetStatBase(70, <PetStatModel>{
            "petId": "_",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 10,
            "world": 6,
            "displayName": undefined
        }),
        new PetStatBase(71, <PetStatModel>{
            "petId": "_",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 10,
            "world": 7,
            "displayName": undefined
        })    
]
}
