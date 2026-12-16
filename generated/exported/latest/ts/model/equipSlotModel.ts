import { TypeGenEnum } from '../enum/typeGenEnum';

export interface EquipSlotModel {
    typeGen: TypeGenEnum,
    row: number,
    slot: number,
    summed: boolean,
    gate?: string,
    weaponPower?: boolean,
    powerSuffix?: string
}
