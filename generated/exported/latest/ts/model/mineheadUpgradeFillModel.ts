import { LevelCurveModel } from './levelCurveModel';

export interface MineheadUpgradeFillModel {
    row: number,
    curve?: LevelCurveModel,
    words?: string[],
    unit?: string,
    sentence?: string
}
