import { AnyBaseItemModel } from './baseItemModel';
import { ItemSetModel } from './itemSetModel';
import { RecipeModel } from './recipeModel';
import { SourceModel } from './sourceModel';

export interface ItemModel {
    internalName: string,
    displayName?: string,
    specific?: AnyBaseItemModel,
    recipe?: RecipeModel,
    sources?: SourceModel[],
    itemSet?: ItemSetModel,
    slabOrder?: number
}
