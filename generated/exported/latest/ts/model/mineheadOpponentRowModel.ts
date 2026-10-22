import { GameText } from './gameText';

export interface MineheadOpponentRowModel {
    position: number,
    opponentId: number,
    name: GameText,
    ordinal: GameText,
    title: GameText,
    bonus: GameText,
    bonusAmount: number,
    hitPoints?: number,
    depthCharges?: number
}
