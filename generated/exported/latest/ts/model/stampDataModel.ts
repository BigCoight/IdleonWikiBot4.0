import { ComponentModel } from './componentModel';

export interface StampDataModel {
    effect: string,
    function: string,
    x1: number,
    x2: number,
    upgradeInterval: number,
    material: ComponentModel,
    startValue: number,
    materialCostExponent: number,
    startingCost: number,
    coinCostExponent: number,
    i10: number,
    upgradeText: string,
    i12: number
}
