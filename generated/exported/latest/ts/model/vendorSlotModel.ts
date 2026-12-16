import { GameText } from './gameText';

export interface VendorSlotModel {
    slot: string,
    shop: GameText,
    number: number,
    item: string,
    price?: number,
    stock: number
}
