import { GameText } from './gameText';

export interface JellyCellModel {
    index: number,
    name: GameText,
    damage: number,
    attackFrames: number,
    passive: GameText,
    special: GameText,
    shape: number[],
    obtainable: boolean
}
