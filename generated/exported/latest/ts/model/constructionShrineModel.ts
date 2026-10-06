import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface ConstructionShrineModel {
    bonusCurve?: LevelCurveModel,
    name: GameText,
    desc: GameText,
    baseBonus: number,
    increment: number,
    misc: number
}
