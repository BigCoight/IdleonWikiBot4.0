import { TypeGenEnum } from '../enum/typeGenEnum';
import { GoldenFoodDataModel } from './goldenFoodDataModel';

export interface GoldenFoodItemModel {
    internalName: string,
    displayName: string,
    sellPrice: number,
    typeGen: TypeGenEnum,
    Type: string,
    description: string,
    goldenFoodData: GoldenFoodDataModel
}
