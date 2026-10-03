import { DustTypesModel } from './dustTypesModel';
import { GearRuleModel } from './gearRuleModel';

export interface TempestDropsModel {
    dustTypes: DustTypesModel,
    dustQuantities: Record<string, number>[],
    weapons: GearRuleModel,
    rings: GearRuleModel,
    weaknessPer: number,
    weaknessModulo: number,
    weaponChance: number,
    ringChance: number,
    stoneChance: number,
    novadustChance: number,
    medallionBase: number,
    medallionPer: number,
    medallionPower: number,
    accuracyLowDivide: number,
    accuracyHighTimes: number
}
