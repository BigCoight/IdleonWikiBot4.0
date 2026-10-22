import { LevelCurveModel } from './levelCurveModel';

export interface CompassUpgradeFillModel {
    index: number,
    bonus?: LevelCurveModel,
    dollar?: LevelCurveModel,
    dollarReadsSave?: boolean,
    shows?: string
}
