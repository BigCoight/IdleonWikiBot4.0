import { SailingSlotCostModel } from '../model/sailingSlotCostModel';

export class SailingSlotCostBase { constructor(public index: number, public data: SailingSlotCostModel) { } }



export const initSailingSlotCostFacts = () => {
    return [    
        new SailingSlotCostBase(0, <SailingSlotCostModel>{
            "slot": 2,
            "captainCost": 69,
            "shipCost": 117
        }),
        new SailingSlotCostBase(1, <SailingSlotCostModel>{
            "slot": 3,
            "captainCost": 262,
            "shipCost": 460
        }),
        new SailingSlotCostBase(2, <SailingSlotCostModel>{
            "slot": 4,
            "captainCost": 734,
            "shipCost": 1332
        }),
        new SailingSlotCostBase(3, <SailingSlotCostModel>{
            "slot": 5,
            "captainCost": 1783,
            "shipCost": 3345
        }),
        new SailingSlotCostBase(4, <SailingSlotCostModel>{
            "slot": 6,
            "captainCost": 3980,
            "shipCost": 7701
        }),
        new SailingSlotCostBase(5, <SailingSlotCostModel>{
            "slot": 7,
            "captainCost": 8382,
            "shipCost": 16713
        }),
        new SailingSlotCostBase(6, <SailingSlotCostModel>{
            "slot": 8,
            "captainCost": 16925,
            "shipCost": 34725
        }),
        new SailingSlotCostBase(7, <SailingSlotCostModel>{
            "slot": 9,
            "captainCost": 33083,
            "shipCost": 69782
        }),
        new SailingSlotCostBase(8, <SailingSlotCostModel>{
            "slot": 10,
            "captainCost": 63030,
            "shipCost": 136559
        }),
        new SailingSlotCostBase(9, <SailingSlotCostModel>{
            "slot": 11,
            "captainCost": 117603,
            "shipCost": 261531
        }),
        new SailingSlotCostBase(10, <SailingSlotCostModel>{
            "slot": 12,
            "captainCost": 215656,
            "shipCost": 491968
        }),
        new SailingSlotCostBase(11, <SailingSlotCostModel>{
            "slot": 13,
            "captainCost": 389721,
            "shipCost": 911546
        }),
        new SailingSlotCostBase(12, <SailingSlotCostModel>{
            "slot": 14,
            "captainCost": 695530,
            "shipCost": 1667241
        }),
        new SailingSlotCostBase(13, <SailingSlotCostModel>{
            "slot": 15,
            "captainCost": 1227944,
            "shipCost": 3015463
        }),
        new SailingSlotCostBase(14, <SailingSlotCostModel>{
            "slot": 16,
            "captainCost": 2147511,
            "shipCost": 5400824
        }),
        new SailingSlotCostBase(15, <SailingSlotCostModel>{
            "slot": 17,
            "captainCost": 3724545,
            "shipCost": 9590051
        }),
        new SailingSlotCostBase(16, <SailingSlotCostModel>{
            "slot": 18,
            "captainCost": 6412057,
            "shipCost": 16898833
        }),
        new SailingSlotCostBase(17, <SailingSlotCostModel>{
            "slot": 19,
            "captainCost": 10966007,
            "shipCost": 29574708
        }),
        new SailingSlotCostBase(18, <SailingSlotCostModel>{
            "slot": 20,
            "captainCost": 18643001,
            "shipCost": 51441304
        })    
]
}
