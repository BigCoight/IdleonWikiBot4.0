import { TaskUnlockModel } from './taskUnlockModel';

export interface TaskUnlocksModel {
    world: number,
    tiers?: TaskUnlockModel[][]
}
