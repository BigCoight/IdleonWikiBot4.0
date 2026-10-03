import { CounterLimitModel } from './counterLimitModel';
import { MeritGateModel } from './meritGateModel';

export interface KillSpliceModel {
    item: string,
    quantity: number,
    merit?: MeritGateModel,
    below?: CounterLimitModel
}
