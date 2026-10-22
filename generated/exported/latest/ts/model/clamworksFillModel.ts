import { LevelCurveModel } from './levelCurveModel';

export interface ClamworksFillModel {
    key: string,
    place: number,
    page: number,
    curve?: LevelCurveModel,
    shows?: string,
    formula?: string
}
