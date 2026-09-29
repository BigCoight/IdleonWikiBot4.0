import { GameText } from './gameText';

export interface GamingSuperbitModel {
    description: GameText,
    costMantissa: number,
    costExponent: number,
    name: GameText
}
