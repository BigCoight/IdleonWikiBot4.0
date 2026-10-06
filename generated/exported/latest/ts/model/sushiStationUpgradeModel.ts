import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface SushiStationUpgradeModel {
    bonusCurve?: LevelCurveModel,
    name: GameText,
    maxLevel: number,
    costExponent: number,
    bonusPerLevel: number,
    costMultiplier: number,
    description: GameText,
    displayOrder?: number,
    dollarCurve?: LevelCurveModel
}
