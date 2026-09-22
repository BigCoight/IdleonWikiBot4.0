import { GameText } from './gameText';

export interface ZenithMarketModel {
    name: GameText,
    unlockCost: number,
    costExponent: number,
    maxLevel: number,
    bonusPerLevel: number,
    filler: number,
    description: GameText
}
