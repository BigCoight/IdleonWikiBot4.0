import { GameText } from './gameText';

export interface TomeEpilogueRowModel {
    index: number,
    bonus: GameText,
    bonusMax: number,
    tomeScoreThreshold: number,
    step: number,
    power: number,
    half: number
}
