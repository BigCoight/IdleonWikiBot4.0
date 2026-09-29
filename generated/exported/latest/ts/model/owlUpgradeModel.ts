import { GameText } from './gameText';

export interface OwlUpgradeModel {
    name: GameText,
    cost: number,
    costExponent: number,
    unlock?: number,
    description: GameText,
    bonusPerLevel: number
}
