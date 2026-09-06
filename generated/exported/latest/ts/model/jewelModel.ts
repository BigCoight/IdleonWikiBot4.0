import { ComponentModel } from './componentModel';
import { GameText } from './gameText';

export interface JewelModel {
    name: GameText,
    x: number,
    y: number,
    reach: number,
    effect: GameText,
    description: GameText,
    bonusGiven: number,
    requirements?: ComponentModel[]
}
