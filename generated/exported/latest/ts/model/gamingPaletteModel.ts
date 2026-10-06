import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface GamingPaletteModel {
    bonusCurve?: LevelCurveModel,
    red: number,
    green: number,
    blue: number,
    name: GameText,
    bonusValue: number,
    usesDecay: number,
    levelUpBase: number,
    levelUpExponent: number,
    unlockChanceBase: number,
    filler: number,
    bonus: GameText
}
