import { BreedingPetStatModel } from '../model/breedingPetStatModel';

export class BreedingPetStatBase { constructor(public index: number, public data: BreedingPetStatModel) { } }



export const initBreedingPetStatRepo = () => {
    return [    
        new BreedingPetStatBase(0, <BreedingPetStatModel>{
            "petId": "mushG",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 1,
            "world": 0,
            "displayName": "Green Mushroom"
        }),
        new BreedingPetStatBase(1, <BreedingPetStatModel>{
            "petId": "Pet0",
            "baseGeneType": undefined,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 2,
            "world": 0,
            "displayName": "Squirrel"
        }),
        new BreedingPetStatBase(2, <BreedingPetStatModel>{
            "petId": "frogG",
            "baseGeneType": 1,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 3,
            "world": 0,
            "displayName": "Frog"
        }),
        new BreedingPetStatBase(3, <BreedingPetStatModel>{
            "petId": "beanG",
            "baseGeneType": 2,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 4,
            "world": 0,
            "displayName": "Bored Bean"
        }),
        new BreedingPetStatBase(4, <BreedingPetStatModel>{
            "petId": "mushR",
            "baseGeneType": 3,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 5,
            "world": 0,
            "displayName": "Red Mushroom"
        }),
        new BreedingPetStatBase(5, <BreedingPetStatModel>{
            "petId": "slimeG",
            "baseGeneType": 4,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 6,
            "world": 0,
            "displayName": "Slime"
        }),
        new BreedingPetStatBase(6, <BreedingPetStatModel>{
            "petId": "Pet1",
            "baseGeneType": undefined,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 8,
            "world": 0,
            "displayName": "Mr Pig"
        }),
        new BreedingPetStatBase(7, <BreedingPetStatModel>{
            "petId": "snakeG",
            "baseGeneType": 12,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 9,
            "world": 0,
            "displayName": "Baby Boa"
        }),
        new BreedingPetStatBase(8, <BreedingPetStatModel>{
            "petId": "carrotO",
            "baseGeneType": 12,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 11,
            "world": 0,
            "displayName": "Carrotman"
        }),
        new BreedingPetStatBase(9, <BreedingPetStatModel>{
            "petId": "goblinG",
            "baseGeneType": 12,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 13,
            "world": 0,
            "displayName": "Glublin"
        }),
        new BreedingPetStatBase(10, <BreedingPetStatModel>{
            "petId": "plank",
            "baseGeneType": 13,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 16,
            "world": 0,
            "displayName": "Wode Board"
        }),
        new BreedingPetStatBase(11, <BreedingPetStatModel>{
            "petId": "frogBIG",
            "baseGeneType": 13,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 19,
            "world": 0,
            "displayName": "Gigafrog"
        }),
        new BreedingPetStatBase(12, <BreedingPetStatModel>{
            "petId": "Pet2",
            "baseGeneType": 14,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 22,
            "world": 0,
            "displayName": "Wild Boar"
        }),
        new BreedingPetStatBase(13, <BreedingPetStatModel>{
            "petId": "branch",
            "baseGeneType": 14,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 28,
            "world": 0,
            "displayName": "Walking Stick"
        }),
        new BreedingPetStatBase(14, <BreedingPetStatModel>{
            "petId": "acorn",
            "baseGeneType": 15,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 33,
            "world": 0,
            "displayName": "Nutto"
        }),
        new BreedingPetStatBase(15, <BreedingPetStatModel>{
            "petId": "poopSmall",
            "baseGeneType": 15,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 38,
            "world": 0,
            "displayName": "Poop"
        }),
        new BreedingPetStatBase(16, <BreedingPetStatModel>{
            "petId": "ratB",
            "baseGeneType": undefined,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 44,
            "world": 0,
            "displayName": "Rat"
        }),
        new BreedingPetStatBase(17, <BreedingPetStatModel>{
            "petId": "jarSand",
            "baseGeneType": 16,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 7,
            "world": 1,
            "displayName": "Sandy Pot"
        }),
        new BreedingPetStatBase(18, <BreedingPetStatModel>{
            "petId": "mimicA",
            "baseGeneType": 16,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 10,
            "world": 1,
            "displayName": "Mimic"
        }),
        new BreedingPetStatBase(19, <BreedingPetStatModel>{
            "petId": "crabcake",
            "baseGeneType": 17,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 12,
            "world": 1,
            "displayName": "Crabcake"
        }),
        new BreedingPetStatBase(20, <BreedingPetStatModel>{
            "petId": "coconut",
            "baseGeneType": 18,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 14,
            "world": 1,
            "displayName": "Mafioso"
        }),
        new BreedingPetStatBase(21, <BreedingPetStatModel>{
            "petId": "Pet3",
            "baseGeneType": undefined,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 15,
            "world": 1,
            "displayName": "Mallay"
        }),
        new BreedingPetStatBase(22, <BreedingPetStatModel>{
            "petId": "sandcastle",
            "baseGeneType": 19,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 17,
            "world": 1,
            "displayName": "Sand Castle"
        }),
        new BreedingPetStatBase(23, <BreedingPetStatModel>{
            "petId": "pincermin",
            "baseGeneType": 19,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 18,
            "world": 1,
            "displayName": "Pincermin"
        }),
        new BreedingPetStatBase(24, <BreedingPetStatModel>{
            "petId": "potato",
            "baseGeneType": 20,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 19,
            "world": 1,
            "displayName": "Mashed Potato"
        }),
        new BreedingPetStatBase(25, <BreedingPetStatModel>{
            "petId": "steak",
            "baseGeneType": 18,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 20,
            "world": 1,
            "displayName": "Tyson"
        }),
        new BreedingPetStatBase(26, <BreedingPetStatModel>{
            "petId": "Pet4",
            "baseGeneType": undefined,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 24,
            "world": 1,
            "displayName": "Whale"
        }),
        new BreedingPetStatBase(27, <BreedingPetStatModel>{
            "petId": "moonman",
            "baseGeneType": 20,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 26,
            "world": 1,
            "displayName": "Moonmoon"
        }),
        new BreedingPetStatBase(28, <BreedingPetStatModel>{
            "petId": "sandgiant",
            "baseGeneType": 7,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 30,
            "world": 1,
            "displayName": "Sand Giant"
        }),
        new BreedingPetStatBase(29, <BreedingPetStatModel>{
            "petId": "snailZ",
            "baseGeneType": 7,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 35,
            "world": 1,
            "displayName": "Snelbie"
        }),
        new BreedingPetStatBase(30, <BreedingPetStatModel>{
            "petId": "shovelR",
            "baseGeneType": 7,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 46,
            "world": 1,
            "displayName": "Dig Doug"
        }),
        new BreedingPetStatBase(31, <BreedingPetStatModel>{
            "petId": "steakR",
            "baseGeneType": 7,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 53,
            "world": 1,
            "displayName": "Beefie"
        }),
        new BreedingPetStatBase(32, <BreedingPetStatModel>{
            "petId": "potatoB",
            "baseGeneType": 7,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 60,
            "world": 1,
            "displayName": "Crescent Spud"
        }),
        new BreedingPetStatBase(33, <BreedingPetStatModel>{
            "petId": "Pet5",
            "baseGeneType": undefined,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 62,
            "world": 1,
            "displayName": "Chippy"
        }),
        new BreedingPetStatBase(34, <BreedingPetStatModel>{
            "petId": "sheep",
            "baseGeneType": 7,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 21,
            "world": 2,
            "displayName": "Sheepie"
        }),
        new BreedingPetStatBase(35, <BreedingPetStatModel>{
            "petId": "flake",
            "baseGeneType": 8,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 23,
            "world": 2,
            "displayName": "Frost Flake"
        }),
        new BreedingPetStatBase(36, <BreedingPetStatModel>{
            "petId": "stache",
            "baseGeneType": 8,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 25,
            "world": 2,
            "displayName": "Sir Stache"
        }),
        new BreedingPetStatBase(37, <BreedingPetStatModel>{
            "petId": "skele",
            "baseGeneType": 9,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 27,
            "world": 2,
            "displayName": "Xylobone"
        }),
        new BreedingPetStatBase(38, <BreedingPetStatModel>{
            "petId": "Pet6",
            "baseGeneType": undefined,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 29,
            "world": 2,
            "displayName": "Bunny"
        }),
        new BreedingPetStatBase(39, <BreedingPetStatModel>{
            "petId": "bloque",
            "baseGeneType": 9,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 31,
            "world": 2,
            "displayName": "Bloque"
        }),
        new BreedingPetStatBase(40, <BreedingPetStatModel>{
            "petId": "mamoth",
            "baseGeneType": 10,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 32,
            "world": 2,
            "displayName": "Mamooth"
        }),
        new BreedingPetStatBase(41, <BreedingPetStatModel>{
            "petId": "snowball",
            "baseGeneType": 10,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 34,
            "world": 2,
            "displayName": "Snowman"
        }),
        new BreedingPetStatBase(42, <BreedingPetStatModel>{
            "petId": "penguin",
            "baseGeneType": 11,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 36,
            "world": 2,
            "displayName": "Penguin"
        }),
        new BreedingPetStatBase(43, <BreedingPetStatModel>{
            "petId": "thermostat",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 37,
            "world": 2,
            "displayName": "Thermister"
        }),
        new BreedingPetStatBase(44, <BreedingPetStatModel>{
            "petId": "glass",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 39,
            "world": 2,
            "displayName": "Quenchie"
        }),
        new BreedingPetStatBase(45, <BreedingPetStatModel>{
            "petId": "snakeB",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 40,
            "world": 2,
            "displayName": "Cryosnake"
        }),
        new BreedingPetStatBase(46, <BreedingPetStatModel>{
            "petId": "Pet7",
            "baseGeneType": undefined,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 43,
            "world": 2,
            "displayName": "Mechanical Mouse"
        }),
        new BreedingPetStatBase(47, <BreedingPetStatModel>{
            "petId": "speaker",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 51,
            "world": 2,
            "displayName": "Bop Box"
        }),
        new BreedingPetStatBase(48, <BreedingPetStatModel>{
            "petId": "eye",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 54,
            "world": 2,
            "displayName": "Neyeptune"
        }),
        new BreedingPetStatBase(49, <BreedingPetStatModel>{
            "petId": "ram",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 58,
            "world": 2,
            "displayName": "Dedotated Ram"
        }),
        new BreedingPetStatBase(50, <BreedingPetStatModel>{
            "petId": "skele2",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 61,
            "world": 2,
            "displayName": "Bloodbone"
        }),
        new BreedingPetStatBase(51, <BreedingPetStatModel>{
            "petId": "Pet8",
            "baseGeneType": undefined,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 64,
            "world": 2,
            "displayName": "Panda"
        }),
        new BreedingPetStatBase(52, <BreedingPetStatModel>{
            "petId": "mushP",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 38,
            "world": 3,
            "displayName": "Purp Mushroom"
        }),
        new BreedingPetStatBase(53, <BreedingPetStatModel>{
            "petId": "w4a2",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 41,
            "world": 3,
            "displayName": "TV"
        }),
        new BreedingPetStatBase(54, <BreedingPetStatModel>{
            "petId": "w4a3",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 42,
            "world": 3,
            "displayName": "Donut"
        }),
        new BreedingPetStatBase(55, <BreedingPetStatModel>{
            "petId": "demonP",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 45,
            "world": 3,
            "displayName": "Demon Genie"
        }),
        new BreedingPetStatBase(56, <BreedingPetStatModel>{
            "petId": "w4b1",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 47,
            "world": 3,
            "displayName": "Flying Worm"
        }),
        new BreedingPetStatBase(57, <BreedingPetStatModel>{
            "petId": "Pet9",
            "baseGeneType": undefined,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 48,
            "world": 3,
            "displayName": "Dog"
        }),
        new BreedingPetStatBase(58, <BreedingPetStatModel>{
            "petId": "w4b2",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 49,
            "world": 3,
            "displayName": "Soda Can"
        }),
        new BreedingPetStatBase(59, <BreedingPetStatModel>{
            "petId": "w4b3",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 50,
            "world": 3,
            "displayName": "Gelatinous Cuboid"
        }),
        new BreedingPetStatBase(60, <BreedingPetStatModel>{
            "petId": "w4b4",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 52,
            "world": 3,
            "displayName": "Choccie"
        }),
        new BreedingPetStatBase(61, <BreedingPetStatModel>{
            "petId": "w4b5",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 55,
            "world": 3,
            "displayName": "Biggole Wurm"
        }),
        new BreedingPetStatBase(62, <BreedingPetStatModel>{
            "petId": "Pet10",
            "baseGeneType": undefined,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 56,
            "world": 3,
            "displayName": "Cool Bird"
        }),
        new BreedingPetStatBase(63, <BreedingPetStatModel>{
            "petId": "w4c1",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 57,
            "world": 3,
            "displayName": "Clammie"
        }),
        new BreedingPetStatBase(64, <BreedingPetStatModel>{
            "petId": "w4c2",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 59,
            "world": 3,
            "displayName": "Octodar"
        }),
        new BreedingPetStatBase(65, <BreedingPetStatModel>{
            "petId": "w4c3",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 63,
            "world": 3,
            "displayName": "Flombeige"
        }),
        new BreedingPetStatBase(66, <BreedingPetStatModel>{
            "petId": "w4c4",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 65,
            "world": 3,
            "displayName": "Stilted Seeker"
        }),
        new BreedingPetStatBase(67, <BreedingPetStatModel>{
            "petId": "Pet11",
            "baseGeneType": undefined,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 66,
            "world": 3,
            "displayName": "Hedgehog"
        }),
        new BreedingPetStatBase(68, <BreedingPetStatModel>{
            "petId": "_",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 10,
            "world": 4,
            "displayName": undefined
        }),
        new BreedingPetStatBase(69, <BreedingPetStatModel>{
            "petId": "_",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 10,
            "world": 5,
            "displayName": undefined
        }),
        new BreedingPetStatBase(70, <BreedingPetStatModel>{
            "petId": "_",
            "baseGeneType": 0,
            "filler1": 2,
            "filler2": 10,
            "filler3": 3,
            "unlockOrder": 10,
            "world": 6,
            "displayName": undefined
        }),
        new BreedingPetStatBase(71, <BreedingPetStatModel>{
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
