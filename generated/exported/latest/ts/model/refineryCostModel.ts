import { ComponentModel } from './componentModel';
import { GameText } from './gameText';

export interface RefineryCostModel {
    name: GameText,
    cost?: ComponentModel[],
    displayName?: string
}
