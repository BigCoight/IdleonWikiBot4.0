import { GameText } from './gameText';

export interface BigFishBonusModel {
    name: GameText,
    description: GameText,
    maxBonus: number,
    costExponent: number
}
