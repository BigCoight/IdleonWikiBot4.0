import { GoldenFoodEntryModel } from '../model/goldenFoodEntryModel';

export class GoldenFoodEntryBase { constructor(public index: number, public data: GoldenFoodEntryModel) { } }



export const initGoldenFoodEntryRepo = () => {
    return [    
        new GoldenFoodEntryBase(0, <GoldenFoodEntryModel>{
            "item": "PeanutG"
        }),
        new GoldenFoodEntryBase(1, <GoldenFoodEntryModel>{
            "item": "FoodG1"
        }),
        new GoldenFoodEntryBase(2, <GoldenFoodEntryModel>{
            "item": "FoodG2"
        }),
        new GoldenFoodEntryBase(3, <GoldenFoodEntryModel>{
            "item": "FoodG3"
        }),
        new GoldenFoodEntryBase(4, <GoldenFoodEntryModel>{
            "item": "FoodG4"
        }),
        new GoldenFoodEntryBase(5, <GoldenFoodEntryModel>{
            "item": "FoodG5"
        }),
        new GoldenFoodEntryBase(6, <GoldenFoodEntryModel>{
            "item": "FoodG6"
        }),
        new GoldenFoodEntryBase(7, <GoldenFoodEntryModel>{
            "item": "FoodG7"
        }),
        new GoldenFoodEntryBase(8, <GoldenFoodEntryModel>{
            "item": "FoodG8"
        }),
        new GoldenFoodEntryBase(9, <GoldenFoodEntryModel>{
            "item": "FoodG9"
        }),
        new GoldenFoodEntryBase(10, <GoldenFoodEntryModel>{
            "item": "FoodG10"
        }),
        new GoldenFoodEntryBase(11, <GoldenFoodEntryModel>{
            "item": "FoodG11"
        }),
        new GoldenFoodEntryBase(12, <GoldenFoodEntryModel>{
            "item": "FoodG12"
        }),
        new GoldenFoodEntryBase(13, <GoldenFoodEntryModel>{
            "item": "FoodG13"
        }),
        new GoldenFoodEntryBase(14, <GoldenFoodEntryModel>{
            "item": "FoodG14"
        }),
        new GoldenFoodEntryBase(15, <GoldenFoodEntryModel>{
            "item": "FoodG15"
        }),
        new GoldenFoodEntryBase(16, <GoldenFoodEntryModel>{
            "item": "ButterBar"
        })    
]
}
