import { GameText } from './gameText';
import { RulePriceModel } from './rulePriceModel';

export interface OrbletShopRowModel {
    index: number,
    position: number,
    name: GameText,
    kind: string,
    description: GameText,
    bonusPerLevel: number,
    maxLevel?: number,
    levels: number,
    price?: number,
    shownPrice?: number,
    offer?: string,
    glorified?: string,
    noOutpost?: string,
    cost?: RulePriceModel,
    costToMax?: number
}
