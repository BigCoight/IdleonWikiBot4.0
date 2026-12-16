import { SpawnStepModel } from './spawnStepModel';

export interface WorldBossEntryModel {
    id: string,
    cap: number,
    schedule: SpawnStepModel[]
}
