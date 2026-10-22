import { LevelCurveModel } from './levelCurveModel';

export interface SushiUpgradeFillModel {
    row: number,
    curve?: LevelCurveModel,
    shows?: string,
    doubledBy?: string
}
