import { AtomRuleSourceModel } from './atomRuleSourceModel';

export interface AtomRulesModel {
    available: number,
    opens: AtomRuleSourceModel[],
    maxBase: number,
    maxSources: AtomRuleSourceModel[]
}
