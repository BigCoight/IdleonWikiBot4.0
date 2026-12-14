import { TypeGenEnum } from '../enum/typeGenEnum';
import { GameText } from './gameText';

export interface StoneItemModel {
    internalName: string,
    displayName: GameText,
    sellPrice: number,
    typeGen: TypeGenEnum,
    Type: string,
    kind?: string,
    craftCategory?: string,
    description: string,
    tier: string,
    effects?: Record<string, number>,
    success?: number,
    slotsUsed?: number
}
