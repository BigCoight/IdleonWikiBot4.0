import { TypeGenEnum } from '../enum/typeGenEnum';

export interface FoodItemModel {
    internalName: string,
    displayName: string,
    sellPrice: number,
    typeGen: TypeGenEnum,
    Type: string,
    description: string
}
