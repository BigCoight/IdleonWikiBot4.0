import { GameText } from '../model/gameText';
import { InfiniteTerritoryModel } from '../model/infiniteTerritoryModel';
import { TerritoryEnemyModel } from '../model/territoryEnemyModel';

export class InfiniteTerritoryBase { constructor(public index: number, public data: InfiniteTerritoryModel) { } }



export const initInfiniteTerritoryRepo = () => {
    return [    
        new InfiniteTerritoryBase(0, <InfiniteTerritoryModel>{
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
            ]
        }),
        new InfiniteTerritoryBase(1, <InfiniteTerritoryModel>{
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
                },
                {
                    "id": new GameText("Mob3"),
                    "health": 25,
                    "colour": 0,
                    "size": 300
                }
            ]
        }),
        new InfiniteTerritoryBase(2, <InfiniteTerritoryModel>{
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
            ]
        }),
        new InfiniteTerritoryBase(3, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("goblinG"),
                    "health": 800,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new InfiniteTerritoryBase(4, <InfiniteTerritoryModel>{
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
            ]
        }),
        new InfiniteTerritoryBase(5, <InfiniteTerritoryModel>{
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
            ]
        }),
        new InfiniteTerritoryBase(6, <InfiniteTerritoryModel>{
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
            ]
        }),
        new InfiniteTerritoryBase(7, <InfiniteTerritoryModel>{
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
            ]
        }),
        new InfiniteTerritoryBase(8, <InfiniteTerritoryModel>{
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
            ]
        }),
        new InfiniteTerritoryBase(9, <InfiniteTerritoryModel>{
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
            ]
        }),
        new InfiniteTerritoryBase(10, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("jarSand"),
                    "health": 50,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new InfiniteTerritoryBase(11, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("mimicA"),
                    "health": 500,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new InfiniteTerritoryBase(12, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("jarSand"),
                    "health": 700,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new InfiniteTerritoryBase(13, <InfiniteTerritoryModel>{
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
            ]
        }),
        new InfiniteTerritoryBase(14, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("crabcake"),
                    "health": 900,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new InfiniteTerritoryBase(15, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("coconut"),
                    "health": 50,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new InfiniteTerritoryBase(16, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("sandcastle"),
                    "health": 500,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new InfiniteTerritoryBase(17, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("pincermin"),
                    "health": 7000,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new InfiniteTerritoryBase(18, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("potato"),
                    "health": 800,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new InfiniteTerritoryBase(19, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("babaHour"),
                    "health": 900,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new InfiniteTerritoryBase(20, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("moonman"),
                    "health": 50,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new InfiniteTerritoryBase(21, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("sandgiant"),
                    "health": 500,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new InfiniteTerritoryBase(22, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("rocky"),
                    "health": 700,
                    "colour": 100,
                    "size": 300
                }
            ]
        }),
        new InfiniteTerritoryBase(23, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("snailZ"),
                    "health": 800,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new InfiniteTerritoryBase(24, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("babaMummy"),
                    "health": 900,
                    "colour": 0,
                    "size": 300
                }
            ]
        }),
        new InfiniteTerritoryBase(25, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("snailZ"),
                    "health": 50,
                    "colour": 150,
                    "size": 300
                }
            ]
        }),
        new InfiniteTerritoryBase(26, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("sheep"),
                    "health": 500,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new InfiniteTerritoryBase(27, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("flake"),
                    "health": 7000,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new InfiniteTerritoryBase(28, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("stache"),
                    "health": 800,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new InfiniteTerritoryBase(29, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("flake"),
                    "health": 900,
                    "colour": 0,
                    "size": 300
                }
            ]
        }),
        new InfiniteTerritoryBase(30, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("bloque"),
                    "health": 50,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new InfiniteTerritoryBase(31, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("bloque"),
                    "health": 500,
                    "colour": 0,
                    "size": 300
                }
            ]
        }),
        new InfiniteTerritoryBase(32, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("stache"),
                    "health": 700,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new InfiniteTerritoryBase(33, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("mamoth"),
                    "health": 800,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new InfiniteTerritoryBase(34, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("snowball"),
                    "health": 900,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new InfiniteTerritoryBase(35, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("mamoth"),
                    "health": 50,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new InfiniteTerritoryBase(36, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("glass"),
                    "health": 500,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new InfiniteTerritoryBase(37, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("penguin"),
                    "health": 7000,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new InfiniteTerritoryBase(38, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("snowball"),
                    "health": 800,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new InfiniteTerritoryBase(39, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("thermostat"),
                    "health": 900,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new InfiniteTerritoryBase(40, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("snakeB"),
                    "health": 50,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new InfiniteTerritoryBase(41, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("speaker"),
                    "health": 500,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new InfiniteTerritoryBase(42, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("eye"),
                    "health": 700,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new InfiniteTerritoryBase(43, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("eye"),
                    "health": 800,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new InfiniteTerritoryBase(44, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("ram"),
                    "health": 900,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new InfiniteTerritoryBase(45, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("sheep"),
                    "health": 50,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new InfiniteTerritoryBase(46, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("skele2"),
                    "health": 500,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new InfiniteTerritoryBase(47, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("skele"),
                    "health": 7000,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new InfiniteTerritoryBase(48, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("skele2"),
                    "health": 800,
                    "colour": 0,
                    "size": 200
                }
            ]
        }),
        new InfiniteTerritoryBase(49, <InfiniteTerritoryModel>{
            "enemies": [
                {
                    "id": new GameText("Crystal2"),
                    "health": 900,
                    "colour": 0,
                    "size": 200
                }
            ]
        })    
]
}
