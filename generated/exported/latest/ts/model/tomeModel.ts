import { GameText } from './gameText';

export interface TomeModel {
    name: GameText,
    keyQuantity: number,
    scaling?: GameText,
    scalingId?: number,
    totalValue: number,
    decimalDisplay?: number,
    description?: GameText,
    uiPosition?: number
}
