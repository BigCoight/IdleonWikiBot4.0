import { TypeGenEnum } from '../enum/typeGenEnum';

export interface StoneItemModel {
    internalName: string,
    displayName: string,
    sellPrice: number,
    typeGen: TypeGenEnum,
    Type: string,
    description: string,
    tier: string
}
