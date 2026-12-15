import { GameText } from './gameText';
import { RollModel } from './rollModel';
import { StatRangeModel } from './statRangeModel';
import { TempestMapModel } from './tempestMapModel';

export interface TempestGearModel {
    item: string,
    name: GameText,
    kind: string,
    misc: string,
    maps: StatRangeModel,
    slots: number,
    weaponPower: StatRangeModel,
    miscBonus: StatRangeModel,
    stone: string,
    stonedWeaponPower: StatRangeModel,
    stonedMiscBonus: StatRangeModel,
    powerRoll?: RollModel,
    miscRoll?: RollModel,
    basePower?: number,
    baseMisc?: number,
    stoneName?: GameText,
    stonePower?: number,
    stoneMisc?: number,
    onMaps?: TempestMapModel[]
}
