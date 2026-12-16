import { PackMulePartModel } from './packMulePartModel';

export interface PackMuleCraftModel {
    list: string,
    order: number,
    item: string,
    smithing: number,
    materials: PackMulePartModel[],
    reaches?: number
}
