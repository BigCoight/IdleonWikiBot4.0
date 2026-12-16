import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';
import { RulePriceModel } from './rulePriceModel';

export interface CoveRowModel {
    bonusCurve?: LevelCurveModel,
    index: number,
    name: GameText,
    description: GameText,
    bonusPerLevel: number,
    costBase: number,
    dollarCurve?: LevelCurveModel,
    cost?: RulePriceModel,
    costTimes?: number
}
