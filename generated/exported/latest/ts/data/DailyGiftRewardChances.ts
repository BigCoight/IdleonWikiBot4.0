import { DailyGiftRewardChancesRowModel } from '../model/dailyGiftRewardChancesRowModel';

export class DailyGiftRewardChancesRowBase { constructor(public index: number, public data: DailyGiftRewardChancesRowModel) { } }



export const initDailyGiftRewardChances = () => {
    return [    
        new DailyGiftRewardChancesRowBase(0, <DailyGiftRewardChancesRowModel>{
            "set": 0,
            "slot": 0,
            "chance": 0.03,
            "chanceHatOwned": 0.04,
            "chanceCapeOwned": 0.04,
            "chanceNametagOwned": 0.05
        }),
        new DailyGiftRewardChancesRowBase(1, <DailyGiftRewardChancesRowModel>{
            "set": 0,
            "slot": 1,
            "chance": 0.02,
            "chanceHatOwned": 0.02,
            "chanceCapeOwned": 0.02,
            "chanceNametagOwned": 0
        }),
        new DailyGiftRewardChancesRowBase(2, <DailyGiftRewardChancesRowModel>{
            "set": 0,
            "slot": 2,
            "chance": 0.01,
            "chanceHatOwned": 0.01,
            "chanceCapeOwned": 0,
            "chanceNametagOwned": 0.01
        }),
        new DailyGiftRewardChancesRowBase(3, <DailyGiftRewardChancesRowModel>{
            "set": 0,
            "slot": 3,
            "chance": 0.01,
            "chanceHatOwned": 0,
            "chanceCapeOwned": 0.01,
            "chanceNametagOwned": 0.01
        }),
        new DailyGiftRewardChancesRowBase(4, <DailyGiftRewardChancesRowModel>{
            "set": 0,
            "slot": 4,
            "chance": 0.07,
            "chanceHatOwned": 0.07,
            "chanceCapeOwned": 0.07,
            "chanceNametagOwned": 0.07
        }),
        new DailyGiftRewardChancesRowBase(5, <DailyGiftRewardChancesRowModel>{
            "set": 0,
            "slot": 5,
            "chance": 0.09,
            "chanceHatOwned": 0.09,
            "chanceCapeOwned": 0.09,
            "chanceNametagOwned": 0.09
        }),
        new DailyGiftRewardChancesRowBase(6, <DailyGiftRewardChancesRowModel>{
            "set": 0,
            "slot": 6,
            "chance": 0.09,
            "chanceHatOwned": 0.09,
            "chanceCapeOwned": 0.09,
            "chanceNametagOwned": 0.09
        }),
        new DailyGiftRewardChancesRowBase(7, <DailyGiftRewardChancesRowModel>{
            "set": 0,
            "slot": 7,
            "chance": 0.13,
            "chanceHatOwned": 0.13,
            "chanceCapeOwned": 0.13,
            "chanceNametagOwned": 0.13
        }),
        new DailyGiftRewardChancesRowBase(8, <DailyGiftRewardChancesRowModel>{
            "set": 0,
            "slot": 8,
            "chance": 0.55,
            "chanceHatOwned": 0.55,
            "chanceCapeOwned": 0.55,
            "chanceNametagOwned": 0.55
        }),
        new DailyGiftRewardChancesRowBase(9, <DailyGiftRewardChancesRowModel>{
            "set": 1,
            "slot": 0,
            "chance": 0.03,
            "chanceHatOwned": 0.04,
            "chanceCapeOwned": 0.04,
            "chanceNametagOwned": 0.05
        }),
        new DailyGiftRewardChancesRowBase(10, <DailyGiftRewardChancesRowModel>{
            "set": 1,
            "slot": 1,
            "chance": 0.02,
            "chanceHatOwned": 0.02,
            "chanceCapeOwned": 0.02,
            "chanceNametagOwned": 0
        }),
        new DailyGiftRewardChancesRowBase(11, <DailyGiftRewardChancesRowModel>{
            "set": 1,
            "slot": 2,
            "chance": 0.01,
            "chanceHatOwned": 0.01,
            "chanceCapeOwned": 0,
            "chanceNametagOwned": 0.01
        }),
        new DailyGiftRewardChancesRowBase(12, <DailyGiftRewardChancesRowModel>{
            "set": 1,
            "slot": 3,
            "chance": 0.01,
            "chanceHatOwned": 0,
            "chanceCapeOwned": 0.01,
            "chanceNametagOwned": 0.01
        }),
        new DailyGiftRewardChancesRowBase(13, <DailyGiftRewardChancesRowModel>{
            "set": 1,
            "slot": 4,
            "chance": 0.07,
            "chanceHatOwned": 0.07,
            "chanceCapeOwned": 0.07,
            "chanceNametagOwned": 0.07
        }),
        new DailyGiftRewardChancesRowBase(14, <DailyGiftRewardChancesRowModel>{
            "set": 1,
            "slot": 5,
            "chance": 0.09,
            "chanceHatOwned": 0.09,
            "chanceCapeOwned": 0.09,
            "chanceNametagOwned": 0.09
        }),
        new DailyGiftRewardChancesRowBase(15, <DailyGiftRewardChancesRowModel>{
            "set": 1,
            "slot": 6,
            "chance": 0.09,
            "chanceHatOwned": 0.09,
            "chanceCapeOwned": 0.09,
            "chanceNametagOwned": 0.09
        }),
        new DailyGiftRewardChancesRowBase(16, <DailyGiftRewardChancesRowModel>{
            "set": 1,
            "slot": 7,
            "chance": 0.13,
            "chanceHatOwned": 0.13,
            "chanceCapeOwned": 0.13,
            "chanceNametagOwned": 0.13
        }),
        new DailyGiftRewardChancesRowBase(17, <DailyGiftRewardChancesRowModel>{
            "set": 1,
            "slot": 8,
            "chance": 0.55,
            "chanceHatOwned": 0.55,
            "chanceCapeOwned": 0.55,
            "chanceNametagOwned": 0.55
        })    
]
}
