import { RefineryUnlockModel } from '../model/refineryUnlockModel';

export class RefineryUnlockBase { constructor(public index: number, public data: RefineryUnlockModel) { } }



export const initRefineryUnlockFacts = () => {
    return [    
        new RefineryUnlockBase(0, <RefineryUnlockModel>{
            "salt": 0,
            "cost": 0
        }),
        new RefineryUnlockBase(1, <RefineryUnlockModel>{
            "salt": 1,
            "cost": 40
        }),
        new RefineryUnlockBase(2, <RefineryUnlockModel>{
            "salt": 2,
            "cost": 150
        }),
        new RefineryUnlockBase(3, <RefineryUnlockModel>{
            "salt": 3,
            "cost": 300
        }),
        new RefineryUnlockBase(4, <RefineryUnlockModel>{
            "salt": 4,
            "cost": 500
        }),
        new RefineryUnlockBase(5, <RefineryUnlockModel>{
            "salt": 5,
            "cost": 750
        }),
        new RefineryUnlockBase(6, <RefineryUnlockModel>{
            "salt": 6,
            "cost": 10000
        }),
        new RefineryUnlockBase(7, <RefineryUnlockModel>{
            "salt": 7,
            "cost": 100000
        }),
        new RefineryUnlockBase(8, <RefineryUnlockModel>{
            "salt": 8,
            "cost": 1000000
        })    
]
}
