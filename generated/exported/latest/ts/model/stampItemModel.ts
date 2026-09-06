import { TypeGenEnum } from '../enum/typeGenEnum';
import { GameText } from './gameText';
import { StampDataModel } from './stampDataModel';

export interface StampItemModel {
    internalName: string,
    displayName: GameText,
    sellPrice: number,
    typeGen: TypeGenEnum,
    Type: string,
    kind?: string,
    craftCategory?: string,
    description: string,
    bonus: string,
    itemId: number,
    stampData: StampDataModel
}
