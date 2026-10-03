import { MonumentRewardModel } from './monumentRewardModel';
import { MonumentUnlockModel } from './monumentUnlockModel';

export interface MonumentModel {
    index: number,
    name?: string,
    unlocks: MonumentUnlockModel[],
    rewards: MonumentRewardModel[]
}
