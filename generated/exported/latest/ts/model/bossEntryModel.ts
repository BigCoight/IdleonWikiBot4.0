import { BossDifficultyModel } from './bossDifficultyModel';
import { BossHitModel } from './bossHitModel';
import { KeyItemModel } from './keyItemModel';

export interface BossEntryModel {
    boss: string,
    area?: string,
    world?: string,
    keyItem?: KeyItemModel,
    rolls?: number,
    hit?: BossHitModel,
    difficulties: BossDifficultyModel[]
}
