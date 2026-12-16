import { BossAttackModel } from './bossAttackModel';
import { BossCardModel } from './bossCardModel';

export interface BossDifficultyModel {
    id: string,
    healthTimes?: number,
    keys?: number,
    attacks: BossAttackModel[],
    card?: BossCardModel
}
