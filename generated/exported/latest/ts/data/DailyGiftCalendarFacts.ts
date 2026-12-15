import { DailyGiftCalendarModel } from '../model/dailyGiftCalendarModel';

export class DailyGiftCalendarBase { constructor(public index: number, public data: DailyGiftCalendarModel) { } }



export const initDailyGiftCalendarFacts = () => {
    return [    
        new DailyGiftCalendarBase(0, <DailyGiftCalendarModel>{
            "scale": 43758.5453,
            "frequency": 12.9898,
            "dayStart": 28800,
            "dayLength": 86400,
            "weekLength": 7,
            "weekShift": 4,
            "mostType": 1,
            "skillShift": 1723
        })    
]
}
