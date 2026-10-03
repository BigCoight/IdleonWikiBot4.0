import { CookingRecipeComboModel } from './cookingRecipeComboModel';

export interface CookingRecipeModel {
    meal: number,
    bestLuck?: CookingRecipeComboModel,
    bestFire?: CookingRecipeComboModel,
    earliest?: CookingRecipeComboModel
}
