import { BossHealthModel } from './bossHealthModel';

export interface BossFightModel {
    boss: number,
    map?: number,
    health: BossHealthModel,
    damageRow: number,
    difficulties: number
}
