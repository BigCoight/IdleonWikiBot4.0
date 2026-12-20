import { ComponentModel } from './componentModel';
import { DetailedRecipeModel } from './detailedRecipeModel';

export interface RecipeModel {
    internalName: string,
    components: ComponentModel[],
    displayName?: string,
    levelReqToCraft?: number,
    expGiven?: number,
    craftNumber: number,
    tab: number,
    sellPrice?: number,
    detailedRecipe?: DetailedRecipeModel,
    defined?: boolean
}
