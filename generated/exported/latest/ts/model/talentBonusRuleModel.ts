import { TalentBoundModel } from './talentBoundModel';
import { TalentBuffModel } from './talentBuffModel';
import { TalentCastModel } from './talentCastModel';

export interface TalentBonusRuleModel {
    talent: number,
    bounds?: TalentBoundModel[],
    buff?: TalentBuffModel,
    casts?: TalentCastModel[]
}
