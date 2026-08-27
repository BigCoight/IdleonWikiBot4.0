import { TypeGenEnum } from '../enum/typeGenEnum';
import { FishingToolkitModel } from './fishingToolkitModel';

export interface FishingToolkitItemModel {
    internalName: string,
    displayName: string,
    sellPrice: number,
    typeGen: TypeGenEnum,
    Type: string,
    description: string,
    fishingToolkit: FishingToolkitModel
}
