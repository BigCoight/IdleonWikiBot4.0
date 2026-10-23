import { AlchemyGiftBandModel } from './alchemyGiftBandModel';

export interface AlchemyRulesRowModel {
    unlockFixed: number[],
    unlockScale: number,
    unlockShift: number,
    unlockPower: number,
    unlockGrowth: number,
    vialLiquidPerLevel: number,
    vialDice: number,
    vialMaxLevel: number,
    bands?: AlchemyGiftBandModel[],
    whileQuest?: string,
    also?: string
}
