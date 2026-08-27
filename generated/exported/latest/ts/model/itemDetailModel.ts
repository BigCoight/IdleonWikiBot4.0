import { TypeGenEnum } from '../enum/typeGenEnum';

export interface ItemDetailModel {
    internalName: string,
    displayName: string,
    sellPrice: number,
    typeGen: TypeGenEnum,
    ID: number,
    Type: string,
    kind: string,
    levelReqToCraft?: number,
    craftCategory?: string
}
