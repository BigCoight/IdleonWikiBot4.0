import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface CardModel {
    bonusCurve?: LevelCurveModel,
    monster: string,
    id: string,
    tierRequirement: number,
    effect: GameText,
    bonus: number,
    displayName?: string,
    category?: string,
    order?: number
}
