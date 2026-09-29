import { GameText } from './gameText';

export interface CosmoUpgradeModel {
    group: number,
    index: number,
    bonusPerLevel: number,
    name: GameText,
    description: GameText,
    enhanceMaxLevel?: number
}
