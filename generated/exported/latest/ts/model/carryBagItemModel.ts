import { TypeGenEnum } from '../enum/typeGenEnum';

export interface CarryBagItemModel {
    internalName: string,
    displayName: string,
    sellPrice: number,
    typeGen: TypeGenEnum,
    Type: string,
    description: string,
    level: number
}
