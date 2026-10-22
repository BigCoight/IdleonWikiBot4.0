import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface DivinityGodModel {
    bonusCurve?: LevelCurveModel,
    name: GameText,
    majorBonus: GameText,
    passiveBonus: GameText,
    passiveMax: number,
    blessingBaseCost: number,
    blessingIncrement: number,
    blessingBonus: GameText,
    preUnlockMessage: GameText,
    x: number,
    y: number,
    linkX: number,
    linkY: number,
    hueAdjust: number,
    bonusIndex: number,
    blessingPerLevel: number,
    grantedMajor?: string,
    grantedPassive?: string,
    grantedPassiveMax?: number,
    passiveCurve?: LevelCurveModel,
    blessingCurve?: LevelCurveModel,
    blessingCurrency?: string,
    blessingMaxLevel?: number,
    blessingScaleLow?: number,
    blessingScaleHigh?: number
}
