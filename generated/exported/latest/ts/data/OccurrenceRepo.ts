import { OccurrenceModel } from '../model/occurrenceModel';

export class OccurrenceBase { constructor(public index: number, public data: OccurrenceModel) { } }



export const initOccurrenceRepo = () => {
    return [    
        new OccurrenceBase(0, <OccurrenceModel>{
            "name": "Bored Tree",
            "x1": 1,
            "x2": 14,
            "x3": 553,
            "x4": 484,
            "x5": 1,
            "x6": 1,
            "description": "Found in World 1, where boredom meets bean"
        }),
        new OccurrenceBase(1, <OccurrenceModel>{
            "name": "Shopping Oyseter",
            "x1": 3,
            "x2": 300,
            "x3": 1462,
            "x4": 795,
            "x5": 2,
            "x6": 30,
            "description": "Found in World 7 town, inscribed with a four letter word"
        }),
        new OccurrenceBase(2, <OccurrenceModel>{
            "name": "Bridge Plank",
            "x1": 5,
            "x2": 51,
            "x3": 658,
            "x4": 342,
            "x5": 3,
            "x6": 50,
            "description": "Found in World 2, the only wood pieces east of the Town"
        }),
        new OccurrenceBase(3, <OccurrenceModel>{
            "name": "Carrot Patch",
            "x1": 6,
            "x2": 24,
            "x3": 1173,
            "x4": 355,
            "x5": 4,
            "x6": 60,
            "description": "Found in World 1, they grow long and orange with a tuft of green"
        }),
        new OccurrenceBase(4, <OccurrenceModel>{
            "name": "Salty Seawebs",
            "x1": 8,
            "x2": 301,
            "x3": 993,
            "x4": 708,
            "x5": 5,
            "x6": 70,
            "description": "Found in World 7, spun in a cave by a spider you'll never see"
        }),
        new OccurrenceBase(5, <OccurrenceModel>{
            "name": "Dogbone Tombstone",
            "x1": 10,
            "x2": 27,
            "x3": 551,
            "x4": 337,
            "x5": 6,
            "x6": 75,
            "description": "Found in World 1, the final resting place of a poor villager"
        }),
        new OccurrenceBase(6, <OccurrenceModel>{
            "name": "Ominous Signage",
            "x1": 11,
            "x2": 19,
            "x3": 46,
            "x4": 632,
            "x5": 8,
            "x6": 80,
            "description": "Found in World 1, pointing you in the right direction to find Amarok"
        }),
        new OccurrenceBase(7, <OccurrenceModel>{
            "name": "Canyon Pointerino",
            "x1": 13,
            "x2": 59,
            "x3": 611,
            "x4": 458,
            "x5": 5,
            "x6": 82,
            "description": "Found in World 2, one of many arrows leading you to a secret platform"
        }),
        new OccurrenceBase(8, <OccurrenceModel>{
            "name": "Corange Coral",
            "x1": 15,
            "x2": 302,
            "x3": 1325,
            "x4": 406,
            "x5": 5,
            "x6": 85,
            "description": "Found in World 7, growing among the doodlefish"
        }),
        new OccurrenceBase(9, <OccurrenceModel>{
            "name": "Oasis Erosion",
            "x1": 17,
            "x2": 73,
            "x3": 585,
            "x4": 415,
            "x5": 5,
            "x6": 90,
            "description": "Found in World 2, these waters are home of the much beloved Poppy"
        }),
        new OccurrenceBase(10, <OccurrenceModel>{
            "name": "Barnacle Brothers",
            "x1": 20,
            "x2": 304,
            "x3": 298,
            "x4": 581,
            "x5": 5,
            "x6": 92,
            "description": "Found in World 7, covered in a sludge of either snail or slug origin"
        }),
        new OccurrenceBase(11, <OccurrenceModel>{
            "name": "Green Shallowrock",
            "x1": 22,
            "x2": 303,
            "x3": 278,
            "x4": 661,
            "x5": 5,
            "x6": 93,
            "description": "Found in World 7, growing among the seaweed and stubble of the shallow waters"
        }),
        new OccurrenceBase(12, <OccurrenceModel>{
            "name": "Broken Spacerocks",
            "x1": 24,
            "x2": 154,
            "x3": 450,
            "x4": 199,
            "x5": 5,
            "x6": 93,
            "description": "Found in World 4, the only broken platform among many walkable ones"
        }),
        new OccurrenceBase(13, <OccurrenceModel>{
            "name": "Meenie Cactus",
            "x1": 27,
            "x2": 69,
            "x3": 102,
            "x4": 335,
            "x5": 5,
            "x6": 94,
            "description": "Found in World 2, next to the tomb of the late great King"
        }),
        new OccurrenceBase(14, <OccurrenceModel>{
            "name": "Coraltree Branch",
            "x1": 30,
            "x2": 305,
            "x3": 155,
            "x4": 345,
            "x5": 5,
            "x6": 95,
            "description": "Found in World 7, growing unbelieveably larger than any other coral"
        }),
        new OccurrenceBase(15, <OccurrenceModel>{
            "name": "Useless Anchor",
            "x1": 31,
            "x2": 61,
            "x3": 590,
            "x4": 169,
            "x5": 5,
            "x6": 95,
            "description": "Found in World 2, sitting atop the board while yearning to be below the waves"
        }),
        new OccurrenceBase(16, <OccurrenceModel>{
            "name": "Oboe Coral Trio",
            "x1": 34,
            "x2": 308,
            "x3": 1117,
            "x4": 744,
            "x5": 5,
            "x6": 96,
            "description": "Found in World 7, half way up your climb to Pinpoint Summit"
        }),
        new OccurrenceBase(17, <OccurrenceModel>{
            "name": "Spadespire",
            "x1": 37,
            "x2": 70,
            "x3": 670,
            "x4": 563,
            "x5": 5,
            "x6": 96,
            "description": "Found in World 2, at the enterance of Snakenhotep's Crypt"
        }),
        new OccurrenceBase(18, <OccurrenceModel>{
            "name": "Seaswept Ruins",
            "x1": 40,
            "x2": 307,
            "x3": 316,
            "x4": 173,
            "x5": 5,
            "x6": 97,
            "description": "Found in World 7, sitting crumbled and defeated under the watchful gaze of Billroy"
        }),
        new OccurrenceBase(19, <OccurrenceModel>{
            "name": "Tetrino Stones",
            "x1": 42,
            "x2": 65,
            "x3": 1061,
            "x4": 200,
            "x5": 5,
            "x6": 97,
            "description": "Found in World 2, gaming scholars still debate these which sit atop the pyramid"
        }),
        new OccurrenceBase(20, <OccurrenceModel>{
            "name": "Stalagtite",
            "x1": 45,
            "x2": 118,
            "x3": 696,
            "x4": 159,
            "x5": 5,
            "x6": 97,
            "description": "Found in World 3, tucked away in an igloo where nobody goes no more"
        }),
        new OccurrenceBase(21, <OccurrenceModel>{
            "name": "OG Secret Rock",
            "x1": 48,
            "x2": 64,
            "x3": 222,
            "x4": 577,
            "x5": 5,
            "x6": 98,
            "description": "Found in World 2, it's the only rock that just feels out of place"
        }),
        new OccurrenceBase(22, <OccurrenceModel>{
            "name": "Happy Piggy",
            "x1": 50,
            "x2": 157,
            "x3": 476,
            "x4": 249,
            "x5": 5,
            "x6": 98,
            "description": "Found in World 4, where the party never ends"
        }),
        new OccurrenceBase(23, <OccurrenceModel>{
            "name": "Treeception",
            "x1": 52,
            "x2": 18,
            "x3": 327,
            "x4": 508,
            "x5": 5,
            "x6": 99,
            "description": "Found in World 1, you'll find this tree within, well, another tree"
        }),
        new OccurrenceBase(24, <OccurrenceModel>{
            "name": "Keymaster",
            "x1": 55,
            "x2": 12,
            "x3": 729,
            "x4": 797,
            "x5": 5,
            "x6": 100,
            "description": "Found in World 1, they're the long forgotten character of a long forgotten game"
        }),
        new OccurrenceBase(25, <OccurrenceModel>{
            "name": "Space Drip",
            "x1": 57,
            "x2": 159,
            "x3": 1297,
            "x4": 267,
            "x5": 5,
            "x6": 100,
            "description": "Found in World 4, flowing from one region into another"
        }),
        new OccurrenceBase(26, <OccurrenceModel>{
            "name": "Coralcave Coral",
            "x1": 60,
            "x2": 311,
            "x3": 1278,
            "x4": 447,
            "x5": 5,
            "x6": 100,
            "description": "Found in World 7, at the outskirts of a crustacean kingdom"
        }),
        new OccurrenceBase(27, <OccurrenceModel>{
            "name": "Unblinking Eye",
            "x1": 63,
            "x2": 163,
            "x3": 453,
            "x4": 410,
            "x5": 5,
            "x6": 100,
            "description": "Found in World 4, with a gaze that's unbreakable and unmistakable"
        }),
        new OccurrenceBase(28, <OccurrenceModel>{
            "name": "Monster Decoy",
            "x1": 66,
            "x2": 315,
            "x3": 604,
            "x4": 365,
            "x5": 5,
            "x6": 101,
            "description": "Found in World 7, it looks like a monster but aint no monster of mine"
        }),
        new OccurrenceBase(29, <OccurrenceModel>{
            "name": "Standard Stump",
            "x1": 70,
            "x2": 16,
            "x3": 271,
            "x4": 366,
            "x5": 5,
            "x6": 101,
            "description": "Found in World 1, surrounded by sludge and slime"
        }),
        new OccurrenceBase(30, <OccurrenceModel>{
            "name": "Big Ol Reef",
            "x1": 72,
            "x2": 309,
            "x3": 320,
            "x4": 892,
            "x5": 5,
            "x6": 101,
            "description": "Found in World 7, sitting off to the left on your final steps to the Summit"
        }),
        new OccurrenceBase(31, <OccurrenceModel>{
            "name": "Oasis Palm",
            "x1": 74,
            "x2": 53,
            "x3": 500,
            "x4": 222,
            "x5": 5,
            "x6": 101,
            "description": "Found in World 2, the oasis sitting just beyond it's palmy leaves"
        }),
        new OccurrenceBase(32, <OccurrenceModel>{
            "name": "Stalagmite",
            "x1": 76,
            "x2": 110,
            "x3": 749,
            "x4": 570,
            "x5": 5,
            "x6": 102,
            "description": "Found in World 3, clear as glass and cold as ice"
        }),
        new OccurrenceBase(33, <OccurrenceModel>{
            "name": "Rope Lamp",
            "x1": 78,
            "x2": 62,
            "x3": 233,
            "x4": 256,
            "x5": 5,
            "x6": 102,
            "description": "Found in World 2, lighting the way and holding the path further into the desert"
        }),
        new OccurrenceBase(34, <OccurrenceModel>{
            "name": "Unremarkable Rock",
            "x1": 80,
            "x2": 312,
            "x3": 500,
            "x4": 783,
            "x5": 5,
            "x6": 102,
            "description": "Found in World 7, surrounded by what was once the most fearsome foe in the ocean"
        }),
        new OccurrenceBase(35, <OccurrenceModel>{
            "name": "Standard Mine",
            "x1": 82,
            "x2": 316,
            "x3": 439,
            "x4": 481,
            "x5": 5,
            "x6": 103,
            "description": "Found in World 7, just one floating disaster waiting to happen"
        }),
        new OccurrenceBase(36, <OccurrenceModel>{
            "name": "Ancient Chainrope",
            "x1": 84,
            "x2": 11,
            "x3": 544,
            "x4": 543,
            "x5": 5,
            "x6": 103,
            "description": "Found in World 1, it leads down to a path that never existed"
        }),
        new OccurrenceBase(37, <OccurrenceModel>{
            "name": "Birchtree Bitty",
            "x1": 87,
            "x2": 17,
            "x3": 496,
            "x4": 260,
            "x5": 5,
            "x6": 104,
            "description": "Found in World 1, where houses walk"
        }),
        new OccurrenceBase(38, <OccurrenceModel>{
            "name": "Unreachable Grate",
            "x1": 90,
            "x2": 15,
            "x3": 843,
            "x4": 966,
            "x5": 5,
            "x6": 104,
            "description": "Found in World 1, just a few dirty bars that'll never be broken"
        }),
        new OccurrenceBase(39, <OccurrenceModel>{
            "name": "Genuine Deadwood",
            "x1": 92,
            "x2": 26,
            "x3": 223,
            "x4": 341,
            "x5": 5,
            "x6": 104,
            "description": "Found in World 1, it twists and turns looking for even a slimmer of sunlight"
        }),
        new OccurrenceBase(40, <OccurrenceModel>{
            "name": "Rifty Crystals",
            "x1": 94,
            "x2": 166,
            "x3": 643,
            "x4": 378,
            "x5": 5,
            "x6": 105,
            "description": "Found in World 4, just waiting to change colour once again"
        }),
        new OccurrenceBase(41, <OccurrenceModel>{
            "name": "Pirate Flag",
            "x1": 97,
            "x2": 316,
            "x3": 1744,
            "x4": 287,
            "x5": 5,
            "x6": 105,
            "description": "Found in World 7, a sign to many that their sailing days are about to end"
        }),
        new OccurrenceBase(42, <OccurrenceModel>{
            "name": "Happy Tree",
            "x1": 100,
            "x2": 1,
            "x3": 763,
            "x4": 274,
            "x5": 5,
            "x6": 105,
            "description": "Found in World 1, where the adventure began all those years ago"
        }),
        new OccurrenceBase(43, <OccurrenceModel>{
            "name": "Name",
            "x1": 200,
            "x2": 317,
            "x3": 328,
            "x4": 693,
            "x5": 5,
            "x6": 0,
            "description": "Found in World 7,"
        }),
        new OccurrenceBase(44, <OccurrenceModel>{
            "name": "Name",
            "x1": 200,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(45, <OccurrenceModel>{
            "name": "Name",
            "x1": 200,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(46, <OccurrenceModel>{
            "name": "Name",
            "x1": 200,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(47, <OccurrenceModel>{
            "name": "Name",
            "x1": 200,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(48, <OccurrenceModel>{
            "name": "Name",
            "x1": 200,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(49, <OccurrenceModel>{
            "name": "Name",
            "x1": 200,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(50, <OccurrenceModel>{
            "name": "Name",
            "x1": 200,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(51, <OccurrenceModel>{
            "name": "Name",
            "x1": 200,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(52, <OccurrenceModel>{
            "name": "Name",
            "x1": 200,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(53, <OccurrenceModel>{
            "name": "Name",
            "x1": 200,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(54, <OccurrenceModel>{
            "name": "Name",
            "x1": 200,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(55, <OccurrenceModel>{
            "name": "Name",
            "x1": 200,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(56, <OccurrenceModel>{
            "name": "Name",
            "x1": 200,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(57, <OccurrenceModel>{
            "name": "Name",
            "x1": 111,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(58, <OccurrenceModel>{
            "name": "Name",
            "x1": 113,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(59, <OccurrenceModel>{
            "name": "Name",
            "x1": 114,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(60, <OccurrenceModel>{
            "name": "Name",
            "x1": 116,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(61, <OccurrenceModel>{
            "name": "Name",
            "x1": 118,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(62, <OccurrenceModel>{
            "name": "Name",
            "x1": 120,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(63, <OccurrenceModel>{
            "name": "Name",
            "x1": 123,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(64, <OccurrenceModel>{
            "name": "Name",
            "x1": 126,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(65, <OccurrenceModel>{
            "name": "Name",
            "x1": 128,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(66, <OccurrenceModel>{
            "name": "Name",
            "x1": 130,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(67, <OccurrenceModel>{
            "name": "Name",
            "x1": 131,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(68, <OccurrenceModel>{
            "name": "Name",
            "x1": 133,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(69, <OccurrenceModel>{
            "name": "Name",
            "x1": 134,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(70, <OccurrenceModel>{
            "name": "Name",
            "x1": 136,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(71, <OccurrenceModel>{
            "name": "Name",
            "x1": 138,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(72, <OccurrenceModel>{
            "name": "Name",
            "x1": 140,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(73, <OccurrenceModel>{
            "name": "Name",
            "x1": 141,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(74, <OccurrenceModel>{
            "name": "Name",
            "x1": 143,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(75, <OccurrenceModel>{
            "name": "Name",
            "x1": 146,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(76, <OccurrenceModel>{
            "name": "Name",
            "x1": 148,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(77, <OccurrenceModel>{
            "name": "Name",
            "x1": 150,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(78, <OccurrenceModel>{
            "name": "Name",
            "x1": 170,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        }),
        new OccurrenceBase(79, <OccurrenceModel>{
            "name": "Name",
            "x1": 200,
            "x2": 1,
            "x3": 300,
            "x4": 200,
            "x5": 5,
            "x6": 0,
            "description": "desc"
        })    
]
}
