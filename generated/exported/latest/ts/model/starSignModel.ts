import { GameText } from './gameText';

export interface StarSignModel {
    index: number,
    name: GameText,
    bonuses?: GameText[],
    keys?: string[],
    x?: number,
    y?: number,
    interfaceRow?: number,
    previousRequired?: number,
    cost?: number
}
