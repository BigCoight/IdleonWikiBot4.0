import { StandBonusModel } from './standBonusModel';

export interface StandItemModel {
    item: string,
    displayName?: string,
    bonuses?: StandBonusModel[],
    autoDeposit: boolean
}
