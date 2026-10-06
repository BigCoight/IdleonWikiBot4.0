import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface OrbletMarketUpgradeModel {
    bonusCurve?: LevelCurveModel,
    name: GameText,
    baseCost: number,
    costScaling: number,
    maxLevel: number,
    bonusPerLevel: number,
    filler: number,
    description: GameText
}
