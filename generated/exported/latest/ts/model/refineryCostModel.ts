import { ComponentModel } from './componentModel';

export interface RefineryCostModel {
    name: string,
    cost?: ComponentModel[],
    displayName?: string
}
