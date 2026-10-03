import { TypeRangeModel } from './typeRangeModel';

export interface TypeRuleModel {
    listed: Record<string, number[]>,
    ranges: TypeRangeModel[],
    otherwise: number
}
