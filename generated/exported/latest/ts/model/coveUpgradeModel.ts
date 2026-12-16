import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface CoveUpgradeModel {
    bonusCurve?: LevelCurveModel,
    index: number,
    name: GameText,
    description: GameText,
    bonusPerLevel: number,
    costBase: number,
    dollarCurve?: LevelCurveModel
}
