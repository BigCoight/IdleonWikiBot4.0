import { GameText } from './gameText';

export interface LabBonusModel {
    number: number,
    x: number,
    y: number,
    reach: number,
    bonusOff: number,
    bonusOn: number,
    name: GameText,
    description: GameText
}
