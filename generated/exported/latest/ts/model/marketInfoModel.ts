import { GameText } from './gameText';

export interface MarketInfoModel {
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
