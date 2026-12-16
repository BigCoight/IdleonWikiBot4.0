import { CardPackSummaryModel } from './cardPackSummaryModel';
import { GameText } from './gameText';

export interface GemShopListingModel {
    order: number,
    item: string,
    shopName: GameText,
    description: GameText,
    cost: number,
    purchaseIndex?: number,
    quantity: number,
    costIncrement: number,
    tab: string,
    section: string,
    slot: number,
    itemId?: string,
    limit?: number,
    pack?: CardPackSummaryModel
}
