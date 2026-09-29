import { GameText } from './gameText';

export interface AlchemySigilModel {
    name: GameText,
    unlockCost: number,
    boostCost: number,
    unlockBonus: number,
    boostBonus: number,
    filler: GameText,
    desc: GameText,
    level2Cost?: number,
    level2Bonus?: number,
    level3Cost?: number,
    level3Bonus?: number,
    level4Cost?: number,
    level4Bonus?: number
}
