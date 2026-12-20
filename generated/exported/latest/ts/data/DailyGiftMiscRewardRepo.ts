import { CurrencyModel } from '../model/currencyModel';
import { DailyGiftMiscDrawModel } from '../model/dailyGiftMiscDrawModel';

export class DailyGiftMiscDrawBase { constructor(public index: number, public data: DailyGiftMiscDrawModel) { } }



export const initDailyGiftMiscRewardRepo = () => {
    return [    
        new DailyGiftMiscDrawBase(0, <DailyGiftMiscDrawModel>{
            "name": "Gem or Arcade Ball",
            "chance": 0.5,
            "first": {
                "item": "PremiumGem",
                "name": undefined
            },
            "firstLeast": 10,
            "firstMost": 5000,
            "second": {
                "item": undefined,
                "name": "Arcade Ball"
            },
            "secondLeast": 1,
            "secondMost": 1000
        })    
]
}
