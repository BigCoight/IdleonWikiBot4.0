import { KeychainBonusModel } from './keychainBonusModel';

export interface KeychainBonusesModel {
    name: string,
    bonuses?: KeychainBonusModel[],
    displayName?: string
}
