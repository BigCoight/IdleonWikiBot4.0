import { GameText } from './gameText';

export interface ArcadeRewardModel {
    tier: number,
    id: GameText,
    amount: string,
    chance: number
}
