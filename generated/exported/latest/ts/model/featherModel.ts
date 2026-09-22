import { GameText } from './gameText';

export interface FeatherModel {
    name: GameText,
    cost: number,
    costExponent: number,
    featherRequirement: GameText,
    bonus1: GameText,
    bonus2: GameText,
    x4?: number
}
