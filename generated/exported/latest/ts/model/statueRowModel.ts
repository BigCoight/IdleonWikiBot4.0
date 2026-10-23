import { StatueFlairTierModel } from './statueFlairTierModel';

export interface StatueRowModel {
    name: string,
    effect: string,
    dk: number,
    bonus: number,
    flairMarble?: number,
    marble?: string,
    unlockedBy?: string,
    obtainable?: boolean,
    tiers?: StatueFlairTierModel[]
}
