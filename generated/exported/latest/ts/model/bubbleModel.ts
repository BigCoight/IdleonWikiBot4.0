import { ComponentModel } from './componentModel';

export interface BubbleModel {
    cauldron: string,
    index: number,
    name: string,
    x1: number,
    x2: number,
    scaling: string,
    description: string,
    bonusKey?: string,
    requirements?: ComponentModel[]
}
