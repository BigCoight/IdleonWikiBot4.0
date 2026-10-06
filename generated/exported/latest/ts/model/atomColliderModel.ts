import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface AtomColliderModel {
    bonusCurve?: LevelCurveModel,
    name: GameText,
    growthFactor: number,
    baseExponent: number,
    baseCost: number,
    bonusPerLv: number,
    desc: GameText
}
