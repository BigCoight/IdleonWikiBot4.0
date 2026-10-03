import { AlchemyShopStepModel } from './alchemyShopStepModel';

export interface AlchemyShopRewardModel {
    index: number,
    steps?: AlchemyShopStepModel[],
    item?: string,
    quantity?: number
}
