import { GameText } from './gameText';

export interface ResearchShapeModel {
    index: number,
    name: GameText,
    description: GameText,
    bonus: number,
    vertices: string,
    size: string
}
