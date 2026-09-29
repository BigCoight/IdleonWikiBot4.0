import { BreedingInfiniteTerritoryModel } from '../model/breedingInfiniteTerritoryModel';
import { BreedingTerritoryEnemyModel } from '../model/breedingTerritoryEnemyModel';
import { GameText } from '../model/gameText';

export class BreedingInfiniteTerritoryBase { constructor(public index: number, public data: BreedingInfiniteTerritoryModel) { } }



export const initBreedingInfiniteTerritoryRepo = () => {
    return [    
        new BreedingInfiniteTerritoryBase(0, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("shovelR"),
                    "health": 50,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("shovelR"),
                    "health": 50,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("shovelR"),
                    "health": 125,
                    "colour": 0,
                    "size": 300
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(1, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("mushG"),
                    "health": 500,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("beanG"),
                    "health": 10,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(2, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("carrotO"),
                    "health": 700,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("snakeG"),
                    "health": 10,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("frogBIG"),
                    "health": 25,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(3, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("goblinG"),
                    "health": 800,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(4, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("acorn"),
                    "health": 900,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("frogD"),
                    "health": 210,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(5, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("frogBIG"),
                    "health": 2500,
                    "colour": 70,
                    "size": 200
                },
                {
                    "id": new GameText("frogBIG"),
                    "health": 10,
                    "colour": 0,
                    "size": 100
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(6, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("ratB"),
                    "health": 1500,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("ratB"),
                    "health": 1500,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("ratB"),
                    "health": 1500,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(7, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("poopSmall"),
                    "health": 2000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("poopSmall"),
                    "health": 2000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("poopSmall"),
                    "health": 2000,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("poopSmall"),
                    "health": 2000,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(8, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("mushG"),
                    "health": 800,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("mushR"),
                    "health": 100,
                    "colour": 0,
                    "size": 300
                },
                {
                    "id": new GameText("mushW"),
                    "health": 25,
                    "colour": 0,
                    "size": 400
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(9, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("ghost"),
                    "health": 900,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("ghost"),
                    "health": 210,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("ghost"),
                    "health": 25,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("moonman"),
                    "health": 1000,
                    "colour": 0,
                    "size": 400
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(10, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("jarSand"),
                    "health": 50,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(11, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("mimicA"),
                    "health": 500,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(12, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("jarSand"),
                    "health": 700,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(13, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("jarSand"),
                    "health": 800,
                    "colour": 0,
                    "size": 200
                },
                {
                    "id": new GameText("mimicA"),
                    "health": 800,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(14, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("crabcake"),
                    "health": 900,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(15, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("coconut"),
                    "health": 50,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(16, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("sandcastle"),
                    "health": 500,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(17, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("pincermin"),
                    "health": 7000,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(18, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("potato"),
                    "health": 800,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(19, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("babaHour"),
                    "health": 900,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(20, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("moonman"),
                    "health": 50,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(21, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("sandgiant"),
                    "health": 500,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(22, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("rocky"),
                    "health": 700,
                    "colour": 100,
                    "size": 300
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(23, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("snailZ"),
                    "health": 800,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(24, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("babaMummy"),
                    "health": 900,
                    "colour": 0,
                    "size": 300
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(25, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("snailZ"),
                    "health": 50,
                    "colour": 150,
                    "size": 300
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(26, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("sheep"),
                    "health": 500,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(27, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("flake"),
                    "health": 7000,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(28, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("stache"),
                    "health": 800,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(29, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("flake"),
                    "health": 900,
                    "colour": 0,
                    "size": 300
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(30, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("bloque"),
                    "health": 50,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(31, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("bloque"),
                    "health": 500,
                    "colour": 0,
                    "size": 300
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(32, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("stache"),
                    "health": 700,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(33, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("mamoth"),
                    "health": 800,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(34, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("snowball"),
                    "health": 900,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(35, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("mamoth"),
                    "health": 50,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(36, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("glass"),
                    "health": 500,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(37, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("penguin"),
                    "health": 7000,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(38, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("snowball"),
                    "health": 800,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(39, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("thermostat"),
                    "health": 900,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(40, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("snakeB"),
                    "health": 50,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(41, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("speaker"),
                    "health": 500,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(42, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("eye"),
                    "health": 700,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(43, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("eye"),
                    "health": 800,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(44, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("ram"),
                    "health": 900,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(45, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("sheep"),
                    "health": 50,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(46, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("skele2"),
                    "health": 500,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(47, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("skele"),
                    "health": 7000,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(48, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("skele2"),
                    "health": 800,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        }),
        new BreedingInfiniteTerritoryBase(49, <BreedingInfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("Crystal2"),
                    "health": 900,
                    "colour": 0,
                    "size": 200
                }
            ],
            "unreadColumn20": 0
        })    
]
}
