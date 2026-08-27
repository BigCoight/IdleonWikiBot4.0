import { RecipeModel } from './recipeModel';
import { SourceModel } from './sourceModel';

export interface ItemModel {
    internalName: string,
    displayName?: string,
    recipe?: RecipeModel,
    sources?: SourceModel[],
    setName?: string,
    slabOrder?: number
}
