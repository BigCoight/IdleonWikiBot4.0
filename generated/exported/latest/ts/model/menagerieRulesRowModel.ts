import { MaxLevelRuleModel } from './maxLevelRuleModel';
import { MenagerieCostGrowthGroupModel } from './menagerieCostGrowthGroupModel';
import { TowerMaxModel } from './towerMaxModel';
import { VaultMaxModel } from './vaultMaxModel';

export interface MenagerieRulesRowModel {
    rules: Record<string, MaxLevelRuleModel>,
    vault?: VaultMaxModel,
    towers?: TowerMaxModel[],
    groups?: MenagerieCostGrowthGroupModel[],
    otherwise?: number,
    seconds?: number
}
