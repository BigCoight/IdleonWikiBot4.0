import { ChapterBonusModel } from './chapterBonusModel';

export interface SpelunkingChapterModel {
    index: number,
    name: string,
    bonuses?: ChapterBonusModel[]
}
