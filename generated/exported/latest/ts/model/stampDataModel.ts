import { ComponentModel } from './componentModel';
import { ScalingModel } from './scalingModel';

export interface StampDataModel {
    effect: string,
    scaling?: ScalingModel,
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
