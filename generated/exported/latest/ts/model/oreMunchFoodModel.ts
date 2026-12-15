import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface OreMunchFoodModel {
    bonusCurve?: LevelCurveModel,
    muncher: number,
    food: number,
    name: GameText,
    baseCost: number,
    costGrowth: number,
    bonusPerLevel: number,
    effect: GameText
}
