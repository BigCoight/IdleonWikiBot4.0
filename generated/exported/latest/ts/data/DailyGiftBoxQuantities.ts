import { DailyGiftBoxQuantityModel } from '../model/dailyGiftBoxQuantityModel';

export class DailyGiftBoxQuantityBase { constructor(public index: number, public data: DailyGiftBoxQuantityModel) { } }



export const initDailyGiftBoxQuantities = () => {
    return [    
        new DailyGiftBoxQuantityBase(0, <DailyGiftBoxQuantityModel>{
            "box": 0,
            "quantity": 1
        }),
        new DailyGiftBoxQuantityBase(1, <DailyGiftBoxQuantityModel>{
            "box": 1,
            "quantity": 5
        })    
]
}
