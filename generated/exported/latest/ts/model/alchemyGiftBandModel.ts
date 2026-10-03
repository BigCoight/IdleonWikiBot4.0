import { AlchemyGiftBandModel } from './alchemyGiftBandModel';

export interface AlchemyGiftBandModel {
    below?: number,
    items?: string[],
    pick?: string,
    per?: number,
    bands?: AlchemyGiftBandModel[],
    otherwise?: string[],
    belowThen?: number,
    classLevelAbove?: number,
    skillLevelBelow?: number,
    skill?: number,
    stampUnowned?: number[],
    giftsBelow?: number
}
