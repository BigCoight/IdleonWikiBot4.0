import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface SummoningUpgradeModel {
    bonusCurve?: LevelCurveModel,
    screenX: number,
    screenY: number,
    colour: number,
    name: GameText,
    cost: number,
    costExponent: number,
    bonusQuantity: number,
    summonLevelReq: number,
    maxLevel: number,
    idReq: number,
    bonus: GameText,
    discount?: boolean
}
