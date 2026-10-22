import { GameText } from './gameText';

export interface MenagerieUnlockModel {
    position: number,
    text: GameText,
    hover?: string,
    cost: number,
    rank: number,
    odds?: number
}
