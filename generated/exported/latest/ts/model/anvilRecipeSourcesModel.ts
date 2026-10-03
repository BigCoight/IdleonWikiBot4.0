import { RecipeSourceModel } from './recipeSourceModel';

export interface AnvilRecipeSourcesModel {
    tab: number,
    recipe: number,
    sources?: RecipeSourceModel[]
}
