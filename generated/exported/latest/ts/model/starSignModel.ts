import { GameText } from './gameText';

export interface StarSignModel {
    index: number,
    name: GameText,
    bonuses?: GameText[],
    keys?: string[],
    startsUnlocked?: boolean,
    candyHours?: number,
    candy?: string[][],
    dropItem?: string,
    dropOneIn?: number,
    x?: number,
    y?: number,
    interfaceRow?: number,
    previousRequired?: number,
    cost?: number
}
