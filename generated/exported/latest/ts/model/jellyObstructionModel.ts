import { GameText } from './gameText';

export interface JellyObstructionModel {
    position: number,
    name: GameText,
    bonus: GameText,
    bonusAmount: number
}
