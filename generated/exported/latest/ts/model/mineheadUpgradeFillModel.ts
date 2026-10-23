import { LevelCurveModel } from './levelCurveModel';

export interface MineheadUpgradeFillModel {
    row: number,
    curve?: LevelCurveModel,
    shows?: string,
    doubledBy?: string,
    words?: string[],
    unit?: string,
    sentence?: string
}
