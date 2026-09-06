import { BonusGrantModel } from './bonusGrantModel';

export interface BonusModel {
    id: string,
    name: string,
    group: string,
    keys?: string[],
    grants?: BonusGrantModel[]
}
