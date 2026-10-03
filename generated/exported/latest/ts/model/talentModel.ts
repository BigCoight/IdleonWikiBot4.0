import { ActiveTalentModel } from './activeTalentModel';
import { GameText } from './gameText';
import { TalentDetailModel } from './talentDetailModel';

export interface TalentModel {
    id: number,
    name: string,
    detail: TalentDetailModel,
    active?: ActiveTalentModel,
    enhancement?: GameText,
    libraryBook?: boolean,
    usableInDungeons?: boolean
}
