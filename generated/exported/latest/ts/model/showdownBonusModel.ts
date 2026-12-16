import { CountedCurveModel } from './countedCurveModel';
import { GameText } from './gameText';

export interface ShowdownBonusModel {
    text: GameText,
    perCycle: number,
    curve?: CountedCurveModel
}
