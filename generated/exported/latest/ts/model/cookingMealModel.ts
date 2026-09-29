import { GameText } from './gameText';

export interface CookingMealModel {
    name: GameText,
    cookingReq: number,
    bonusQty: number,
    bonusText: GameText,
    description: GameText,
    bonusKey: GameText
}
