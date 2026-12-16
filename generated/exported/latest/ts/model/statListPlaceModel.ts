import { StatBonusPlaceModel } from './statBonusPlaceModel';

export interface StatListPlaceModel {
    place: StatBonusPlaceModel,
    bonuses: string[],
    percent?: string[],
    includes?: string[]
}
