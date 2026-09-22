import { GameText } from './gameText';

export interface OccurrenceModel {
    name: GameText,
    studyLevelRequirement: number,
    foundOnMap: number,
    foundX: number,
    foundY: number,
    filler: number,
    rollRequirement: number,
    description: GameText
}
