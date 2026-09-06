import { GameText } from './gameText';

export interface FeatherModel {
    name: GameText,
    x1: number,
    x2: number,
    x3: GameText,
    bonus1: GameText,
    bonus2: GameText,
    x4?: number
}
