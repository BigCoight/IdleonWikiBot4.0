import { ComponentModel } from './componentModel';
import { DetailedComponentModel } from './detailedComponentModel';

export interface DetailedRecipeModel {
    steps: DetailedComponentModel[],
    totals?: ComponentModel[]
}
