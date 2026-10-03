import { SpelunkingChapterBonusModel } from './spelunkingChapterBonusModel';

export interface SpelunkingChapterModel {
    index: number,
    name: string,
    bonuses?: SpelunkingChapterBonusModel[],
    thresholds?: number[]
}
