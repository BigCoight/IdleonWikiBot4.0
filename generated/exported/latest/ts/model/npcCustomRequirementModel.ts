import { GameText } from './gameText';

export interface NpcCustomRequirementModel {
    description: GameText,
    target: GameText,
    comparison: string,
    start: GameText
}
