import { KillSpliceModel } from './killSpliceModel';

export interface BossKillModel {
    monsters: string[],
    rolls: number,
    splices: KillSpliceModel[]
}
