import { TypeGenEnum } from '../enum/typeGenEnum';

export interface InvBagItemModel {
    internalName: string,
    displayName: string,
    sellPrice: number,
    typeGen: TypeGenEnum,
    Type: string,
    description: string,
    order: number,
    level: number
}
