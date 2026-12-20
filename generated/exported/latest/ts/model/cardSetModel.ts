import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface CardSetModel {
    bonusCurve?: LevelCurveModel,
    name: string,
    bonus: GameText,
    scaling: number,
    image: string
}
