import { GameText } from './gameText';

export interface SkullShopItemModel {
    description: GameText,
    baseCost: number,
    costInc: number,
    rewardId: GameText,
    qty: number
}
