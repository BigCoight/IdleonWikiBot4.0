import { TypeGenEnum } from '../enum/typeGenEnum';
import { GameText } from './gameText';
import { StatueDataModel } from './statueDataModel';

export interface StatueItemModel {
    internalName: string,
    displayName: GameText,
    sellPrice: number,
    typeGen: TypeGenEnum,
    Type: string,
    kind?: string,
    craftCategory?: string,
    description: string,
    bonus: string,
    statueData: StatueDataModel
}
