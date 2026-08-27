import { BossAttackModel } from './bossAttackModel';

export interface BossDetailsModel {
    internalName: string,
    health: number,
    defence: number,
    exp: number,
    keys: number,
    attacks?: BossAttackModel[],
    displayName?: string
}
