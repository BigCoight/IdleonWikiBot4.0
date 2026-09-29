import { GameText } from './gameText';

export interface TomeEpilogueBonusModel {
    index: number,
    bonus: GameText,
    bonusMax: number,
    tomeScoreThreshold: number
}
