import { GameText } from './gameText';
import { KillroyShopBonusModel } from './killroyShopBonusModel';
import { KillroyShopRewardModel } from './killroyShopRewardModel';

export interface KillroySkullShopOfferModel {
    offer: number,
    description: GameText,
    price: number,
    dropsItem: boolean,
    rewardId?: string,
    quantity?: number,
    rewards?: KillroyShopRewardModel[],
    tier?: number,
    unlockedBy?: string,
    unlockedAt?: number,
    bonus?: KillroyShopBonusModel
}
