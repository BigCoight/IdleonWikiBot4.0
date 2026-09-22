import { GameText } from './gameText';

export interface GamingPaletteModel {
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
