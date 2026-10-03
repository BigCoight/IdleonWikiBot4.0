import { ComponentModel } from './componentModel';
import { GameText } from './gameText';

export interface ConstructionBuildingModel {
    name: GameText,
    description: GameText,
    bonus: GameText,
    levelUpReq?: ComponentModel[],
    maxLevel: number,
    costIncrement: number,
    bonusIncrement?: number[],
    misc: number,
    buildRequirementBase?: number,
    unbuiltDescription?: string
}
