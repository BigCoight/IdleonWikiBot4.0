import { CodeDropModel } from './codeDropModel';
import { CrystalRuleModel } from './crystalRuleModel';
import { DamageRuleModel } from './damageRuleModel';
import { NinjaHatRuleModel } from './ninjaHatRuleModel';
import { PlayerScaledRuleModel } from './playerScaledRuleModel';

export interface EnemyRulesModel {
    damage: DamageRuleModel,
    crystal: CrystalRuleModel,
    playerScaled: PlayerScaledRuleModel,
    ninjaHats: NinjaHatRuleModel,
    codeDrops: CodeDropModel[]
}
