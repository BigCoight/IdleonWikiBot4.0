import { GameText } from './gameText';

export interface SigilModel {
    name: GameText,
    unlockCost: number,
    boostCost: number,
    unlockBonus: number,
    boostBonus: number,
    filler: GameText,
    desc: GameText,
    x1?: number,
    x2?: number,
    x3?: number,
    x4?: number,
    x5?: number,
    x6?: number
}
