import { DailyGiftBoxModel } from '../model/dailyGiftBoxModel';

export class DailyGiftBoxBase { constructor(public index: number, public data: DailyGiftBoxModel) { } }



export const initDailyGiftBoxRepo = () => {
    return [    
        new DailyGiftBoxBase(0, <DailyGiftBoxModel>{
            "box": 0
        }),
        new DailyGiftBoxBase(1, <DailyGiftBoxModel>{
            "box": 1
        })    
]
}
