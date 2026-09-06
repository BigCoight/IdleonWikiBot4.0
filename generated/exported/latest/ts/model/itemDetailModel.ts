import { TypeGenEnum } from '../enum/typeGenEnum';
import { GameText } from './gameText';

export interface ItemDetailModel {
    internalName: string,
    displayName: GameText,
    sellPrice: number,
    typeGen: TypeGenEnum,
    ID: number,
    Type: string,
    kind: string,
    levelReqToCraft?: number,
    craftCategory?: string
}
