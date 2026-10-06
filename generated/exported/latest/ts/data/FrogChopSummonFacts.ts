import { FrogChopSummonModel } from '../model/frogChopSummonModel';

export class FrogChopSummonBase { constructor(public index: number, public data: FrogChopSummonModel) { } }



export const initFrogChopSummonFacts = () => {
    return [    
        new FrogChopSummonBase(0, <FrogChopSummonModel>{
            "stage": 3,
            "threshold": 26,
            "hatchet": "void_imperium",
            "summons": "frogY"
        }),
        new FrogChopSummonBase(1, <FrogChopSummonModel>{
            "stage": 2,
            "threshold": 18,
            "hatchet": "plat",
            "summons": "frogBIG"
        }),
        new FrogChopSummonBase(2, <FrogChopSummonModel>{
            "stage": 1,
            "threshold": 10,
            "hatchet": "iron",
            "summons": "frogP"
        }),
        new FrogChopSummonBase(3, <FrogChopSummonModel>{
            "stage": undefined,
            "threshold": 7,
            "hatchet": "copper",
            "summons": "frogG"
        })    
]
}
