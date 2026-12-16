import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';
import { RulePriceModel } from './rulePriceModel';

export interface MajikRowModel {
    bonusCurve?: LevelCurveModel,
    group: number,
    index: number,
    bonusPerLevel: number,
    name: GameText,
    description: GameText,
    enhanceMaxLevel?: number,
    bonus?: RulePriceModel
}
