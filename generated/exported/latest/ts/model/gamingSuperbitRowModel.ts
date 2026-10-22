import { GameText } from './gameText';

export interface GamingSuperbitRowModel {
    description: GameText,
    costMantissa: number,
    costExponent: number,
    name: GameText,
    page?: number,
    row?: number,
    column?: number,
    shifted?: boolean
}
