import { MaxLevelExemptModel } from './maxLevelExemptModel';
import { MaxLevelSourceModel } from './maxLevelSourceModel';

export interface MaxLevelRuleModel {
    base?: number,
    sources: MaxLevelSourceModel[],
    exempt?: MaxLevelExemptModel[],
    every?: number,
    row?: number
}
