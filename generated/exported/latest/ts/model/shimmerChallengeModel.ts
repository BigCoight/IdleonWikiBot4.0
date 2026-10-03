import { GameText } from './gameText';

export interface ShimmerChallengeModel {
    index: number,
    challenge: GameText,
    threshold: number,
    shimmersAtThreshold: number,
    mostShimmers: number,
    scoreForMost: number
}
