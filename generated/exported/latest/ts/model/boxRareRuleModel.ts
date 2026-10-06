import { BoxChanceAtModel } from './boxChanceAtModel';

export interface BoxRareRuleModel {
    item: string,
    every: number,
    below: number,
    oneIn: number,
    hits: number,
    base: number,
    step: number,
    floor: number,
    adds: number,
    certainFrom?: number,
    at?: BoxChanceAtModel[],
    afterWon: number
}
