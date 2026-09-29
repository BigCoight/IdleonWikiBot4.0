import { GameText } from './gameText';

export interface GamingImportModel {
    index: number,
    name: GameText,
    flavour: GameText,
    effect: GameText,
    bonus: GameText,
    costMantissa: number,
    costExponent: number
}
