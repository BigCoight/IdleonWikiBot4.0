import { GameText } from './gameText';

export interface MonsterModel {
    internalName: string,
    name: GameText,
    afkType: string,
    monsterFace: number,
    monsterOffsetX: number,
    monsterOffsetY: number,
    heightOfMonster: number,
    monsterMoving: number,
    movingFrame: number,
    deathFrame: number,
    respawnTime: number,
    monsterHpTotal: number,
    type: string,
    specialType: string,
    expGiven: number,
    expType: number,
    defence: number,
    moveSpeed: number,
    damages?: number[],
    bossHpBar?: boolean,
    registeredBy?: string
}
