import { CodeDropModel } from './codeDropModel';
import { CrystalRuleModel } from './crystalRuleModel';
import { DamageRuleModel } from './damageRuleModel';
import { DustTypesModel } from './dustTypesModel';
import { GearRuleModel } from './gearRuleModel';
import { NinjaHatRuleModel } from './ninjaHatRuleModel';
import { PlayerScaledRuleModel } from './playerScaledRuleModel';

export interface EnemyRulesRowModel {
    damage: DamageRuleModel,
    crystal: CrystalRuleModel,
    playerScaled: PlayerScaledRuleModel,
    ninjaHats: NinjaHatRuleModel,
    codeDrops: CodeDropModel[],
    dustTypes?: DustTypesModel,
    dustQuantities?: Record<string, number>[],
    weapons?: GearRuleModel,
    rings?: GearRuleModel,
    weaknessPer?: number,
    weaknessModulo?: number,
    weaponChance?: number,
    ringChance?: number,
    stoneChance?: number,
    novadustChance?: number,
    medallionBase?: number,
    medallionPer?: number,
    medallionPower?: number,
    accuracyLowDivide?: number,
    accuracyHighTimes?: number
}
