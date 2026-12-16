import { DropKindEnum } from '../enum/dropKindEnum';

export interface DropEntryModel {
    kind: DropKindEnum,
    chance: number,
    table?: string,
    rolls?: number,
    tab?: number,
    item?: string,
    quantity?: number,
    ofTable?: string
}
