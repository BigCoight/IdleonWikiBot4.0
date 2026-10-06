import { LevelCurveModel } from './levelCurveModel';

export interface CoralReefFillModel {
    coral: number,
    mark: string,
    expression: string,
    perLevel?: number,
    curve?: LevelCurveModel
}
