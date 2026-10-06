import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface CoveUpgradeModel {
    bonusCurve?: LevelCurveModel,
    index: number,
    page: number,
    name: GameText,
    description: GameText,
    bonusPerLevel: number,
    costBase: number,
    dollarCurve?: LevelCurveModel
}
