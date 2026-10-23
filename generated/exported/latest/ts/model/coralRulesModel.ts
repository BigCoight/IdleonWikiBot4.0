import { KidBonusModel } from './kidBonusModel';

export interface CoralRulesModel {
    kidBase: number,
    kidPositionGrowth: number,
    kidLevelGrowth: number[],
    kidCostBases?: number[],
    kidBonuses: KidBonusModel[],
    kidUnlockLevels: number[],
    kidFirstCost: number,
    kidFirstChance: number,
    kidSingularityFrom?: number,
    shrineLevels: number,
    bonusFrom: number,
    dancingCurrencies: string[]
}
