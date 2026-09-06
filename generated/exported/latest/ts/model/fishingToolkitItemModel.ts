import { TypeGenEnum } from '../enum/typeGenEnum';
import { FishingToolkitModel } from './fishingToolkitModel';
import { GameText } from './gameText';

export interface FishingToolkitItemModel {
    internalName: string,
    displayName: GameText,
    sellPrice: number,
    typeGen: TypeGenEnum,
    Type: string,
    kind?: string,
    craftCategory?: string,
    description: string,
    fishingToolkit: FishingToolkitModel
}
