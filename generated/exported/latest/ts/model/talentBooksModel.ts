import { TalentBookModel } from './talentBookModel';

export interface TalentBooksModel {
    talent: number,
    name: string,
    books?: TalentBookModel[],
    maxLevel?: number
}
