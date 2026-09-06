import { GameText } from './gameText';

export interface GemShopItemModel {
    item: string,
    shopName: GameText,
    description: GameText,
    cost?: number,
    x1?: number,
    maxPurchases: number,
    quantity: number,
    costIncrement?: number,
    tab?: string,
    section?: string,
    slot?: number
}
