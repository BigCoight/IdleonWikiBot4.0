import { ScalingModel } from './scalingModel';

export interface GuildBonusListingModel {
    name: string,
    text: string,
    maxLevel: number,
    needs?: string,
    needsLevel: number,
    gpBaseCost: number,
    gpIncrease: number,
    requiredLevel?: number,
    scaling: ScalingModel,
    continued?: string,
    inverseOf?: number,
    membersFrom?: number
}
