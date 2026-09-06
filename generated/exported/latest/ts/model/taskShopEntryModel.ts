import { GameText } from './gameText';

export interface TaskShopEntryModel {
    description1: GameText,
    description2: GameText,
    x1: number,
    x2: number,
    x3: number,
    x4: number,
    x5: GameText,
    x6: GameText,
    reward: string,
    x7: number,
    shop?: number
}
