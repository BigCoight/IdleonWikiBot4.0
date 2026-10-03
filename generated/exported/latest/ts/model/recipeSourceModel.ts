import { RecipeSourceKindEnum } from '../enum/recipeSourceKindEnum';

export interface RecipeSourceModel {
    kind: RecipeSourceKindEnum,
    reference?: string,
    quest?: string,
    world?: number,
    order?: number,
    chance?: number
}
