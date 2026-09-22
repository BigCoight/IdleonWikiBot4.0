import { ColosseumEnemyModel } from '../model/colosseumEnemyModel';
import { ColosseumModel } from '../model/colosseumModel';

export class ColosseumBase { constructor(public index: number, public data: ColosseumModel) { } }



export const initColosseumRepo = () => {
    return [    
        new ColosseumBase(0, <ColosseumModel>{
            "name": "Dewdrop",
            "entryMap": 2,
            "entryNode": 14,
            "arenaMap": 36,
            "keyCost": 1,
            "infoX": 1071,
            "infoY": 53,
            "bronzeScore": 10000,
            "silverScore": 10000,
            "goldScore": 50000,
            "c1Node": 0,
            "c2Node": 1,
            "c3Node": 2,
            "c1X": 665,
            "c2X": 475,
            "c3X": 168,
            "waves": [
                [
                    {
                        "monster": "mushG",
                        "quantity": 6,
                        "platform": 4,
                        "baseScore": 250
                    }
                ],
                [
                    {
                        "monster": "frogG",
                        "quantity": 10,
                        "platform": 4,
                        "baseScore": 250
                    }
                ],
                [
                    {
                        "monster": "mushG",
                        "quantity": 6,
                        "platform": 2,
                        "baseScore": 250
                    },
                    {
                        "monster": "beanG",
                        "quantity": 10,
                        "platform": 4,
                        "baseScore": 250
                    }
                ],
                [
                    {
                        "monster": "frogG",
                        "quantity": 5,
                        "platform": 2,
                        "baseScore": 250
                    },
                    {
                        "monster": "beanG",
                        "quantity": 6,
                        "platform": 4,
                        "baseScore": 250
                    },
                    {
                        "monster": "slimeG",
                        "quantity": 10,
                        "platform": 4,
                        "baseScore": 250
                    }
                ],
                [
                    {
                        "monster": "slimeG",
                        "quantity": 25,
                        "platform": 4,
                        "baseScore": 250
                    }
                ],
                [
                    {
                        "monster": "snakeG",
                        "quantity": 12,
                        "platform": 4,
                        "baseScore": 250
                    },
                    {
                        "monster": "snakeG",
                        "quantity": 8,
                        "platform": 2,
                        "baseScore": 200
                    }
                ],
                [
                    {
                        "monster": "carrotO",
                        "quantity": 14,
                        "platform": 4,
                        "baseScore": 200
                    }
                ],
                [
                    {
                        "monster": "goblinG",
                        "quantity": 16,
                        "platform": 4,
                        "baseScore": 200
                    }
                ],
                [
                    {
                        "monster": "plank",
                        "quantity": 18,
                        "platform": 4,
                        "baseScore": 175
                    }
                ],
                [
                    {
                        "monster": "frogBIG",
                        "quantity": 12,
                        "platform": 4,
                        "baseScore": 175
                    },
                    {
                        "monster": "frogG",
                        "quantity": 10,
                        "platform": 4,
                        "baseScore": 150
                    },
                    {
                        "monster": "frogG",
                        "quantity": 10,
                        "platform": 2,
                        "baseScore": 480
                    },
                    {
                        "monster": "frogG",
                        "quantity": 8,
                        "platform": 1,
                        "baseScore": 650
                    }
                ],
                [
                    {
                        "monster": "branch",
                        "quantity": 14,
                        "platform": 4,
                        "baseScore": 250
                    },
                    {
                        "monster": "snakeG",
                        "quantity": 6,
                        "platform": 4,
                        "baseScore": 200
                    }
                ],
                [
                    {
                        "monster": "acorn",
                        "quantity": 16,
                        "platform": 4,
                        "baseScore": 230
                    }
                ],
                [
                    {
                        "monster": "poopSmall",
                        "quantity": 20,
                        "platform": 4,
                        "baseScore": 250
                    }
                ],
                [
                    {
                        "monster": "ratB",
                        "quantity": 15,
                        "platform": 4,
                        "baseScore": 175
                    },
                    {
                        "monster": "poopSmall",
                        "quantity": 4,
                        "platform": 4,
                        "baseScore": 200
                    },
                    {
                        "monster": "poopSmall",
                        "quantity": 7,
                        "platform": 2,
                        "baseScore": 200
                    }
                ],
                [
                    {
                        "monster": "branch",
                        "quantity": 12,
                        "platform": 4,
                        "baseScore": 150
                    },
                    {
                        "monster": "plank",
                        "quantity": 10,
                        "platform": 2,
                        "baseScore": 480
                    },
                    {
                        "monster": "mushR",
                        "quantity": 6,
                        "platform": 1,
                        "baseScore": 650
                    },
                    {
                        "monster": "babayaga",
                        "quantity": 1,
                        "platform": 4,
                        "baseScore": 250
                    }
                ]
            ]
        }),
        new ColosseumBase(1, <ColosseumModel>{
            "name": "Sandstone",
            "entryMap": 52,
            "entryNode": 11,
            "arenaMap": 68,
            "keyCost": 2,
            "infoX": 632,
            "infoY": 86,
            "bronzeScore": 25000,
            "silverScore": 60000,
            "goldScore": 125000,
            "c1Node": 0,
            "c2Node": 0,
            "c3Node": 3,
            "c1X": 475,
            "c2X": 256,
            "c3X": 190,
            "waves": [
                [
                    {
                        "monster": "jarSand",
                        "quantity": 6,
                        "platform": 0,
                        "baseScore": 500
                    }
                ],
                [
                    {
                        "monster": "mimicA",
                        "quantity": 8,
                        "platform": 0,
                        "baseScore": 500
                    }
                ],
                [
                    {
                        "monster": "jarSand",
                        "quantity": 8,
                        "platform": 3,
                        "baseScore": 250
                    },
                    {
                        "monster": "mimicA",
                        "quantity": 10,
                        "platform": 3,
                        "baseScore": 250
                    }
                ],
                [
                    {
                        "monster": "jarSand",
                        "quantity": 15,
                        "platform": 3,
                        "baseScore": 250
                    },
                    {
                        "monster": "jarSand",
                        "quantity": 4,
                        "platform": 0,
                        "baseScore": 250
                    }
                ],
                [
                    {
                        "monster": "crabcake",
                        "quantity": 18,
                        "platform": 3,
                        "baseScore": 250
                    },
                    {
                        "monster": "mimicA",
                        "quantity": 8,
                        "platform": 3,
                        "baseScore": 250
                    }
                ],
                [
                    {
                        "monster": "coconut",
                        "quantity": 12,
                        "platform": 3,
                        "baseScore": 250
                    }
                ],
                [
                    {
                        "monster": "sandcastle",
                        "quantity": 16,
                        "platform": 3,
                        "baseScore": 200
                    },
                    {
                        "monster": "coconut",
                        "quantity": 8,
                        "platform": 0,
                        "baseScore": 500
                    }
                ],
                [
                    {
                        "monster": "shovelR",
                        "quantity": 17,
                        "platform": 3,
                        "baseScore": 200
                    }
                ],
                [
                    {
                        "monster": "pincermin",
                        "quantity": 18,
                        "platform": 3,
                        "baseScore": 175
                    }
                ],
                [
                    {
                        "monster": "potato",
                        "quantity": 20,
                        "platform": 3,
                        "baseScore": 175
                    },
                    {
                        "monster": "pincermin",
                        "quantity": 10,
                        "platform": 0,
                        "baseScore": 500
                    },
                    {
                        "monster": "sandcastle",
                        "quantity": 7,
                        "platform": 0,
                        "baseScore": 500
                    }
                ],
                [
                    {
                        "monster": "steak",
                        "quantity": 14,
                        "platform": 3,
                        "baseScore": 250
                    }
                ],
                [
                    {
                        "monster": "moonman",
                        "quantity": 16,
                        "platform": 3,
                        "baseScore": 230
                    },
                    {
                        "monster": "steak",
                        "quantity": 7,
                        "platform": 0,
                        "baseScore": 230
                    }
                ],
                [
                    {
                        "monster": "sandgiant",
                        "quantity": 28,
                        "platform": 3,
                        "baseScore": 250
                    }
                ],
                [
                    {
                        "monster": "snailZ",
                        "quantity": 18,
                        "platform": 3,
                        "baseScore": 175
                    },
                    {
                        "monster": "moonman",
                        "quantity": 6,
                        "platform": 3,
                        "baseScore": 200
                    }
                ],
                [
                    {
                        "monster": "snailZ",
                        "quantity": 12,
                        "platform": 0,
                        "baseScore": 500
                    },
                    {
                        "monster": "sandgiant",
                        "quantity": 7,
                        "platform": 3,
                        "baseScore": 150
                    },
                    {
                        "monster": "moonman",
                        "quantity": 5,
                        "platform": 3,
                        "baseScore": 400
                    },
                    {
                        "monster": "babaHour",
                        "quantity": 1,
                        "platform": 3,
                        "baseScore": 250
                    }
                ]
            ]
        }),
        new ColosseumBase(2, <ColosseumModel>{
            "name": "Chillsnap",
            "entryMap": 103,
            "entryNode": 9,
            "arenaMap": 115,
            "keyCost": 3,
            "infoX": 584,
            "infoY": 355,
            "bronzeScore": 50000,
            "silverScore": 125000,
            "goldScore": 300000,
            "c1Node": 0,
            "c2Node": 0,
            "c3Node": 1,
            "c1X": 50,
            "c2X": 375,
            "c3X": 708,
            "waves": [
                [
                    {
                        "monster": "sheep",
                        "quantity": 8,
                        "platform": 3,
                        "baseScore": 465
                    }
                ],
                [
                    {
                        "monster": "flake",
                        "quantity": 10,
                        "platform": 3,
                        "baseScore": 405
                    }
                ],
                [
                    {
                        "monster": "sheep",
                        "quantity": 8,
                        "platform": 3,
                        "baseScore": 705
                    },
                    {
                        "monster": "flake",
                        "quantity": 10,
                        "platform": 3,
                        "baseScore": 250
                    },
                    {
                        "monster": "rockS",
                        "quantity": 1,
                        "platform": 1,
                        "baseScore": 750
                    }
                ],
                [
                    {
                        "monster": "sheep",
                        "quantity": 5,
                        "platform": 4,
                        "baseScore": 500
                    },
                    {
                        "monster": "flake",
                        "quantity": 4,
                        "platform": 4,
                        "baseScore": 700
                    },
                    {
                        "monster": "stache",
                        "quantity": 9,
                        "platform": 3,
                        "baseScore": 230
                    }
                ],
                [
                    {
                        "monster": "bloque",
                        "quantity": 25,
                        "platform": 3,
                        "baseScore": 230
                    },
                    {
                        "monster": "rockS",
                        "quantity": 1,
                        "platform": 1,
                        "baseScore": 750
                    }
                ],
                [
                    {
                        "monster": "bloque",
                        "quantity": 8,
                        "platform": 0,
                        "baseScore": 300
                    },
                    {
                        "monster": "mamoth",
                        "quantity": 10,
                        "platform": 3,
                        "baseScore": 500
                    }
                ],
                [
                    {
                        "monster": "snowball",
                        "quantity": 14,
                        "platform": 3,
                        "baseScore": 400
                    },
                    {
                        "monster": "snowball",
                        "quantity": 10,
                        "platform": 4,
                        "baseScore": 500
                    },
                    {
                        "monster": "rockS",
                        "quantity": 1,
                        "platform": 1,
                        "baseScore": 750
                    }
                ],
                [
                    {
                        "monster": "penguin",
                        "quantity": 17,
                        "platform": 3,
                        "baseScore": 500
                    },
                    {
                        "monster": "mamoth",
                        "quantity": 10,
                        "platform": 0,
                        "baseScore": 300
                    }
                ],
                [
                    {
                        "monster": "thermostat",
                        "quantity": 20,
                        "platform": 4,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "thermostat",
                        "quantity": 14,
                        "platform": 3,
                        "baseScore": 400
                    },
                    {
                        "monster": "penguin",
                        "quantity": 8,
                        "platform": 3,
                        "baseScore": 600
                    },
                    {
                        "monster": "snowball",
                        "quantity": 6,
                        "platform": 0,
                        "baseScore": 200
                    },
                    {
                        "monster": "rockS",
                        "quantity": 1,
                        "platform": 1,
                        "baseScore": 750
                    }
                ],
                [
                    {
                        "monster": "glass",
                        "quantity": 14,
                        "platform": 3,
                        "baseScore": 400
                    },
                    {
                        "monster": "rockS",
                        "quantity": 1,
                        "platform": 1,
                        "baseScore": 750
                    }
                ],
                [
                    {
                        "monster": "snakeB",
                        "quantity": 11,
                        "platform": 3,
                        "baseScore": 300
                    },
                    {
                        "monster": "snakeB",
                        "quantity": 8,
                        "platform": 0,
                        "baseScore": 200
                    },
                    {
                        "monster": "rockS",
                        "quantity": 1,
                        "platform": 1,
                        "baseScore": 750
                    }
                ],
                [
                    {
                        "monster": "speaker",
                        "quantity": 10,
                        "platform": 3,
                        "baseScore": 200
                    },
                    {
                        "monster": "speaker",
                        "quantity": 10,
                        "platform": 0,
                        "baseScore": 300
                    },
                    {
                        "monster": "speaker",
                        "quantity": 10,
                        "platform": 3,
                        "baseScore": 700
                    }
                ],
                [
                    {
                        "monster": "eye",
                        "quantity": 20,
                        "platform": 3,
                        "baseScore": 500
                    },
                    {
                        "monster": "snakeB",
                        "quantity": 5,
                        "platform": 3,
                        "baseScore": 300
                    },
                    {
                        "monster": "snakeB",
                        "quantity": 5,
                        "platform": 3,
                        "baseScore": 700
                    },
                    {
                        "monster": "rockS",
                        "quantity": 1,
                        "platform": 1,
                        "baseScore": 750
                    }
                ],
                [
                    {
                        "monster": "eye",
                        "quantity": 4,
                        "platform": 3,
                        "baseScore": 330
                    },
                    {
                        "monster": "eye",
                        "quantity": 4,
                        "platform": 3,
                        "baseScore": 470
                    },
                    {
                        "monster": "speaker",
                        "quantity": 4,
                        "platform": 3,
                        "baseScore": 520
                    },
                    {
                        "monster": "speaker",
                        "quantity": 4,
                        "platform": 3,
                        "baseScore": 280
                    },
                    {
                        "monster": "glass",
                        "quantity": 5,
                        "platform": 0,
                        "baseScore": 200
                    },
                    {
                        "monster": "glass",
                        "quantity": 5,
                        "platform": 4,
                        "baseScore": 400
                    },
                    {
                        "monster": "mini3a",
                        "quantity": 1,
                        "platform": 3,
                        "baseScore": 400
                    }
                ]
            ]
        }),
        new ColosseumBase(3, <ColosseumModel>{
            "name": "Astro",
            "entryMap": 152,
            "entryNode": 13,
            "arenaMap": 164,
            "keyCost": 6,
            "infoX": 662,
            "infoY": 380,
            "bronzeScore": 125000,
            "silverScore": 325000,
            "goldScore": 650000,
            "c1Node": 0,
            "c2Node": 0,
            "c3Node": 0,
            "c1X": 300,
            "c2X": 700,
            "c3X": 950,
            "waves": [
                [
                    {
                        "monster": "mushP",
                        "quantity": 8,
                        "platform": 0,
                        "baseScore": 665
                    }
                ],
                [
                    {
                        "monster": "w4a2",
                        "quantity": 8,
                        "platform": 0,
                        "baseScore": 665
                    }
                ],
                [
                    {
                        "monster": "mushP",
                        "quantity": 4,
                        "platform": 0,
                        "baseScore": 465
                    },
                    {
                        "monster": "w4a2",
                        "quantity": 8,
                        "platform": 0,
                        "baseScore": 965
                    }
                ],
                [
                    {
                        "monster": "w4a3",
                        "quantity": 10,
                        "platform": 0,
                        "baseScore": 665
                    }
                ],
                [
                    {
                        "monster": "w4a2",
                        "quantity": 10,
                        "platform": 0,
                        "baseScore": 665
                    },
                    {
                        "monster": "w4a3",
                        "quantity": 10,
                        "platform": 0,
                        "baseScore": 665
                    },
                    {
                        "monster": "demonP",
                        "quantity": 15,
                        "platform": 0,
                        "baseScore": 865
                    }
                ],
                [
                    {
                        "monster": "w4b1",
                        "quantity": 12,
                        "platform": 0,
                        "baseScore": 665
                    }
                ],
                [
                    {
                        "monster": "w4b2",
                        "quantity": 14,
                        "platform": 0,
                        "baseScore": 765
                    },
                    {
                        "monster": "w4b1",
                        "quantity": 8,
                        "platform": 0,
                        "baseScore": 465
                    }
                ],
                [
                    {
                        "monster": "w4b3",
                        "quantity": 16,
                        "platform": 0,
                        "baseScore": 665
                    }
                ],
                [
                    {
                        "monster": "w4b4",
                        "quantity": 12,
                        "platform": 0,
                        "baseScore": 665
                    },
                    {
                        "monster": "w4b2",
                        "quantity": 8,
                        "platform": 0,
                        "baseScore": 665
                    },
                    {
                        "monster": "w4b1",
                        "quantity": 6,
                        "platform": 0,
                        "baseScore": 665
                    }
                ],
                [
                    {
                        "monster": "w4b5",
                        "quantity": 20,
                        "platform": 0,
                        "baseScore": 665
                    }
                ],
                [
                    {
                        "monster": "w4c1",
                        "quantity": 10,
                        "platform": 0,
                        "baseScore": 665
                    }
                ],
                [
                    {
                        "monster": "w4c2",
                        "quantity": 17,
                        "platform": 0,
                        "baseScore": 665
                    }
                ],
                [
                    {
                        "monster": "w4c3",
                        "quantity": 13,
                        "platform": 0,
                        "baseScore": 755
                    },
                    {
                        "monster": "w4c1",
                        "quantity": 6,
                        "platform": 0,
                        "baseScore": 465
                    }
                ],
                [
                    {
                        "monster": "w4c4",
                        "quantity": 8,
                        "platform": 0,
                        "baseScore": 665
                    }
                ],
                [
                    {
                        "monster": "w4c3",
                        "quantity": 13,
                        "platform": 0,
                        "baseScore": 465
                    },
                    {
                        "monster": "w4c2",
                        "quantity": 6,
                        "platform": 0,
                        "baseScore": 865
                    },
                    {
                        "monster": "w4c4",
                        "quantity": 20,
                        "platform": 0,
                        "baseScore": 665
                    },
                    {
                        "monster": "mini4a",
                        "quantity": 1,
                        "platform": 0,
                        "baseScore": 700
                    }
                ]
            ]
        }),
        new ColosseumBase(4, <ColosseumModel>{
            "name": "Molten",
            "entryMap": 202,
            "entryNode": 10,
            "arenaMap": 215,
            "keyCost": 10,
            "infoX": 103,
            "infoY": 10,
            "bronzeScore": 800000,
            "silverScore": 3000000,
            "goldScore": 7000000,
            "c1Node": 1,
            "c2Node": 1,
            "c3Node": 2,
            "c1X": 900,
            "c2X": 1020,
            "c3X": 400,
            "waves": [
                [
                    {
                        "monster": "w5a1",
                        "quantity": 8,
                        "platform": 1,
                        "baseScore": 973
                    },
                    {
                        "monster": "w5a1",
                        "quantity": 14,
                        "platform": 2,
                        "baseScore": 592
                    }
                ],
                [
                    {
                        "monster": "w5a1",
                        "quantity": 13,
                        "platform": 0,
                        "baseScore": 1245
                    }
                ],
                [
                    {
                        "monster": "w5a1",
                        "quantity": 10,
                        "platform": 3,
                        "baseScore": 261
                    },
                    {
                        "monster": "w5a1",
                        "quantity": 15,
                        "platform": 2,
                        "baseScore": 592
                    }
                ],
                [
                    {
                        "monster": "w5a1",
                        "quantity": 20,
                        "platform": 2,
                        "baseScore": 592
                    }
                ],
                [
                    {
                        "monster": "w5a1",
                        "quantity": 5,
                        "platform": 0,
                        "baseScore": 1245
                    },
                    {
                        "monster": "w5a1",
                        "quantity": 8,
                        "platform": 1,
                        "baseScore": 973
                    },
                    {
                        "monster": "w5a1",
                        "quantity": 10,
                        "platform": 2,
                        "baseScore": 592
                    },
                    {
                        "monster": "w5a1",
                        "quantity": 8,
                        "platform": 3,
                        "baseScore": 261
                    }
                ],
                [
                    {
                        "monster": "w5a2",
                        "quantity": 8,
                        "platform": 1,
                        "baseScore": 973
                    },
                    {
                        "monster": "w5a2",
                        "quantity": 14,
                        "platform": 2,
                        "baseScore": 592
                    }
                ],
                [
                    {
                        "monster": "w5a2",
                        "quantity": 20,
                        "platform": 2,
                        "baseScore": 592
                    }
                ],
                [
                    {
                        "monster": "w5a2",
                        "quantity": 13,
                        "platform": 0,
                        "baseScore": 1245
                    }
                ],
                [
                    {
                        "monster": "w5a2",
                        "quantity": 10,
                        "platform": 3,
                        "baseScore": 261
                    },
                    {
                        "monster": "w5a2",
                        "quantity": 15,
                        "platform": 2,
                        "baseScore": 592
                    }
                ],
                [
                    {
                        "monster": "w5a2",
                        "quantity": 5,
                        "platform": 0,
                        "baseScore": 1245
                    },
                    {
                        "monster": "w5a2",
                        "quantity": 8,
                        "platform": 1,
                        "baseScore": 973
                    },
                    {
                        "monster": "w5a2",
                        "quantity": 10,
                        "platform": 2,
                        "baseScore": 592
                    },
                    {
                        "monster": "w5a2",
                        "quantity": 8,
                        "platform": 3,
                        "baseScore": 261
                    }
                ],
                [
                    {
                        "monster": "w5a3",
                        "quantity": 8,
                        "platform": 1,
                        "baseScore": 973
                    },
                    {
                        "monster": "w5a3",
                        "quantity": 14,
                        "platform": 2,
                        "baseScore": 592
                    }
                ],
                [
                    {
                        "monster": "w5a3",
                        "quantity": 13,
                        "platform": 0,
                        "baseScore": 1245
                    }
                ],
                [
                    {
                        "monster": "w5a3",
                        "quantity": 10,
                        "platform": 3,
                        "baseScore": 261
                    },
                    {
                        "monster": "w5a3",
                        "quantity": 15,
                        "platform": 2,
                        "baseScore": 592
                    }
                ],
                [
                    {
                        "monster": "w5a3",
                        "quantity": 20,
                        "platform": 2,
                        "baseScore": 592
                    }
                ],
                [
                    {
                        "monster": "w5a3",
                        "quantity": 5,
                        "platform": 0,
                        "baseScore": 1245
                    },
                    {
                        "monster": "w5a3",
                        "quantity": 8,
                        "platform": 1,
                        "baseScore": 973
                    },
                    {
                        "monster": "w5a3",
                        "quantity": 10,
                        "platform": 2,
                        "baseScore": 592
                    },
                    {
                        "monster": "w5a3",
                        "quantity": 8,
                        "platform": 3,
                        "baseScore": 261
                    }
                ],
                [
                    {
                        "monster": "w5a4",
                        "quantity": 8,
                        "platform": 1,
                        "baseScore": 973
                    },
                    {
                        "monster": "w5a4",
                        "quantity": 14,
                        "platform": 2,
                        "baseScore": 592
                    }
                ],
                [
                    {
                        "monster": "w5a4",
                        "quantity": 13,
                        "platform": 0,
                        "baseScore": 1245
                    }
                ],
                [
                    {
                        "monster": "w5a4",
                        "quantity": 10,
                        "platform": 3,
                        "baseScore": 261
                    },
                    {
                        "monster": "w5a4",
                        "quantity": 15,
                        "platform": 2,
                        "baseScore": 592
                    }
                ],
                [
                    {
                        "monster": "w5a4",
                        "quantity": 20,
                        "platform": 2,
                        "baseScore": 592
                    }
                ],
                [
                    {
                        "monster": "w5a4",
                        "quantity": 5,
                        "platform": 0,
                        "baseScore": 1245
                    },
                    {
                        "monster": "w5a4",
                        "quantity": 8,
                        "platform": 1,
                        "baseScore": 973
                    },
                    {
                        "monster": "w5a4",
                        "quantity": 10,
                        "platform": 2,
                        "baseScore": 592
                    },
                    {
                        "monster": "w5a4",
                        "quantity": 8,
                        "platform": 3,
                        "baseScore": 261
                    }
                ],
                [
                    {
                        "monster": "w5a5",
                        "quantity": 13,
                        "platform": 0,
                        "baseScore": 1245
                    }
                ],
                [
                    {
                        "monster": "w5a5",
                        "quantity": 8,
                        "platform": 1,
                        "baseScore": 973
                    },
                    {
                        "monster": "w5a5",
                        "quantity": 14,
                        "platform": 2,
                        "baseScore": 592
                    }
                ],
                [
                    {
                        "monster": "w5a5",
                        "quantity": 10,
                        "platform": 3,
                        "baseScore": 261
                    },
                    {
                        "monster": "w5a5",
                        "quantity": 15,
                        "platform": 2,
                        "baseScore": 592
                    }
                ],
                [
                    {
                        "monster": "w5a5",
                        "quantity": 20,
                        "platform": 2,
                        "baseScore": 592
                    }
                ],
                [
                    {
                        "monster": "w5a1",
                        "quantity": 5,
                        "platform": 0,
                        "baseScore": 1245
                    },
                    {
                        "monster": "w5a2",
                        "quantity": 8,
                        "platform": 1,
                        "baseScore": 973
                    },
                    {
                        "monster": "w5a4",
                        "quantity": 8,
                        "platform": 1,
                        "baseScore": 973
                    },
                    {
                        "monster": "w5a3",
                        "quantity": 10,
                        "platform": 2,
                        "baseScore": 592
                    },
                    {
                        "monster": "w5a5",
                        "quantity": 10,
                        "platform": 2,
                        "baseScore": 592
                    },
                    {
                        "monster": "w5a4",
                        "quantity": 8,
                        "platform": 3,
                        "baseScore": 261
                    },
                    {
                        "monster": "mini5a",
                        "quantity": 1,
                        "platform": 2,
                        "baseScore": 592
                    }
                ]
            ]
        }),
        new ColosseumBase(5, <ColosseumModel>{
            "name": "Whimsical",
            "entryMap": 252,
            "entryNode": 9,
            "arenaMap": 265,
            "keyCost": 30,
            "infoX": 139,
            "infoY": 536,
            "bronzeScore": 5000000,
            "silverScore": 20000000,
            "goldScore": 40000000,
            "c1Node": 0,
            "c2Node": 1,
            "c3Node": 2,
            "c1X": 590,
            "c2X": 470,
            "c3X": 400,
            "waves": [
                [
                    {
                        "monster": "w6a1",
                        "quantity": 8,
                        "platform": 1,
                        "baseScore": 600
                    },
                    {
                        "monster": "w6a1",
                        "quantity": 14,
                        "platform": 2,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a1",
                        "quantity": 13,
                        "platform": 0,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a1",
                        "quantity": 10,
                        "platform": 2,
                        "baseScore": 600
                    },
                    {
                        "monster": "w6a1",
                        "quantity": 15,
                        "platform": 1,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a1",
                        "quantity": 20,
                        "platform": 2,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a1",
                        "quantity": 5,
                        "platform": 0,
                        "baseScore": 600
                    },
                    {
                        "monster": "w6a1",
                        "quantity": 8,
                        "platform": 1,
                        "baseScore": 600
                    },
                    {
                        "monster": "w6a1",
                        "quantity": 10,
                        "platform": 2,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a2",
                        "quantity": 8,
                        "platform": 1,
                        "baseScore": 600
                    },
                    {
                        "monster": "w6a2",
                        "quantity": 14,
                        "platform": 2,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a2",
                        "quantity": 13,
                        "platform": 0,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a2",
                        "quantity": 10,
                        "platform": 2,
                        "baseScore": 600
                    },
                    {
                        "monster": "w6a2",
                        "quantity": 15,
                        "platform": 1,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a2",
                        "quantity": 20,
                        "platform": 2,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a2",
                        "quantity": 5,
                        "platform": 0,
                        "baseScore": 600
                    },
                    {
                        "monster": "w6a2",
                        "quantity": 8,
                        "platform": 1,
                        "baseScore": 600
                    },
                    {
                        "monster": "w6a2",
                        "quantity": 10,
                        "platform": 2,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a3",
                        "quantity": 15,
                        "platform": 2,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a3",
                        "quantity": 13,
                        "platform": 2,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a3",
                        "quantity": 10,
                        "platform": 1,
                        "baseScore": 600
                    },
                    {
                        "monster": "w6a3",
                        "quantity": 15,
                        "platform": 2,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a3",
                        "quantity": 20,
                        "platform": 2,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a3",
                        "quantity": 15,
                        "platform": 2,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a1",
                        "quantity": 15,
                        "platform": 0,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a1",
                        "quantity": 13,
                        "platform": 0,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a1",
                        "quantity": 10,
                        "platform": 1,
                        "baseScore": 600
                    },
                    {
                        "monster": "w6a1",
                        "quantity": 15,
                        "platform": 0,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a1",
                        "quantity": 20,
                        "platform": 0,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a1",
                        "quantity": 15,
                        "platform": 0,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a2",
                        "quantity": 15,
                        "platform": 1,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a2",
                        "quantity": 13,
                        "platform": 1,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a2",
                        "quantity": 10,
                        "platform": 1,
                        "baseScore": 600
                    },
                    {
                        "monster": "w6a2",
                        "quantity": 15,
                        "platform": 1,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a2",
                        "quantity": 20,
                        "platform": 1,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a2",
                        "quantity": 20,
                        "platform": 1,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a3",
                        "quantity": 15,
                        "platform": 2,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a3",
                        "quantity": 13,
                        "platform": 2,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a3",
                        "quantity": 10,
                        "platform": 1,
                        "baseScore": 600
                    },
                    {
                        "monster": "w6a3",
                        "quantity": 15,
                        "platform": 2,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a3",
                        "quantity": 20,
                        "platform": 2,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a3",
                        "quantity": 20,
                        "platform": 2,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a4",
                        "quantity": 8,
                        "platform": 1,
                        "baseScore": 600
                    },
                    {
                        "monster": "w6a4",
                        "quantity": 14,
                        "platform": 2,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a4",
                        "quantity": 13,
                        "platform": 0,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a4",
                        "quantity": 10,
                        "platform": 2,
                        "baseScore": 600
                    },
                    {
                        "monster": "w6a4",
                        "quantity": 15,
                        "platform": 1,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a4",
                        "quantity": 20,
                        "platform": 2,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a4",
                        "quantity": 5,
                        "platform": 0,
                        "baseScore": 600
                    },
                    {
                        "monster": "w6a4",
                        "quantity": 8,
                        "platform": 1,
                        "baseScore": 600
                    },
                    {
                        "monster": "w6a4",
                        "quantity": 10,
                        "platform": 2,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a2",
                        "quantity": 8,
                        "platform": 1,
                        "baseScore": 600
                    },
                    {
                        "monster": "w6a2",
                        "quantity": 14,
                        "platform": 2,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a2",
                        "quantity": 13,
                        "platform": 0,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a2",
                        "quantity": 10,
                        "platform": 2,
                        "baseScore": 600
                    },
                    {
                        "monster": "w6a2",
                        "quantity": 15,
                        "platform": 1,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a2",
                        "quantity": 20,
                        "platform": 2,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a2",
                        "quantity": 5,
                        "platform": 0,
                        "baseScore": 600
                    },
                    {
                        "monster": "w6a2",
                        "quantity": 8,
                        "platform": 1,
                        "baseScore": 600
                    },
                    {
                        "monster": "w6a2",
                        "quantity": 10,
                        "platform": 2,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a3",
                        "quantity": 15,
                        "platform": 2,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a3",
                        "quantity": 13,
                        "platform": 2,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a3",
                        "quantity": 10,
                        "platform": 1,
                        "baseScore": 600
                    },
                    {
                        "monster": "w6a3",
                        "quantity": 15,
                        "platform": 2,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a3",
                        "quantity": 20,
                        "platform": 2,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a3",
                        "quantity": 20,
                        "platform": 2,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a5",
                        "quantity": 8,
                        "platform": 1,
                        "baseScore": 600
                    },
                    {
                        "monster": "w6a4",
                        "quantity": 14,
                        "platform": 2,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a2",
                        "quantity": 13,
                        "platform": 1,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a3",
                        "quantity": 10,
                        "platform": 2,
                        "baseScore": 600
                    },
                    {
                        "monster": "w6a5",
                        "quantity": 15,
                        "platform": 1,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "w6a4",
                        "quantity": 20,
                        "platform": 2,
                        "baseScore": 600
                    }
                ],
                [
                    {
                        "monster": "mini6a",
                        "quantity": 1,
                        "platform": 0,
                        "baseScore": 600
                    },
                    {
                        "monster": "w6a1",
                        "quantity": 8,
                        "platform": 1,
                        "baseScore": 600
                    },
                    {
                        "monster": "w6a3",
                        "quantity": 10,
                        "platform": 2,
                        "baseScore": 600
                    },
                    {
                        "monster": "w6a5",
                        "quantity": 10,
                        "platform": 2,
                        "baseScore": 600
                    }
                ]
            ]
        })    
]
}
