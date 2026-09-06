import { GameText } from './gameText';

export interface GameClassModel {
    index: number,
    name: GameText,
    familyBonus: GameText,
    x1?: number,
    x2?: number,
    familyScaling: GameText,
    x3: GameText,
    x4: GameText,
    x5: GameText,
    accountBonus?: GameText,
    accountBonusLevel?: number,
    promotions?: number[]
}
