import { BoxMilestoneModel } from './boxMilestoneModel';
import { BoxOnceModel } from './boxOnceModel';
import { BoxOpeningModel } from './boxOpeningModel';
import { BoxOverrideModel } from './boxOverrideModel';
import { BoxRareRuleModel } from './boxRareRuleModel';
import { BoxRowModel } from './boxRowModel';
import { BoxSpawnCountModel } from './boxSpawnCountModel';
import { BoxSpawnModel } from './boxSpawnModel';
import { SpawnedStatModel } from './spawnedStatModel';

export interface EventBoxTableModel {
    box: string,
    refused?: string,
    milestones?: BoxMilestoneModel[],
    rows?: BoxRowModel[],
    opening?: BoxOpeningModel[],
    rare?: BoxRareRuleModel,
    once?: BoxOnceModel[],
    onceWhileEvent?: boolean,
    override?: BoxOverrideModel,
    spawns?: BoxSpawnModel[],
    spawned?: Record<string, SpawnedStatModel>,
    spawnCounts?: BoxSpawnCountModel[]
}
