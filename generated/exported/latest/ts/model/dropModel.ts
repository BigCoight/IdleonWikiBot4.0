import { DropKindEnum } from '../enum/dropKindEnum';

export interface DropModel {
    item: string,
    chance: number,
    quantity: number,
    kind: DropKindEnum,
    questLink?: string
}
