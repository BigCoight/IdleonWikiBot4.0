import { BirthdayGiftDropModel } from '../model/birthdayGiftDropModel';

export class BirthdayGiftDropBase { constructor(public index: number, public data: BirthdayGiftDropModel) { } }



export const initBirthdayGiftDropFacts = () => {
    return [    
        new BirthdayGiftDropBase(0, <BirthdayGiftDropModel>{
            "item": "ResetFrag",
            "chance": 0.04,
            "below": 4,
            "doubleChance": 0.2,
            "doubleTimes": 2,
            "talent": 25
        }),
        new BirthdayGiftDropBase(1, <BirthdayGiftDropModel>{
            "item": "Timecandy1",
            "chance": 0.06,
            "below": 10,
            "doubleChance": 0.2,
            "doubleTimes": 2,
            "talent": 25
        }),
        new BirthdayGiftDropBase(2, <BirthdayGiftDropModel>{
            "item": "Timecandy2",
            "chance": 0.03,
            "below": 13,
            "doubleChance": 0.2,
            "doubleTimes": 2,
            "talent": 25
        }),
        new BirthdayGiftDropBase(3, <BirthdayGiftDropModel>{
            "item": "Timecandy3",
            "chance": 0.015,
            "below": 14.5,
            "doubleChance": 0.2,
            "doubleTimes": 2,
            "talent": 25
        }),
        new BirthdayGiftDropBase(4, <BirthdayGiftDropModel>{
            "item": "Timecandy4",
            "chance": 0.005,
            "below": 15,
            "doubleChance": 0.2,
            "doubleTimes": 2,
            "talent": 25
        }),
        new BirthdayGiftDropBase(5, <BirthdayGiftDropModel>{
            "item": "FoodPotYe2",
            "chance": 0.15,
            "below": 30,
            "doubleChance": 0.2,
            "doubleTimes": 2,
            "talent": 25
        }),
        new BirthdayGiftDropBase(6, <BirthdayGiftDropModel>{
            "item": "ExpBalloon1",
            "chance": 0.1,
            "below": 40,
            "doubleChance": 0.2,
            "doubleTimes": 2,
            "talent": 25
        }),
        new BirthdayGiftDropBase(7, <BirthdayGiftDropModel>{
            "item": "ExpBalloon2",
            "chance": 0.06,
            "below": 46,
            "doubleChance": 0.2,
            "doubleTimes": 2,
            "talent": 25
        }),
        new BirthdayGiftDropBase(8, <BirthdayGiftDropModel>{
            "item": "PremiumGem",
            "chance": 0.54,
            "below": undefined,
            "doubleChance": 0.2,
            "doubleTimes": 2,
            "talent": 25
        })    
]
}
