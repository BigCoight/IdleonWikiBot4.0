import { StandBonusModel } from './standBonusModel';

export interface StandItemModel {
    item: string,
    displayName?: string,
    weaponPower: number,
    strength: number,
    agility: number,
    wisdom: number,
    luck: number,
    defence: number,
    bonus1Value?: number,
    bonus1Words?: string,
    bonus2Value?: number,
    bonus2Words?: string,
    bonuses?: StandBonusModel[],
    autoDeposit: boolean
}
