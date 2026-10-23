import { LevelCurveModel } from './levelCurveModel';

export interface JellyUpgradeFillModel {
    row: number,
    curve?: LevelCurveModel,
    shows?: string,
    doubledBy?: string
}
