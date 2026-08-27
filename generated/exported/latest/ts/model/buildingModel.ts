import { ComponentModel } from './componentModel';

export interface BuildingModel {
    name: string,
    description: string,
    bonus: string,
    levelUpReq?: ComponentModel[],
    maxLevel: number,
    costIncrement: number,
    bonusIncrement?: number[],
    misc: number
}
