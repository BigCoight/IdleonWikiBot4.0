import { BreedingTerritoryEnemyModel } from './breedingTerritoryEnemyModel';

export interface BreedingInfiniteTerritoryModel {
    enemies?: BreedingTerritoryEnemyModel[],
    unreadColumn20: number,
    hpByCycle?: number[]
}
