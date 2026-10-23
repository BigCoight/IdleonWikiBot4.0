import { BoostCogAreaModel } from './boostCogAreaModel';
import { BoostCogStatModel } from './boostCogStatModel';

export interface CogTierRowModel {
    tier: number,
    name: string,
    boostChance: number,
    areas: BoostCogAreaModel[],
    stats: BoostCogStatModel[],
    fromLevel?: number,
    most?: number
}
