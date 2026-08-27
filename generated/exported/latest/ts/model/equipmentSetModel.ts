export interface EquipmentSetModel {
    name: string,
    displayOrder?: number,
    armour?: string[],
    tools?: string[],
    weapons?: string[],
    toolsRequired?: number,
    weaponsRequired?: number,
    bonusValue?: number,
    description?: string,
    descriptionWide?: string
}
