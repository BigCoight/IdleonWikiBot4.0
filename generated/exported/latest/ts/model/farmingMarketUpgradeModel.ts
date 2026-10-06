import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface FarmingMarketUpgradeModel {
    bonusCurve?: LevelCurveModel,
    name: GameText,
    bonus: GameText,
    cropId: number,
    cropIdIncrement: number,
    cost: number,
    costExponent: number,
    cropReq: number,
    maxLevel: number,
    bonusPerLevel: number
}
