import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface FarmingLandRankUpgradeModel {
    bonusCurve?: LevelCurveModel,
    index: number,
    name: GameText,
    description: GameText,
    value: number,
    rankRequired: number,
    curveMost?: number,
    curveHalf?: number
}
