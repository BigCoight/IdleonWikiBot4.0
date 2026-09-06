import { GameText } from './gameText';

export interface ButtonTaskModel {
    index: number,
    description: GameText,
    target: number,
    scaling: GameText,
    scalingRate: number,
    x1: number,
    cycles?: number[]
}
