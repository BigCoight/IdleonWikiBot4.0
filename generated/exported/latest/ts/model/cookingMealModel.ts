import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface CookingMealModel {
    bonusCurve?: LevelCurveModel,
    name: GameText,
    cookingReq: number,
    bonusQty: number,
    bonusText: GameText,
    description: GameText,
    bonusKey: GameText
}
