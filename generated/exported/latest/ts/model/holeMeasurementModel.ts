import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface HoleMeasurementModel {
    bonusCurve?: LevelCurveModel,
    index: number,
    description: GameText,
    statIndex: number,
    stat?: string,
    costResource: number,
    baseBonus: number,
    approachesCap: boolean
}
