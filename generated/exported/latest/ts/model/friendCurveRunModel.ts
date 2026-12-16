import { FriendCurveModel } from './friendCurveModel';
import { FriendFormulaModel } from './friendFormulaModel';

export interface FriendCurveRunModel {
    curve: FriendCurveModel,
    first: string,
    last: string,
    published?: string,
    formulas: FriendFormulaModel[]
}
