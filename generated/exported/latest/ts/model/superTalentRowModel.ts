import { ActiveTalentModel } from './activeTalentModel';
import { GameText } from './gameText';
import { TalentDetailModel } from './talentDetailModel';

export interface SuperTalentRowModel {
    id: number,
    name: string,
    detail: TalentDetailModel,
    active?: ActiveTalentModel,
    enhancement?: GameText,
    libraryBook?: boolean,
    usableInDungeons?: boolean,
    banned?: boolean,
    needsUnlock?: boolean,
    tab?: string,
    special?: boolean
}
