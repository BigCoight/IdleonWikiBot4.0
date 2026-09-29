import { AlchemyVialLevelModel } from '../model/alchemyVialLevelModel';

export class AlchemyVialLevelBase { constructor(public index: number, public data: AlchemyVialLevelModel) { } }



export const initAlchemyVialLevelRepo = () => {
    return [    
        new AlchemyVialLevelBase(0, <AlchemyVialLevelModel>{
            "level": 0,
            "materialRequired": 0
        }),
        new AlchemyVialLevelBase(1, <AlchemyVialLevelModel>{
            "level": 1,
            "materialRequired": 100
        }),
        new AlchemyVialLevelBase(2, <AlchemyVialLevelModel>{
            "level": 2,
            "materialRequired": 1000
        }),
        new AlchemyVialLevelBase(3, <AlchemyVialLevelModel>{
            "level": 3,
            "materialRequired": 2500
        }),
        new AlchemyVialLevelBase(4, <AlchemyVialLevelModel>{
            "level": 4,
            "materialRequired": 10000
        }),
        new AlchemyVialLevelBase(5, <AlchemyVialLevelModel>{
            "level": 5,
            "materialRequired": 50000
        }),
        new AlchemyVialLevelBase(6, <AlchemyVialLevelModel>{
            "level": 6,
            "materialRequired": 100000
        }),
        new AlchemyVialLevelBase(7, <AlchemyVialLevelModel>{
            "level": 7,
            "materialRequired": 500000
        }),
        new AlchemyVialLevelBase(8, <AlchemyVialLevelModel>{
            "level": 8,
            "materialRequired": 1000001
        }),
        new AlchemyVialLevelBase(9, <AlchemyVialLevelModel>{
            "level": 9,
            "materialRequired": 5000000
        }),
        new AlchemyVialLevelBase(10, <AlchemyVialLevelModel>{
            "level": 10,
            "materialRequired": 25000000
        }),
        new AlchemyVialLevelBase(11, <AlchemyVialLevelModel>{
            "level": 11,
            "materialRequired": 100000000
        }),
        new AlchemyVialLevelBase(12, <AlchemyVialLevelModel>{
            "level": 12,
            "materialRequired": 1000000000
        }),
        new AlchemyVialLevelBase(13, <AlchemyVialLevelModel>{
            "level": 13,
            "materialRequired": 50000000000
        })    
]
}
