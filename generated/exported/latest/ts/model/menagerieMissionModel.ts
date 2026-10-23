import { GameText } from './gameText';

export interface MenagerieMissionModel {
    position: number,
    text: GameText,
    base: number,
    step: number,
    unit: GameText
}
