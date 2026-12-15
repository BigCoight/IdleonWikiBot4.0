import { ResourceFundCostModel } from '../model/resourceFundCostModel';

export class ResourceFundCostBase { constructor(public index: number, public data: ResourceFundCostModel) { } }



export const initResourceFundCostRepo = () => {
    return [    
        new ResourceFundCostBase(0, <ResourceFundCostModel>{
            "tier": 0,
            "cost": 10
        }),
        new ResourceFundCostBase(1, <ResourceFundCostModel>{
            "tier": 1,
            "cost": 100
        }),
        new ResourceFundCostBase(2, <ResourceFundCostModel>{
            "tier": 2,
            "cost": 250
        }),
        new ResourceFundCostBase(3, <ResourceFundCostModel>{
            "tier": 3,
            "cost": 1000
        }),
        new ResourceFundCostBase(4, <ResourceFundCostModel>{
            "tier": 4,
            "cost": 5000
        }),
        new ResourceFundCostBase(5, <ResourceFundCostModel>{
            "tier": 5,
            "cost": 20000
        }),
        new ResourceFundCostBase(6, <ResourceFundCostModel>{
            "tier": 6,
            "cost": 100000
        }),
        new ResourceFundCostBase(7, <ResourceFundCostModel>{
            "tier": 7,
            "cost": 1000000
        }),
        new ResourceFundCostBase(8, <ResourceFundCostModel>{
            "tier": 8,
            "cost": 25000000
        }),
        new ResourceFundCostBase(9, <ResourceFundCostModel>{
            "tier": 9,
            "cost": 1000000000
        })    
]
}
