import { MaxLevelRuleModel } from './maxLevelRuleModel';
import { TowerMaxModel } from './towerMaxModel';
import { VaultMaxModel } from './vaultMaxModel';

export interface MenagerieMaxLevelsModel {
    rules: Record<string, MaxLevelRuleModel>,
    vault?: VaultMaxModel,
    towers?: TowerMaxModel[]
}
