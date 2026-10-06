import { LevelCurveModel } from './levelCurveModel';

export interface KidBonusModel {
    bonusCurve?: LevelCurveModel,
    kind: string,
    per?: number,
    most?: number,
    half?: number
}
