import { TypeGenEnum } from '../enum/typeGenEnum';

export interface DescItemModel {
    internalName: string,
    displayName: string,
    sellPrice: number,
    typeGen: TypeGenEnum,
    Type: string,
    description: string
}
