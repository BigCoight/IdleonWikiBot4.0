import { SneakingMasteryScalingModel } from '../model/sneakingMasteryScalingModel';

export class SneakingMasteryScalingBase { constructor(public index: number, public data: SneakingMasteryScalingModel) { } }



export const initSneakingMasteryScalingFacts = () => {
    return [    
        new SneakingMasteryScalingBase(0, <SneakingMasteryScalingModel>{
            "entry": 3,
            "figure": "door_hp",
            "factor": 0.01,
            "base": 10,
            "firstFloor": 1
        }),
        new SneakingMasteryScalingBase(1, <SneakingMasteryScalingModel>{
            "entry": 9,
            "figure": "detection",
            "factor": 0.1,
            "base": 11,
            "firstFloor": 0.01
        }),
        new SneakingMasteryScalingBase(2, <SneakingMasteryScalingModel>{
            "entry": 10,
            "figure": "coins",
            "factor": 0.1,
            "base": 11,
            "firstFloor": undefined
        }),
        new SneakingMasteryScalingBase(3, <SneakingMasteryScalingModel>{
            "entry": 11,
            "figure": "exp",
            "factor": 0.1,
            "base": 11,
            "firstFloor": undefined
        })    
]
}
