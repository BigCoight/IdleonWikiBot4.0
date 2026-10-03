import { CookingRulesModel } from '../model/cookingRulesModel';

export class CookingRulesBase { constructor(public index: number, public data: CookingRulesModel) { } }



export const initCookingRulesRepo = () => {
    return [    
        new CookingRulesBase(0, <CookingRulesModel>{
            "spiceRecipeNumbers": [
                0,
                3,
                5,
                8,
                10,
                13,
                15,
                19,
                20,
                23,
                27,
                31,
                33,
                37,
                41,
                45,
                48,
                50,
                53,
                56,
                58,
                60,
                63,
                66,
                70,
                73
            ],
            "newRecipeOdds": [
                1,
                0.2,
                0.1,
                0.05,
                0.02,
                0.01,
                0.004,
                0.001,
                0.0005,
                0.0003
            ]
        })    
]
}
