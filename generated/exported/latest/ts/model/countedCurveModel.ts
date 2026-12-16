import { LevelCurveModel } from './levelCurveModel';

export interface CountedCurveModel {
    curve: LevelCurveModel,
    counter?: string,
    offset?: number
}
