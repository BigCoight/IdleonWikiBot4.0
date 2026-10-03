import { ResearchGridArctisModel } from './researchGridArctisModel';

export interface ResearchGridFillsModel {
    dollarScales: Record<string, number>,
    legendTalents: Record<string, number[]>,
    arctis: ResearchGridArctisModel,
    width: number,
    size: number
}
