import { FlairCostModel } from './flairCostModel';

export interface StatueFlairListingModel {
    position: number,
    statue: string,
    marble: string,
    costs: FlairCostModel[],
    multis: number[],
    unlockedBy: string
}
