import { GameText } from './gameText';

export interface PlushieLevelBonusModel {
    text: GameText,
    bonus?: number,
    amount?: number
}
