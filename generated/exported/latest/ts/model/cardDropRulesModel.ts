import { CardHoursModel } from './cardHoursModel';
import { RuleFormulaModel } from './ruleFormulaModel';

export interface CardDropRulesModel {
    multi: RuleFormulaModel,
    unfound: RuleFormulaModel,
    table: RuleFormulaModel,
    kill: RuleFormulaModel,
    hours: CardHoursModel[]
}
