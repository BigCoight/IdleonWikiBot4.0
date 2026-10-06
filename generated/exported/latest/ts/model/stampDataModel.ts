import { ComponentModel } from './componentModel';
import { LevelCurveModel } from './levelCurveModel';
import { ScalingModel } from './scalingModel';

export interface StampDataModel {
    bonusCurve?: LevelCurveModel,
    effect: string,
    scaling?: ScalingModel,
    upgradeInterval: number,
    material: ComponentModel,
    materialCostBase: number,
    materialCostGrowth: number,
    coinCostBase: number,
    coinCostGrowth: number,
    overlevelSkill: number,
    upgradeText: string,
    materialTextOffset: number
}
