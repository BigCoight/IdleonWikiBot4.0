import { BagTypeEnum } from '../enum/bagTypeEnum';
import { ClassTypeEnum } from '../enum/classTypeEnum';
import { TypeGenEnum } from '../enum/typeGenEnum';
import { GameText } from './gameText';

export interface ObolItemModel {
    internalName: string,
    displayName: GameText,
    sellPrice: number,
    typeGen: TypeGenEnum,
    Type: string,
    kind?: string,
    craftCategory?: string,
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
    misc1Value?: number,
    upgradeSlotsLeft: number,
    family: string,
    rarity: string,
    skill: string,
    skillPower: number,
    bonusNames?: string[]
}
