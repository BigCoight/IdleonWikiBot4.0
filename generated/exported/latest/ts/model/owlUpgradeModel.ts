import { GameText } from './gameText';

export interface OwlUpgradeModel {
    name: GameText,
    cost: number,
    costExponent: number,
    unlock?: number,
    bonus: GameText,
    description: GameText,
    x2: number
}
