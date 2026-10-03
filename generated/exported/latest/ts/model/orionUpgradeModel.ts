import { GameText } from './gameText';

export interface OrionUpgradeModel {
    name: GameText,
    cost: number,
    costExponent: number,
    unlock?: number,
    description: GameText,
    bonusPerLevel: number,
    fillPerLevel?: number
}
