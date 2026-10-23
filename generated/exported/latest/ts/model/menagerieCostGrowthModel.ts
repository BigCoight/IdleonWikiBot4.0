import { MenagerieCostGrowthGroupModel } from './menagerieCostGrowthGroupModel';

export interface MenagerieCostGrowthModel {
    groups: MenagerieCostGrowthGroupModel[],
    otherwise: number
}
