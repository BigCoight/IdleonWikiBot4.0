import { LampWishCostModel } from '../model/lampWishCostModel';

export class LampWishCostBase { constructor(public index: number, public data: LampWishCostModel) { } }



export const initLampWishCostFacts = () => {
    return [    
        new LampWishCostBase(0, <LampWishCostModel>{
            "wish": 0,
            "base": 1,
            "per": 2,
            "power": 2,
            "below": 11
        }),
        new LampWishCostBase(1, <LampWishCostModel>{
            "wish": 2,
            "base": 1,
            "per": 2,
            "power": 1.7,
            "below": undefined
        })    
]
}
