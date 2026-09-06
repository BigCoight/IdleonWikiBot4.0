import { GameText } from './gameText';

export interface DreamChallengeModel {
    challenge: GameText,
    req: number,
    reward: GameText,
    filler: GameText
}
