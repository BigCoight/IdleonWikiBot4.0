import { NametagDepositModel } from '../model/nametagDepositModel';

export class NametagDepositBase { constructor(public index: number, public data: NametagDepositModel) { } }



export const initNametagDepositFacts = () => {
    return [    
        new NametagDepositBase(0, <NametagDepositModel>{
            "deposited": 1,
            "multiplier": 1,
            "eventShopMultiplier": 1,
            "eventShopUpgrade": 72
        }),
        new NametagDepositBase(1, <NametagDepositModel>{
            "deposited": 2,
            "multiplier": 1.6,
            "eventShopMultiplier": 1.6,
            "eventShopUpgrade": 72
        }),
        new NametagDepositBase(2, <NametagDepositModel>{
            "deposited": 3,
            "multiplier": 2,
            "eventShopMultiplier": 2,
            "eventShopUpgrade": 72
        }),
        new NametagDepositBase(3, <NametagDepositModel>{
            "deposited": 4,
            "multiplier": 2.3,
            "eventShopMultiplier": 2.3,
            "eventShopUpgrade": 72
        }),
        new NametagDepositBase(4, <NametagDepositModel>{
            "deposited": 5,
            "multiplier": 2.5,
            "eventShopMultiplier": 3,
            "eventShopUpgrade": 72
        })    
]
}
