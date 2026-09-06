import { AttributeEntryModel } from './attributeEntryModel';

export interface GameAttributeModel {
    key: string,
    kind: string,
    startsNumber?: number,
    startsText?: string,
    startingLength?: number,
    values?: string[],
    entries?: AttributeEntryModel[]
}
