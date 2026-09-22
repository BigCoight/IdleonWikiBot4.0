import { GameText } from './gameText';

export interface OrbletMarketUpgradeModel {
    name: GameText,
    baseCost: number,
    costScaling: number,
    maxLevel: number,
    bonusPerLevel: number,
    filler: number,
    description: GameText
}
