import { JadeEmporiumRulesModel } from '../model/jadeEmporiumRulesModel';

export class JadeEmporiumRulesBase { constructor(public index: number, public data: JadeEmporiumRulesModel) { } }



export const initJadeEmporiumRulesRepo = () => {
    return [    
        new JadeEmporiumRulesBase(0, <JadeEmporiumRulesModel>{
            "goldenFoods": [
                "PeanutG",
                "ButterBar",
                "FoodG1",
                "FoodG2",
                "FoodG3",
                "FoodG4",
                "FoodG5",
                "FoodG6",
                "FoodG7",
                "FoodG8",
                "FoodG9",
                "FoodG10",
                "FoodG11",
                "FoodG12",
                "FoodG13",
                "FoodG14",
                "FoodG15"
            ]
        })    
]
}
