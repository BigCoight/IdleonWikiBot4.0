import { GameText } from './gameText';

export interface ResearchPostyNoteModel {
    index: number,
    description: GameText,
    startX: number,
    startY: number,
    angle: number,
    x: number,
    y: number,
    researchLevel?: number
}
