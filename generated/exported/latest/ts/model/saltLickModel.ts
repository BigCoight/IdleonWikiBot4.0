import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface SaltLickModel {
    bonusCurve?: LevelCurveModel,
    item: GameText,
    desc: GameText,
    baseCost: number,
    baseBonus: number,
    maxLevel: number,
    costInc: number,
    displayName?: string
}
