import { TypeGenEnum } from '../enum/typeGenEnum';
import { GameText } from './gameText';

export interface FoodItemModel {
    internalName: string,
    displayName: GameText,
    sellPrice: number,
    typeGen: TypeGenEnum,
    Type: string,
    kind?: string,
    craftCategory?: string,
    description: string,
    key?: string
}
