import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface BreedingShinyBonusModel {
    bonusCurve?: LevelCurveModel,
    index: number,
    description: GameText,
    perLevel: number
}
