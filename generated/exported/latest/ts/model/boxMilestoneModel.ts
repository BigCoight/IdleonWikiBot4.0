import { BoxAmountModel } from './boxAmountModel';

export interface BoxMilestoneModel {
    items: string[],
    amount: BoxAmountModel,
    start: number,
    to?: number,
    once?: boolean
}
