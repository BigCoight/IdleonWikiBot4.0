import { GameText } from './gameText';

export interface BallotBonusModel {
    index: number,
    description: GameText,
    bonus: number,
    requirement: number
}
