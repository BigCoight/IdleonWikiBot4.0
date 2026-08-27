import { BagTypeEnum } from '../enum/bagTypeEnum';
import { ClassTypeEnum } from '../enum/classTypeEnum';
import { TypeGenEnum } from '../enum/typeGenEnum';
import { TrapBoxModel } from './trapBoxModel';

export interface TrapBoxItemModel {
    internalName: string,
    displayName: string,
    sellPrice: number,
    typeGen: TypeGenEnum,
    Type: string,
    levelReqToCraft?: number,
    levelReqToEquip: number,
    itemClass: BagTypeEnum | ClassTypeEnum,
    weaponPower: number,
    strength: number,
    agility: number,
    wisdom: number,
    luck: number,
    defence: number,
    misc1: string,
    misc2: string,
    upgradeSlotsLeft: number,
    skill: string,
    skillPower: number,
    speed: number,
    trapBox: TrapBoxModel
}
