import { KidBonusModel } from './kidBonusModel';

export interface CoralRulesModel {
    kidBase: number,
    kidPositionGrowth: number,
    kidLevelGrowth: number[],
    kidBonuses: KidBonusModel[],
    kidUnlockLevels: number[],
    kidFirstCost: number,
    kidFirstChance: number,
    shrineLevels: number,
    bonusFrom: number,
    dancingCurrencies: string[]
}
