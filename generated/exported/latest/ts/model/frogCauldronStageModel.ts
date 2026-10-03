import { FrogIngredientModel } from './frogIngredientModel';

export interface FrogCauldronStageModel {
    stage: number,
    ingredients?: FrogIngredientModel[]
}
