import { StatueFlairTierModel } from './statueFlairTierModel';

export interface StatueFlairModel {
    statue: number,
    marble: string,
    unlockedBy: string,
    obtainable: boolean,
    tiers: StatueFlairTierModel[]
}
