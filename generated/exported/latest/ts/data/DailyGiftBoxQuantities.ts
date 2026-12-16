import { DailyGiftBoxQuantitiesRowModel } from '../model/dailyGiftBoxQuantitiesRowModel';

export class DailyGiftBoxQuantitiesRowBase { constructor(public index: number, public data: DailyGiftBoxQuantitiesRowModel) { } }



export const initDailyGiftBoxQuantities = () => {
    return [    
        new DailyGiftBoxQuantitiesRowBase(0, <DailyGiftBoxQuantitiesRowModel>{
            "box": 0,
            "quantity": 1
        }),
        new DailyGiftBoxQuantitiesRowBase(1, <DailyGiftBoxQuantitiesRowModel>{
            "box": 1,
            "quantity": 5
        })    
]
}
