import { GameText } from './gameText';

export interface PoppyBonusModel {
    index: number,
    bonus: GameText,
    amount?: number
}
