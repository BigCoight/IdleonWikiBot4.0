import { BoxAmountModel } from './boxAmountModel';
import { BoxCountsModel } from './boxCountsModel';

export interface BoxCountBandModel {
    counts: BoxCountsModel[],
    amount: BoxAmountModel
}
