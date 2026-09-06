import { GameText } from './gameText';

export interface EmperorBonusModel {
    id: number,
    bonus: GameText,
    value: number,
    awardedAt: number[]
}
