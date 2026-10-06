import { DungeonPassiveModel } from './dungeonPassiveModel';

export interface DungeonPassiveSetModel {
    source: string,
    passives?: DungeonPassiveModel[],
    maxLevel?: number
}
