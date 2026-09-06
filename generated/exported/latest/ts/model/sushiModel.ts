import { GameText } from './gameText';

export interface SushiModel {
    index: number,
    name: GameText,
    unlockDescription: GameText,
    unlockBonus: number,
    knowledgeCategory?: number,
    knowledgeLabel?: GameText,
    knowledgeBase?: number
}
