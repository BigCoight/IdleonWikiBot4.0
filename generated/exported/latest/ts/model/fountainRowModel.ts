import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';
import { RulePriceModel } from './rulePriceModel';

export interface FountainRowModel {
    bonusCurve?: LevelCurveModel,
    group: number,
    index: number,
    canMarbleize?: boolean,
    name: GameText,
    unlockedBy: number,
    position: string,
    currency: number,
    baseCost: number,
    costMultiplier: number,
    bonusPerLevel: number,
    description: GameText,
    cost?: RulePriceModel,
    marbleCost?: RulePriceModel,
    dollarCurve?: LevelCurveModel,
    dollarShows?: string
}
