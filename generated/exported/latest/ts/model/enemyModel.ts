import { BossDetailsModel } from './bossDetailsModel';
import { EnemyNavModel } from './enemyNavModel';
import { EnemyTableModel } from './enemyTableModel';
import { MapDataModel } from './mapDataModel';
import { MonsterModel } from './monsterModel';

export interface EnemyModel {
    internalName: string,
    displayName?: string,
    details?: MonsterModel,
    drops?: EnemyTableModel,
    mapData?: MapDataModel,
    navigation?: EnemyNavModel,
    boss?: BossDetailsModel
}
