import { ArcadeBucketRewardRepoRowModel } from './arcadeBucketRewardRepoRowModel';

export interface ArcadeBucketRowModel {
    tier: number,
    rewards: ArcadeBucketRewardRepoRowModel[],
    name?: string
}
