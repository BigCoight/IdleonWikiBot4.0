import { GameText } from './gameText';

export interface ZenithMarketUpgradeModel {
    name: GameText,
    unlockCost: number,
    costExponent: number,
    maxLevel: number,
    bonusPerLevel: number,
    filler: number,
    description: GameText
}
