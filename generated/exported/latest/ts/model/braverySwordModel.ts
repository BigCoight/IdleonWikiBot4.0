import { RuleFormulaModel } from './ruleFormulaModel';
import { RulePriceModel } from './rulePriceModel';
import { SchematicModel } from './schematicModel';

export interface BraverySwordModel {
    most: RuleFormulaModel,
    least: RuleFormulaModel,
    study: RulePriceModel,
    story: SchematicModel,
    reroll: SchematicModel
}
