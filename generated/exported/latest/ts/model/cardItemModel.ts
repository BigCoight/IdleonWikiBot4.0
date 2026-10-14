import { TypeGenEnum } from '../enum/typeGenEnum';
import { CardModel } from './cardModel';
import { GameText } from './gameText';

export interface CardItemModel {
    internalName: string,
    displayName: GameText,
    sellPrice: number,
    typeGen: TypeGenEnum,
    Type: string,
    kind?: string,
    craftCategory?: string,
    cardData?: CardModel,
    dropChance?: number,
    dropSource?: string,
    dropSourceKind?: string
}
