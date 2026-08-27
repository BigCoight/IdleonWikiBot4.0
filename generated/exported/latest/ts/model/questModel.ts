import { ComponentModel } from './componentModel';
import { CustomRequirementModel } from './customRequirementModel';

export interface QuestModel {
    index: number,
    internalName: string,
    name?: string,
    difficulty?: number,
    text?: string,
    consumeItems?: boolean,
    inventorySpacesNeeded?: number,
    noSpaceIndex?: number,
    itemRequirements?: ComponentModel[],
    customRequirements?: CustomRequirementModel[],
    rewards?: ComponentModel[]
}
