import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface EmperorBonusModel {
    bonusCurve?: LevelCurveModel,
    id: number,
    bonus: GameText,
    value: number,
    awardedAt: number[]
}
