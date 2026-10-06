import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface PoppyBonusModel {
    bonusCurve?: LevelCurveModel,
    index: number,
    bonus: GameText,
    amount?: number
}
