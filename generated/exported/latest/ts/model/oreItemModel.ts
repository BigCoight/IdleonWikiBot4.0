import { TypeGenEnum } from '../enum/typeGenEnum';

export interface OreItemModel {
    internalName: string,
    displayName: string,
    sellPrice: number,
    typeGen: TypeGenEnum,
    Type: string,
    description: string
}
