import { TypeGenEnum } from '../enum/typeGenEnum';
import { GameText } from './gameText';

export interface InvBagItemModel {
    internalName: string,
    displayName: GameText,
    sellPrice: number,
    typeGen: TypeGenEnum,
    Type: string,
    kind?: string,
    craftCategory?: string,
    description: string,
    order: number,
    level: number
}
