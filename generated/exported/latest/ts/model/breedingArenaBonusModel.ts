import { GameText } from './gameText';

export interface BreedingArenaBonusModel {
    rank: number,
    description: GameText,
    round?: number,
    crucible?: boolean
}
