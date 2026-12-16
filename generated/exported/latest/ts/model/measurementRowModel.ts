import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';
import { RulePriceModel } from './rulePriceModel';

export interface MeasurementRowModel {
    bonusCurve?: LevelCurveModel,
    index: number,
    description: GameText,
    statIndex: number,
    costResource: number,
    baseBonus: number,
    approachesCap: boolean,
    stat?: string,
    cost?: RulePriceModel
}
