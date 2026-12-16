import { GameText } from './gameText';
import { OrbletShopRowModel } from './orbletShopRowModel';
import { RulePriceModel } from './rulePriceModel';

export interface OrbletOfferRowModel {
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

export type AnyOrbletOfferRowModel = OrbletOfferRowModel | OrbletShopRowModel;
