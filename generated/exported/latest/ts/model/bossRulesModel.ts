import { BossFightModel } from './bossFightModel';
import { BossKillModel } from './bossKillModel';
import { EmperorHitModel } from './emperorHitModel';
import { MinionHealModel } from './minionHealModel';
import { WorldBossSpawnModel } from './worldBossSpawnModel';

export interface BossRulesModel {
    fights: BossFightModel[],
    emperorHit: EmperorHitModel,
    minionHeal: MinionHealModel,
    roundEndsOnMap: number,
    kills: BossKillModel[],
    spawns: WorldBossSpawnModel[]
}
