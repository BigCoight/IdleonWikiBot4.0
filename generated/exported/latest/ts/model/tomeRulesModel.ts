import { TomeBonusRuleModel } from './tomeBonusRuleModel';
import { TomeEpilogueShapeModel } from './tomeEpilogueShapeModel';

export interface TomeRulesModel {
    bonuses: TomeBonusRuleModel[],
    epilogue: TomeEpilogueShapeModel,
    nametagResetSeconds?: number
}
