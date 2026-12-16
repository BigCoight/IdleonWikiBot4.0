import { GameText } from './gameText';
import { RulePriceModel } from './rulePriceModel';

export interface TomeListingRepoRowModel {
    name: GameText,
    index?: number,
    keyQuantity: number,
    scaling?: GameText,
    scalingId?: number,
    totalValue: number,
    decimalDisplay?: number,
    description?: GameText,
    explanation?: GameText,
    uiPosition?: number,
    unlockLevel?: number,
    points?: RulePriceModel
}
