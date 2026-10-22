import { GameText } from './gameText';

export interface SushiRowModel {
    index: number,
    name: GameText,
    unlockDescription: GameText,
    unlockBonus: number,
    knowledgeCategory?: number,
    knowledgeLabel?: GameText,
    knowledgeBase?: number,
    perLevel?: number,
    perfectedPerLevel?: number
}
