import { LevelCurveModel } from './levelCurveModel';

export interface GamingShopUpgradeModel {
    bonusCurve?: LevelCurveModel,
    shop: string,
    index: number,
    name: string,
    text?: string,
    bonusFormula: string,
    costFormula?: string
}
