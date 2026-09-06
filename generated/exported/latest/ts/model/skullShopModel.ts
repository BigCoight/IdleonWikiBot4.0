import { GameText } from './gameText';

export interface SkullShopModel {
    description: GameText,
    baseCost: number,
    costInc: number,
    rewardId: GameText,
    qty: number
}
