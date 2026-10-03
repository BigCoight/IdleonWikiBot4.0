import { BoostCogAreaModel } from './boostCogAreaModel';
import { BoostCogStatModel } from './boostCogStatModel';

export interface BoostCogTierModel {
    tier: number,
    name: string,
    boostChance: number,
    areas: BoostCogAreaModel[],
    stats: BoostCogStatModel[]
}
