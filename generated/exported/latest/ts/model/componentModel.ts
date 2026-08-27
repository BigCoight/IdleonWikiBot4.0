import { ComponentKindEnum } from '../enum/componentKindEnum';

export interface ComponentModel {
    item: string,
    quantity: number,
    kind?: ComponentKindEnum
}
