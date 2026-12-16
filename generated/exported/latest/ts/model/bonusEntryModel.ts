import { CountedCurveModel } from './countedCurveModel';
import { LevelCurveModel } from './levelCurveModel';
import { RulePriceModel } from './rulePriceModel';

export interface BonusEntryModel {
    name?: string,
    text?: string,
    curve?: CountedCurveModel,
    secondCurve?: CountedCurveModel,
    brace?: string,
    tiers?: number[],
    fixed?: number,
    fixedRaw?: boolean,
    marks?: Record<string, LevelCurveModel | RulePriceModel>,
    dollarCurve?: LevelCurveModel,
    amount?: number,
    repository: string,
    key: string,
    slot?: number,
    grantText?: string,
    worn?: boolean,
    vial?: string
}
