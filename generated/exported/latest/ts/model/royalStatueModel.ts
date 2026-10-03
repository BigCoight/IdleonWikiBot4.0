import { GameText } from './gameText';

export interface RoyalStatueModel {
    index: number,
    description: GameText,
    baseBonus: number,
    bonusPerLevel: number
}
