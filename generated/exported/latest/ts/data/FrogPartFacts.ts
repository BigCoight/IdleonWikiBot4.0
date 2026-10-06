import { FrogPartModel } from '../model/frogPartModel';

export class FrogPartBase { constructor(public index: number, public data: FrogPartModel) { } }



export const initFrogPartFacts = () => {
    return [    
        new FrogPartBase(0, <FrogPartModel>{
            "part": 1,
            "item": "DungeonA1",
            "source": "frogG",
            "percent": 40,
            "summons": "frogP"
        }),
        new FrogPartBase(1, <FrogPartModel>{
            "part": 2,
            "item": "DungeonA2",
            "source": "frogP",
            "percent": 31,
            "summons": "frogBIG"
        }),
        new FrogPartBase(2, <FrogPartModel>{
            "part": 3,
            "item": "DungeonA3",
            "source": "frogBIG",
            "percent": 28,
            "summons": "frogD"
        }),
        new FrogPartBase(3, <FrogPartModel>{
            "part": 4,
            "item": "DungeonA4",
            "source": "frogD",
            "percent": 22,
            "summons": "frogY"
        }),
        new FrogPartBase(4, <FrogPartModel>{
            "part": 5,
            "item": "DungeonA5",
            "source": "frogY",
            "percent": 19,
            "summons": "frogR"
        }),
        new FrogPartBase(5, <FrogPartModel>{
            "part": 6,
            "item": "DungeonA6",
            "source": "frogR",
            "percent": 16,
            "summons": "frogW"
        }),
        new FrogPartBase(6, <FrogPartModel>{
            "part": 7,
            "item": "DungeonA7",
            "source": "frogW",
            "percent": 12.5,
            "summons": undefined
        }),
        new FrogPartBase(7, <FrogPartModel>{
            "part": 8,
            "item": "DungeonA8",
            "source": "frogGG",
            "percent": 17,
            "summons": undefined
        })    
]
}
