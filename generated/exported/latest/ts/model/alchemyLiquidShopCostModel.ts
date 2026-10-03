import { GameText } from './gameText';

export interface AlchemyLiquidShopCostModel {
    item: number,
    name: GameText,
    purchase: number,
    liquids?: string[],
    costs?: number[]
}
