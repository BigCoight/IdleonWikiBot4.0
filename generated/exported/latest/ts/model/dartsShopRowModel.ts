import { GameText } from './gameText';
import { RulePriceModel } from './rulePriceModel';

export interface DartsShopRowModel {
    minigame: string,
    index: number,
    text: GameText,
    levelSlot: number,
    cost?: RulePriceModel
}
