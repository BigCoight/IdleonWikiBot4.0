import { BoxAmountModel } from './boxAmountModel';
import { BoxCountBandModel } from './boxCountBandModel';

export interface BoxRowModel {
    items: string[],
    chance?: number,
    amount: BoxAmountModel,
    byCount?: BoxCountBandModel[]
}
