import { GameText } from './gameText';

export interface HoleMeasurementModel {
    index: number,
    description: GameText,
    statIndex: number,
    stat?: string,
    costResource: number,
    baseBonus: number,
    approachesCap: boolean
}
