import { GameText } from './gameText';

export interface MenagerieBoostModel {
    position: number,
    text: GameText,
    perLevel: number,
    rank: number,
    growth: number,
    costFormula: string,
    firstCost: number
}
