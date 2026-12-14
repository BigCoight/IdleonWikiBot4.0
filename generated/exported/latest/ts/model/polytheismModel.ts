import { LevelCurveModel } from './levelCurveModel';

export interface PolytheismModel {
    talent: number,
    name: string,
    bonus: LevelCurveModel,
    factor: string
}
