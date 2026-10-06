import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface CosmoUpgradeModel {
    bonusCurve?: LevelCurveModel,
    group: number,
    index: number,
    bonusPerLevel: number,
    name: GameText,
    description: GameText,
    enhanceMaxLevel?: number
}
