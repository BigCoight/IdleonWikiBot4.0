import { ArcadeGrantModel } from './arcadeGrantModel';

export interface ArcadeBucketRewardRepoRowModel {
    tier: number,
    reward: string,
    chance: number,
    amount?: string,
    panelChance?: number,
    grant?: ArcadeGrantModel
}
