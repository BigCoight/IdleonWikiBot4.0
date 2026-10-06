import { BasicCogTierModel } from '../model/basicCogTierModel';

export class BasicCogTierBase { constructor(public index: number, public data: BasicCogTierModel) { } }



export const initBasicCogTierRepo = () => {
    return [    
        new BasicCogTierBase(0, <BasicCogTierModel>{
            "tier": 0,
            "name": "Nooby",
            "fromLevel": undefined,
            "most": 1
        }),
        new BasicCogTierBase(1, <BasicCogTierModel>{
            "tier": 1,
            "name": "Decent",
            "fromLevel": 15,
            "most": 2
        }),
        new BasicCogTierBase(2, <BasicCogTierModel>{
            "tier": 2,
            "name": "Superb",
            "fromLevel": 40,
            "most": 3
        }),
        new BasicCogTierBase(3, <BasicCogTierModel>{
            "tier": 3,
            "name": "Ulti",
            "fromLevel": 70,
            "most": 4
        })    
]
}
