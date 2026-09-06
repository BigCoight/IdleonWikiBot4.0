import { GameText } from './gameText';

export interface FlurboShopModel {
    intId: GameText,
    cost: number,
    noPurchases: number,
    displayName: GameText,
    description: GameText
}
