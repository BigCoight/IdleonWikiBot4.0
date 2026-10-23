import { LevelCurveModel } from './levelCurveModel';

export interface FountainUpgradeFillModel {
    water: number,
    index: number,
    curve?: LevelCurveModel,
    shows?: string
}
