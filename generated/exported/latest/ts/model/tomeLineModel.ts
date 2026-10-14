import { GameText } from './gameText';

export interface TomeLineModel {
    name: GameText,
    keyQuantity: number,
    scaling?: GameText,
    scalingId?: number,
    totalValue: number,
    decimalDisplay?: number,
    description?: GameText,
    explanation?: GameText,
    uiPosition?: number
}
