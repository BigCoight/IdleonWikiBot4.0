import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface ZenithMarketUpgradeModel {
    bonusCurve?: LevelCurveModel,
    name: GameText,
    unlockCost: number,
    costExponent: number,
    maxLevel: number,
    bonusPerLevel: number,
    filler: number,
    description: GameText
}
