import { GameText } from './gameText';

export interface SummoningEndlessRoundModel {
    index: number,
    winBonus: number,
    amount: number,
    modifier: GameText,
    modifierDescription: GameText
}
