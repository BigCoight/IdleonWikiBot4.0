import { GameText } from './gameText';

export interface ClamworksScurgeUpgradeModel {
    index: number,
    name?: string,
    description: GameText,
    bonusPerLevel: number,
    cost: number,
    levelRequired: number
}
