import { GameText } from './gameText';

export interface LampWishModel {
    index: number,
    name: GameText,
    baseCost: number,
    costIncrement: number,
    unreadColumn3: number,
    desc: GameText
}
