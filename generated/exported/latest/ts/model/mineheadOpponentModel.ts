import { GameText } from './gameText';

export interface MineheadOpponentModel {
    position: number,
    opponentId: number,
    name: GameText,
    ordinal: GameText,
    title: GameText,
    bonus: GameText,
    bonusAmount: number
}
