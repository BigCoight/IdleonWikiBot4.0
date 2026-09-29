import { ItemUsageModel } from './itemUsageModel';

export interface ItemUsesModel {
    item: string,
    displayName?: string,
    uses?: ItemUsageModel[]
}
