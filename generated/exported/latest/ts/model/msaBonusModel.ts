import { LevelCurveModel } from './levelCurveModel';

export interface MsaBonusModel {
    bonusCurve?: LevelCurveModel,
    index: number,
    gate: string,
    gateIndex: number,
    perTenWaves: number,
    wavesBefore: number,
    text?: string,
    stated?: number
}
