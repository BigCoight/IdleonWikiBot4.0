import { GameText } from './gameText';

export interface LimitedSpecialsOfferModel {
    slot: number,
    item: string,
    name: GameText,
    description: GameText,
    cost: number,
    costIncrement: number,
    maxPurchases: number,
    quantity: number
}
