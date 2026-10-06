import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface BellBonusModel {
    bonusCurve?: LevelCurveModel,
    index: number,
    description: GameText,
    value: number
}
