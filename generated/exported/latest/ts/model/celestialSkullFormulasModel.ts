import { RuleFormulaModel } from './ruleFormulaModel';

export interface CelestialSkullFormulasModel {
    kills: RuleFormulaModel,
    crystalSkulls: RuleFormulaModel,
    dropOdds: RuleFormulaModel,
    rolledBy?: string
}
