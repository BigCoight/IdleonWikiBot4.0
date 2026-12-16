import { GameText } from './gameText';

export interface AmplifierRowModel {
    index: number,
    name: GameText,
    description: GameText,
    maxLevel?: number,
    formula?: string
}
