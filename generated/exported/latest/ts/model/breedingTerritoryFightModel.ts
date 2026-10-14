import { BreedingTerritoryEnemyModel } from './breedingTerritoryEnemyModel';
import { GameText } from './gameText';

export interface BreedingTerritoryFightModel {
    image: string,
    trekReq: number,
    fightPower: number,
    enemyAttack: number,
    battleName: GameText,
    enemies?: BreedingTerritoryEnemyModel[],
    placeholder?: boolean
}
