import { WeaknessStepModel } from './weaknessStepModel';

export interface WindwalkerRulesModel {
    hpBase: number,
    hpConstant: number,
    hpPowerScale: number,
    hpPower: number,
    hpSquareScale: number,
    hpGrowth: number,
    weaknessBelow: WeaknessStepModel[],
    weaknessColumn: number,
    elements: string[],
    surplusColumn: number,
    surplusWord: string,
    surplusTimes: number,
    surplusAdd: number,
    surplusGrowth: number,
    dustFloor: number,
    costDivisor: number,
    groupBase: number,
    groupList: number,
    groupScale: number
}
