import { TalentModel } from './talentModel';

export interface TalentTreeModel {
    name: string,
    special?: boolean,
    talents?: TalentModel[]
}
