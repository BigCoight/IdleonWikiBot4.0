import { SailingChestTierModel } from '../model/sailingChestTierModel';

export class SailingChestTierBase { constructor(public index: number, public data: SailingChestTierModel) { } }



export const initSailingChestTierFacts = () => {
    return [    
        new SailingChestTierBase(0, <SailingChestTierModel>{
            "tier": 5,
            "below": 1e-08,
            "baseChance": 1e-08
        }),
        new SailingChestTierBase(1, <SailingChestTierModel>{
            "tier": 4,
            "below": 0.00023,
            "baseChance": 0.00022999
        }),
        new SailingChestTierBase(2, <SailingChestTierModel>{
            "tier": 3,
            "below": 0.006,
            "baseChance": 0.00577
        }),
        new SailingChestTierBase(3, <SailingChestTierModel>{
            "tier": 2,
            "below": 0.04,
            "baseChance": 0.034
        }),
        new SailingChestTierBase(4, <SailingChestTierModel>{
            "tier": 1,
            "below": 0.2,
            "baseChance": 0.16
        }),
        new SailingChestTierBase(5, <SailingChestTierModel>{
            "tier": 0,
            "below": undefined,
            "baseChance": 0.8
        })    
]
}
