import { GameText } from './gameText';

export interface HoleBuildingModel {
    name: GameText,
    frame: number,
    costResource: number,
    flatCost: number,
    flatCostApplies: boolean,
    description: GameText,
    position?: number
}
