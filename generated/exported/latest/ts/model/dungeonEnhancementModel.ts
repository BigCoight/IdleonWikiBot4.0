import { GameText } from './gameText';

export interface DungeonEnhancementModel {
    effect: GameText,
    minimum: number,
    maximum: number,
    tier?: number
}
