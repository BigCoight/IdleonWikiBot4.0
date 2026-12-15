import { GameText } from './gameText';
import { RuleFormulaModel } from './ruleFormulaModel';

export interface MinorLinkModel {
    applied: RuleFormulaModel,
    shown: string,
    upgrade: GameText
}
