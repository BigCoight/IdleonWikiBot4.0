import { GameText } from './gameText';

export interface FarmingMarketUpgradeModel {
    name: GameText,
    bonus: GameText,
    cropId: number,
    cropIdIncrement: number,
    cost: number,
    costExponent: number,
    cropReq: number,
    maxLevel: number,
    bonusPerLevel: number
}
