import { TypeGenEnum } from '../enum/typeGenEnum';
import { GameText } from './gameText';
import { GoldenFoodDataModel } from './goldenFoodDataModel';

export interface GoldenFoodItemModel {
    internalName: string,
    displayName: GameText,
    sellPrice: number,
    typeGen: TypeGenEnum,
    Type: string,
    kind?: string,
    craftCategory?: string,
    description: string,
    goldenFoodData: GoldenFoodDataModel
}
