import { TerritoryEnemyModel } from './territoryEnemyModel';

export interface TerritoryFightModel {
    image: string,
    trekReq: number,
    fightPower: number,
    enemyAttack: number,
    battleName: string,
    enemies?: TerritoryEnemyModel[]
}
