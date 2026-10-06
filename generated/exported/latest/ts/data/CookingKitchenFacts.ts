import { CookingKitchenModel } from '../model/cookingKitchenModel';

export class CookingKitchenBase { constructor(public index: number, public data: CookingKitchenModel) { } }



export const initCookingKitchenFacts = () => {
    return [    
        new CookingKitchenBase(0, <CookingKitchenModel>{
            "kitchen": 0,
            "coinCost": undefined,
            "speedSpice": 0,
            "fireSpice": 1,
            "luckSpice": 2
        }),
        new CookingKitchenBase(1, <CookingKitchenModel>{
            "kitchen": 1,
            "coinCost": 8200000,
            "speedSpice": 2,
            "fireSpice": 3,
            "luckSpice": 4
        }),
        new CookingKitchenBase(2, <CookingKitchenModel>{
            "kitchen": 2,
            "coinCost": 75000000,
            "speedSpice": 4,
            "fireSpice": 5,
            "luckSpice": 6
        }),
        new CookingKitchenBase(3, <CookingKitchenModel>{
            "kitchen": 3,
            "coinCost": 400000000,
            "speedSpice": 6,
            "fireSpice": 7,
            "luckSpice": 8
        }),
        new CookingKitchenBase(4, <CookingKitchenModel>{
            "kitchen": 4,
            "coinCost": 8000000000,
            "speedSpice": 8,
            "fireSpice": 9,
            "luckSpice": 10
        }),
        new CookingKitchenBase(5, <CookingKitchenModel>{
            "kitchen": 5,
            "coinCost": 50000000000,
            "speedSpice": 10,
            "fireSpice": 11,
            "luckSpice": 12
        }),
        new CookingKitchenBase(6, <CookingKitchenModel>{
            "kitchen": 6,
            "coinCost": 2130000000000,
            "speedSpice": 12,
            "fireSpice": 13,
            "luckSpice": 14
        }),
        new CookingKitchenBase(7, <CookingKitchenModel>{
            "kitchen": 7,
            "coinCost": 60000000000000,
            "speedSpice": 14,
            "fireSpice": 15,
            "luckSpice": 16
        }),
        new CookingKitchenBase(8, <CookingKitchenModel>{
            "kitchen": 8,
            "coinCost": 2000000000000000,
            "speedSpice": 16,
            "fireSpice": 17,
            "luckSpice": 18
        }),
        new CookingKitchenBase(9, <CookingKitchenModel>{
            "kitchen": 9,
            "coinCost": 1e+17,
            "speedSpice": 18,
            "fireSpice": 19,
            "luckSpice": 20
        })    
]
}
