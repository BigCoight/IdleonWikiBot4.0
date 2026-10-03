import { DustRangeModel } from './dustRangeModel';

export interface DustTypesModel {
    listed: Record<string, number[]>,
    ranges: DustRangeModel[],
    otherwise: number
}
