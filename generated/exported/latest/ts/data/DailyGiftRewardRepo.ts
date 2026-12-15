import { DailyGiftRewardModel } from '../model/dailyGiftRewardModel';

export class DailyGiftRewardBase { constructor(public index: number, public data: DailyGiftRewardModel) { } }



export const initDailyGiftRewardRepo = () => {
    return [    
        new DailyGiftRewardBase(0, <DailyGiftRewardModel>{
            "set": 0,
            "slot": 0
        }),
        new DailyGiftRewardBase(1, <DailyGiftRewardModel>{
            "set": 0,
            "slot": 1
        }),
        new DailyGiftRewardBase(2, <DailyGiftRewardModel>{
            "set": 0,
            "slot": 2
        }),
        new DailyGiftRewardBase(3, <DailyGiftRewardModel>{
            "set": 0,
            "slot": 3
        }),
        new DailyGiftRewardBase(4, <DailyGiftRewardModel>{
            "set": 0,
            "slot": 4
        }),
        new DailyGiftRewardBase(5, <DailyGiftRewardModel>{
            "set": 0,
            "slot": 5
        }),
        new DailyGiftRewardBase(6, <DailyGiftRewardModel>{
            "set": 0,
            "slot": 6
        }),
        new DailyGiftRewardBase(7, <DailyGiftRewardModel>{
            "set": 0,
            "slot": 7
        }),
        new DailyGiftRewardBase(8, <DailyGiftRewardModel>{
            "set": 0,
            "slot": 8
        }),
        new DailyGiftRewardBase(9, <DailyGiftRewardModel>{
            "set": 1,
            "slot": 0
        }),
        new DailyGiftRewardBase(10, <DailyGiftRewardModel>{
            "set": 1,
            "slot": 1
        }),
        new DailyGiftRewardBase(11, <DailyGiftRewardModel>{
            "set": 1,
            "slot": 2
        }),
        new DailyGiftRewardBase(12, <DailyGiftRewardModel>{
            "set": 1,
            "slot": 3
        }),
        new DailyGiftRewardBase(13, <DailyGiftRewardModel>{
            "set": 1,
            "slot": 4
        }),
        new DailyGiftRewardBase(14, <DailyGiftRewardModel>{
            "set": 1,
            "slot": 5
        }),
        new DailyGiftRewardBase(15, <DailyGiftRewardModel>{
            "set": 1,
            "slot": 6
        }),
        new DailyGiftRewardBase(16, <DailyGiftRewardModel>{
            "set": 1,
            "slot": 7
        }),
        new DailyGiftRewardBase(17, <DailyGiftRewardModel>{
            "set": 1,
            "slot": 8
        })    
]
}
