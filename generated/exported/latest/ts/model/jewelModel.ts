import { ComponentModel } from './componentModel';

export interface JewelModel {
    name: string,
    x: number,
    y: number,
    reach: number,
    effect: string,
    description: string,
    bonusGiven: number,
    requirements?: ComponentModel[]
}
