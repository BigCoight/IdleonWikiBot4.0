import { DailyGiftRewardChanceModel } from '../model/dailyGiftRewardChanceModel';

export class DailyGiftRewardChanceBase { constructor(public index: number, public data: DailyGiftRewardChanceModel) { } }



export const initDailyGiftRewardChances = () => {
    return [    
        new DailyGiftRewardChanceBase(0, <DailyGiftRewardChanceModel>{
            "set": 0,
            "slot": 0,
            "chance": 0.03,
            "chanceHatOwned": 0.04,
            "chanceCapeOwned": 0.04,
            "chanceNametagOwned": 0.05
        }),
        new DailyGiftRewardChanceBase(1, <DailyGiftRewardChanceModel>{
            "set": 0,
            "slot": 1,
            "chance": 0.02,
            "chanceHatOwned": 0.02,
            "chanceCapeOwned": 0.02,
            "chanceNametagOwned": 0
        }),
        new DailyGiftRewardChanceBase(2, <DailyGiftRewardChanceModel>{
            "set": 0,
            "slot": 2,
            "chance": 0.01,
            "chanceHatOwned": 0.01,
            "chanceCapeOwned": 0,
            "chanceNametagOwned": 0.01
        }),
        new DailyGiftRewardChanceBase(3, <DailyGiftRewardChanceModel>{
            "set": 0,
            "slot": 3,
            "chance": 0.01,
            "chanceHatOwned": 0,
            "chanceCapeOwned": 0.01,
            "chanceNametagOwned": 0.01
        }),
        new DailyGiftRewardChanceBase(4, <DailyGiftRewardChanceModel>{
            "set": 0,
            "slot": 4,
            "chance": 0.07,
            "chanceHatOwned": 0.07,
            "chanceCapeOwned": 0.07,
            "chanceNametagOwned": 0.07
        }),
        new DailyGiftRewardChanceBase(5, <DailyGiftRewardChanceModel>{
            "set": 0,
            "slot": 5,
            "chance": 0.09,
            "chanceHatOwned": 0.09,
            "chanceCapeOwned": 0.09,
            "chanceNametagOwned": 0.09
        }),
        new DailyGiftRewardChanceBase(6, <DailyGiftRewardChanceModel>{
            "set": 0,
            "slot": 6,
            "chance": 0.09,
            "chanceHatOwned": 0.09,
            "chanceCapeOwned": 0.09,
            "chanceNametagOwned": 0.09
        }),
        new DailyGiftRewardChanceBase(7, <DailyGiftRewardChanceModel>{
            "set": 0,
            "slot": 7,
            "chance": 0.13,
            "chanceHatOwned": 0.13,
            "chanceCapeOwned": 0.13,
            "chanceNametagOwned": 0.13
        }),
        new DailyGiftRewardChanceBase(8, <DailyGiftRewardChanceModel>{
            "set": 0,
            "slot": 8,
            "chance": 0.55,
            "chanceHatOwned": 0.55,
            "chanceCapeOwned": 0.55,
            "chanceNametagOwned": 0.55
        }),
        new DailyGiftRewardChanceBase(9, <DailyGiftRewardChanceModel>{
            "set": 1,
            "slot": 0,
            "chance": 0.03,
            "chanceHatOwned": 0.04,
            "chanceCapeOwned": 0.04,
            "chanceNametagOwned": 0.05
        }),
        new DailyGiftRewardChanceBase(10, <DailyGiftRewardChanceModel>{
            "set": 1,
            "slot": 1,
            "chance": 0.02,
            "chanceHatOwned": 0.02,
            "chanceCapeOwned": 0.02,
            "chanceNametagOwned": 0
        }),
        new DailyGiftRewardChanceBase(11, <DailyGiftRewardChanceModel>{
            "set": 1,
            "slot": 2,
            "chance": 0.01,
            "chanceHatOwned": 0.01,
            "chanceCapeOwned": 0,
            "chanceNametagOwned": 0.01
        }),
        new DailyGiftRewardChanceBase(12, <DailyGiftRewardChanceModel>{
            "set": 1,
            "slot": 3,
            "chance": 0.01,
            "chanceHatOwned": 0,
            "chanceCapeOwned": 0.01,
            "chanceNametagOwned": 0.01
        }),
        new DailyGiftRewardChanceBase(13, <DailyGiftRewardChanceModel>{
            "set": 1,
            "slot": 4,
            "chance": 0.07,
            "chanceHatOwned": 0.07,
            "chanceCapeOwned": 0.07,
            "chanceNametagOwned": 0.07
        }),
        new DailyGiftRewardChanceBase(14, <DailyGiftRewardChanceModel>{
            "set": 1,
            "slot": 5,
            "chance": 0.09,
            "chanceHatOwned": 0.09,
            "chanceCapeOwned": 0.09,
            "chanceNametagOwned": 0.09
        }),
        new DailyGiftRewardChanceBase(15, <DailyGiftRewardChanceModel>{
            "set": 1,
            "slot": 6,
            "chance": 0.09,
            "chanceHatOwned": 0.09,
            "chanceCapeOwned": 0.09,
            "chanceNametagOwned": 0.09
        }),
        new DailyGiftRewardChanceBase(16, <DailyGiftRewardChanceModel>{
            "set": 1,
            "slot": 7,
            "chance": 0.13,
            "chanceHatOwned": 0.13,
            "chanceCapeOwned": 0.13,
            "chanceNametagOwned": 0.13
        }),
        new DailyGiftRewardChanceBase(17, <DailyGiftRewardChanceModel>{
            "set": 1,
            "slot": 8,
            "chance": 0.55,
            "chanceHatOwned": 0.55,
            "chanceCapeOwned": 0.55,
            "chanceNametagOwned": 0.55
        })    
]
}
