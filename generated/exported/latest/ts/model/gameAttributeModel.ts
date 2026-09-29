import { GameAttributeEntryModel } from './gameAttributeEntryModel';

export interface GameAttributeModel {
    key: string,
    kind: string,
    startsNumber?: number,
    startsText?: string,
    startingLength?: number,
    values?: string[],
    entries?: GameAttributeEntryModel[]
}
