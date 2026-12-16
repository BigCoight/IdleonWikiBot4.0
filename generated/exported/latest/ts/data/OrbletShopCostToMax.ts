import { RuleTotalModel } from '../model/ruleTotalModel';

export class RuleTotalBase { constructor(public index: number, public data: RuleTotalModel) { } }



export const initOrbletShopCostToMax = () => {
    return [    
        new RuleTotalBase(0, <RuleTotalModel>{
            "total": 12755112
        }),
        new RuleTotalBase(1, <RuleTotalModel>{
            "total": 181480392.66978616
        }),
        new RuleTotalBase(2, <RuleTotalModel>{
            "total": 3484954
        }),
        new RuleTotalBase(3, <RuleTotalModel>{
            "total": 2803756
        }),
        new RuleTotalBase(4, <RuleTotalModel>{
            "total": 7007594.23578467
        }),
        new RuleTotalBase(5, <RuleTotalModel>{
            "total": 20867526.949180398
        }),
        new RuleTotalBase(6, <RuleTotalModel>{
            "total": 2276060
        }),
        new RuleTotalBase(7, <RuleTotalModel>{
            "total": 5050323.366004705
        }),
        new RuleTotalBase(8, <RuleTotalModel>{
            "total": 12308
        }),
        new RuleTotalBase(9, <RuleTotalModel>{
            "total": 3914379755.7212076
        })    
]
}
