import { GameText } from './gameText';

export interface EquipmentSetModel {
    name: string,
    displayOrder?: number,
    armour?: string[],
    tools?: string[],
    weapons?: string[],
    toolsRequired?: number,
    weaponsRequired?: number,
    bonusValue?: number,
    description?: GameText,
    descriptionWide?: GameText
}
