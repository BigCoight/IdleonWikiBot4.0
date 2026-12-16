import { StatBonusGrantModel } from './statBonusGrantModel';

export interface FountainBarModel {
    bar: number,
    upgrade: string,
    sources?: StatBonusGrantModel[]
}
