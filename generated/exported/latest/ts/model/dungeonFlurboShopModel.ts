import { GameText } from './gameText';

export interface DungeonFlurboShopModel {
    intId: GameText,
    cost: number,
    noPurchases: number,
    displayName: GameText,
    description: GameText,
    lock?: string
}
