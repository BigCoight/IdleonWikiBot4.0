import { GameText } from './gameText';

export interface SpelunkingAmberModel {
    tier: number,
    denominator: number,
    colour?: GameText,
    unlockedBy?: GameText
}
