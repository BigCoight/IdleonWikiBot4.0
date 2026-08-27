import { TypeGenEnum } from '../enum/typeGenEnum';
import { StampDataModel } from './stampDataModel';

export interface StampItemModel {
    internalName: string,
    displayName: string,
    sellPrice: number,
    typeGen: TypeGenEnum,
    Type: string,
    description: string,
    bonus: string,
    itemId: number,
    stampData: StampDataModel
}
