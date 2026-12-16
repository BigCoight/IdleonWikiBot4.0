import { StatBonusGrantModel } from './statBonusGrantModel';

export interface FountainBarFillsRowModel {
    bar: number,
    upgrade: string,
    sources?: StatBonusGrantModel[],
    needs?: number,
    perSecond?: number
}
