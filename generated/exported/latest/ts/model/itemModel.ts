import { AnyBaseItemModel } from './baseItemModel';
import { ItemSetModel } from './itemSetModel';
import { ItemSourceModel } from './itemSourceModel';
import { RecipeModel } from './recipeModel';

export interface ItemModel {
    internalName: string,
    displayName?: string,
    specific?: AnyBaseItemModel,
    recipe?: RecipeModel,
    sources?: ItemSourceModel[],
    itemSet?: ItemSetModel,
    slabOrder?: number
}
