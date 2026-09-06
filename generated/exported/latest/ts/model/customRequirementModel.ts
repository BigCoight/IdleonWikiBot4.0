import { GameText } from './gameText';

export interface CustomRequirementModel {
    description: GameText,
    target: GameText,
    comparison: string,
    start: GameText
}
