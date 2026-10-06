import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface OrionBonusModel {
    bonusCurve?: LevelCurveModel,
    index: number,
    bonus: GameText,
    amount?: number
}
