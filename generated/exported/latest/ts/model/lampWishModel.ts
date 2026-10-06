import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface LampWishModel {
    name: GameText,
    baseCost: number,
    costIncrement: number,
    unreadColumn3: number,
    desc: GameText,
    markCurves?: Record<string, LevelCurveModel>
}
