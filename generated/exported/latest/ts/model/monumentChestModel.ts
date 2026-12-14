import { GameText } from './gameText';
import { RuleFormulaModel } from './ruleFormulaModel';

export interface MonumentChestModel {
    monument: string,
    least: RuleFormulaModel,
    most: RuleFormulaModel,
    raised: RuleFormulaModel,
    bonusLevels: RuleFormulaModel,
    companionName: GameText,
    companionBonus: number
}
