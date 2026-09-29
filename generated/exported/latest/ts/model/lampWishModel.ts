import { GameText } from './gameText';

export interface LampWishModel {
    name: GameText,
    baseCost: number,
    costIncrement: number,
    unreadColumn3: number,
    desc: GameText
}
