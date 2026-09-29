import { ComponentModel } from './componentModel';
import { GameText } from './gameText';

export interface LabChipModel {
    name: GameText,
    bonus: GameText,
    description: GameText,
    requirements?: ComponentModel[],
    bool1: boolean,
    stat: GameText,
    baseValue: number
}
