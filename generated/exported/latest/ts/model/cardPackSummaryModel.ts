import { CardPullModel } from './cardPullModel';
import { CardShareModel } from './cardShareModel';
import { SetShareModel } from './setShareModel';

export interface CardPackSummaryModel {
    pack: string,
    passes: number,
    rolls: number[][],
    bossByPass: number[],
    firstSets: SetShareModel[],
    laterSets: string[],
    firstCard?: string,
    firstRequirement?: number,
    firstPulls?: CardPullModel[],
    lastBosses?: CardShareModel[]
}
