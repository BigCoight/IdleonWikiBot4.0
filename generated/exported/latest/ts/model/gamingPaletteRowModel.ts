import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface GamingPaletteRowModel {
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
    bonus: GameText,
    page?: number,
    row?: number,
    column?: number,
    shifted?: boolean,
    read?: boolean
}
