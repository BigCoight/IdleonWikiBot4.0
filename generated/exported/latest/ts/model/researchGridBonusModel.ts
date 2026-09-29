import { GameText } from './gameText';

export interface ResearchGridBonusModel {
    square: number,
    name: GameText,
    maxLevel: number,
    bonusPerLevel: number,
    unreadColumn3: number,
    unreadColumn4: number,
    bonus: GameText
}
