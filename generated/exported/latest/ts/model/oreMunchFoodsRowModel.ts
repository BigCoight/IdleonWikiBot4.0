import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';
import { RulePriceModel } from './rulePriceModel';

export interface OreMunchFoodsRowModel {
    bonusCurve?: LevelCurveModel,
    muncher: number,
    food: number,
    name: GameText,
    baseCost: number,
    costGrowth: number,
    bonusPerLevel: number,
    effect: GameText,
    cost?: RulePriceModel,
    rank?: number,
    costItem?: string
}
