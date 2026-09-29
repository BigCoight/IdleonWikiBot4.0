import { StatBonusGrantModel } from './statBonusGrantModel';

export interface StatBonusModel {
    id: string,
    name: string,
    group: string,
    keys?: string[],
    grants?: StatBonusGrantModel[]
}
