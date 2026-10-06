import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface FarmingStickerModel {
    bonusCurve?: LevelCurveModel,
    index: number,
    name: GameText,
    description: GameText,
    valuePerSticker: number,
    seed?: string
}
