import { HatChanceOverrideModel } from './hatChanceOverrideModel';

export interface NinjaHatRuleModel {
    emporiumBonus: number,
    count: number,
    ownedSlot: number,
    ownedPrefix: string,
    itemPrefix: string,
    first: number,
    base: number,
    ratio: number,
    overrides: HatChanceOverrideModel[],
    quantity: number,
    monsterList: number
}
