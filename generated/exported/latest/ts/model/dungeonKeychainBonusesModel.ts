import { DungeonKeychainBonusModel } from './dungeonKeychainBonusModel';

export interface DungeonKeychainBonusesModel {
    name: string,
    bonuses?: DungeonKeychainBonusModel[],
    displayName?: string,
    tier?: number
}
