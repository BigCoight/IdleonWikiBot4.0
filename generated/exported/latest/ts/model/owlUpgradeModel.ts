import { GameText } from './gameText';

export interface OwlUpgradeModel {
    name: GameText,
    x0: number,
    x1: number,
    unlock?: number,
    bonus: GameText,
    description: GameText,
    x2: number
}
