import { WellSedimentModel } from '../model/wellSedimentModel';

export class WellSedimentBase { constructor(public index: number, public data: WellSedimentModel) { } }



export const initWellSedimentRepo = () => {
    return [    
        new WellSedimentBase(0, <WellSedimentModel>{
            "index": 0,
            "rocksToClear": 0
        }),
        new WellSedimentBase(1, <WellSedimentModel>{
            "index": 1,
            "rocksToClear": 50
        }),
        new WellSedimentBase(2, <WellSedimentModel>{
            "index": 2,
            "rocksToClear": 500
        }),
        new WellSedimentBase(3, <WellSedimentModel>{
            "index": 3,
            "rocksToClear": 9000
        }),
        new WellSedimentBase(4, <WellSedimentModel>{
            "index": 4,
            "rocksToClear": 125000
        }),
        new WellSedimentBase(5, <WellSedimentModel>{
            "index": 5,
            "rocksToClear": 1500000
        }),
        new WellSedimentBase(6, <WellSedimentModel>{
            "index": 6,
            "rocksToClear": 20000000
        }),
        new WellSedimentBase(7, <WellSedimentModel>{
            "index": 7,
            "rocksToClear": 100000000
        }),
        new WellSedimentBase(8, <WellSedimentModel>{
            "index": 8,
            "rocksToClear": 500000000
        }),
        new WellSedimentBase(9, <WellSedimentModel>{
            "index": 9,
            "rocksToClear": 2000000000
        })    
]
}
