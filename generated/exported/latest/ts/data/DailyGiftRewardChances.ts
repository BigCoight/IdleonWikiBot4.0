import { DailyGiftRewardChanceModel } from '../model/dailyGiftRewardChanceModel';

export class DailyGiftRewardChanceBase { constructor(public index: number, public data: DailyGiftRewardChanceModel) { } }



export const initDailyGiftRewardChances = () => {
    return [    
        new DailyGiftRewardChanceBase(0, <DailyGiftRewardChanceModel>{
            "set": 0,
            "slot": 0,
            "chance": 0.03
        }),
        new DailyGiftRewardChanceBase(1, <DailyGiftRewardChanceModel>{
            "set": 0,
            "slot": 1,
            "chance": 0.02
        }),
        new DailyGiftRewardChanceBase(2, <DailyGiftRewardChanceModel>{
            "set": 0,
            "slot": 2,
            "chance": 0.01
        }),
        new DailyGiftRewardChanceBase(3, <DailyGiftRewardChanceModel>{
            "set": 0,
            "slot": 3,
            "chance": 0.01
        }),
        new DailyGiftRewardChanceBase(4, <DailyGiftRewardChanceModel>{
            "set": 0,
            "slot": 4,
            "chance": 0.07
        }),
        new DailyGiftRewardChanceBase(5, <DailyGiftRewardChanceModel>{
            "set": 0,
            "slot": 5,
            "chance": 0.09
        }),
        new DailyGiftRewardChanceBase(6, <DailyGiftRewardChanceModel>{
            "set": 0,
            "slot": 6,
            "chance": 0.09
        }),
        new DailyGiftRewardChanceBase(7, <DailyGiftRewardChanceModel>{
            "set": 0,
            "slot": 7,
            "chance": 0.13
        }),
        new DailyGiftRewardChanceBase(8, <DailyGiftRewardChanceModel>{
            "set": 0,
            "slot": 8,
            "chance": 0.55
        }),
        new DailyGiftRewardChanceBase(9, <DailyGiftRewardChanceModel>{
            "set": 1,
            "slot": 0,
            "chance": 0.03
        }),
        new DailyGiftRewardChanceBase(10, <DailyGiftRewardChanceModel>{
            "set": 1,
            "slot": 1,
            "chance": 0.02
        }),
        new DailyGiftRewardChanceBase(11, <DailyGiftRewardChanceModel>{
            "set": 1,
            "slot": 2,
            "chance": 0.01
        }),
        new DailyGiftRewardChanceBase(12, <DailyGiftRewardChanceModel>{
            "set": 1,
            "slot": 3,
            "chance": 0.01
        }),
        new DailyGiftRewardChanceBase(13, <DailyGiftRewardChanceModel>{
            "set": 1,
            "slot": 4,
            "chance": 0.07
        }),
        new DailyGiftRewardChanceBase(14, <DailyGiftRewardChanceModel>{
            "set": 1,
            "slot": 5,
            "chance": 0.09
        }),
        new DailyGiftRewardChanceBase(15, <DailyGiftRewardChanceModel>{
            "set": 1,
            "slot": 6,
            "chance": 0.09
        }),
        new DailyGiftRewardChanceBase(16, <DailyGiftRewardChanceModel>{
            "set": 1,
            "slot": 7,
            "chance": 0.13
        }),
        new DailyGiftRewardChanceBase(17, <DailyGiftRewardChanceModel>{
            "set": 1,
            "slot": 8,
            "chance": 0.55
        })    
]
}
