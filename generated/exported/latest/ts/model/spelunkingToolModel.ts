import { GameText } from './gameText';

export interface SpelunkingToolModel {
    index: number,
    name: GameText,
    reach: number,
    strength: number,
    staminaCost: number
}
