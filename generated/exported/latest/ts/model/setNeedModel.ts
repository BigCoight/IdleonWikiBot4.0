import { SetChoiceModel } from './setChoiceModel';

export interface SetNeedModel {
    kind: string,
    name?: string,
    choices: SetChoiceModel[]
}
