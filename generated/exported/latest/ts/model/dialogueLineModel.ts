import { GameText } from './gameText';

export interface DialogueLineModel {
    speaker: string,
    group: string,
    index: number,
    text: GameText
}
