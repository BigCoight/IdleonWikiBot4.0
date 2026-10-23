import { KillTimeSkipModel } from './killTimeSkipModel';

export interface KillTimeModel {
    skips?: KillTimeSkipModel[],
    spends?: Record<string, string[]>,
    callers?: string[]
}
