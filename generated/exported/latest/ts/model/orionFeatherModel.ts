import { GameText } from './gameText';

export interface OrionFeatherModel {
    name: GameText,
    cost: number,
    costExponent: number,
    featherRequirement: GameText,
    bonus1: GameText,
    bonus2: GameText,
    bonusPerLevel?: number
}
