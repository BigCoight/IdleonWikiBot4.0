import { TypeGenEnum } from '../enum/typeGenEnum';
import { CardModel } from './cardModel';

export interface CardItemModel {
    internalName: string,
    displayName: string,
    sellPrice: number,
    typeGen: TypeGenEnum,
    Type: string,
    cardData?: CardModel,
    dropChance?: number
}
