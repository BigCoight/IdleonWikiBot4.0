import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface BigFishBonusModel {
    bonusCurve?: LevelCurveModel,
    name: GameText,
    description: GameText,
    maxBonus: number,
    costExponent: number
}
