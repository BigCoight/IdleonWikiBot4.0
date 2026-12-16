import { ClassDropModel } from './classDropModel';
import { DropEntryModel } from './dropEntryModel';
import { EnemyCardModel } from './enemyCardModel';

export interface EnemyEntryModel {
    id: string,
    skill: string,
    category?: string,
    speed: number,
    respawn: number,
    attack?: number,
    health: number,
    defence?: number,
    exp?: number,
    accuracy?: number[],
    defence0?: number,
    scaled?: string,
    coins?: number,
    weakness?: string,
    card?: EnemyCardModel,
    drops: DropEntryModel[],
    classDrops: ClassDropModel[]
}
