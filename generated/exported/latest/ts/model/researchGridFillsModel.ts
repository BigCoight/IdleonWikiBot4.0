import { MenagerieLegendTalentsModel } from './menagerieLegendTalentsModel';
import { ResearchGridArctisModel } from './researchGridArctisModel';

export interface ResearchGridFillsModel {
    dollarScales: Record<string, number>,
    legendTalents: Record<string, number[]>,
    arctis: ResearchGridArctisModel,
    menagerieLegendTalents?: MenagerieLegendTalentsModel,
    width: number,
    size: number
}
