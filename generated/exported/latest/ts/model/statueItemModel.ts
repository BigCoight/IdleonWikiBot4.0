import { TypeGenEnum } from '../enum/typeGenEnum';
import { StatueDataModel } from './statueDataModel';

export interface StatueItemModel {
    internalName: string,
    displayName: string,
    sellPrice: number,
    typeGen: TypeGenEnum,
    Type: string,
    description: string,
    bonus: string,
    statueData: StatueDataModel
}
