import { MonumentRewardLineModel } from './monumentRewardLineModel';
import { MonumentUnlockLineModel } from './monumentUnlockLineModel';

export interface MadeMonumentModel {
    monument: number,
    name?: string,
    unlocks: MonumentUnlockLineModel[],
    rewards: MonumentRewardLineModel[]
}
