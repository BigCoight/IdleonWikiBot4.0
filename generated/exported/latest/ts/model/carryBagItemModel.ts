import { TypeGenEnum } from '../enum/typeGenEnum';
import { GameText } from './gameText';

export interface CarryBagItemModel {
    internalName: string,
    displayName: GameText,
    sellPrice: number,
    typeGen: TypeGenEnum,
    Type: string,
    kind?: string,
    craftCategory?: string,
    description: string,
    level: number
}
