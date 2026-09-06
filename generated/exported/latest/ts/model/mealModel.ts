import { GameText } from './gameText';

export interface MealModel {
    name: GameText,
    cookingReq: number,
    bonusQty: number,
    bonusText: GameText,
    description: GameText,
    bonusKey: GameText
}
