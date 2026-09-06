import { GameText } from './gameText';
import { TerritoryEnemyModel } from './territoryEnemyModel';

export interface TerritoryFightModel {
    image: string,
    trekReq: number,
    fightPower: number,
    enemyAttack: number,
    battleName: GameText,
    enemies?: TerritoryEnemyModel[]
}
