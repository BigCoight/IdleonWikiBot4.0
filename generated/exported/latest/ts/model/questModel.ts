import { ComponentModel } from './componentModel';
import { CustomRequirementModel } from './customRequirementModel';
import { GameText } from './gameText';

export interface QuestModel {
    index: number,
    internalName: string,
    name?: GameText,
    difficulty?: number,
    text?: GameText,
    consumeItems?: boolean,
    inventorySpacesNeeded?: number,
    noSpaceIndex?: number,
    itemRequirements?: ComponentModel[],
    customRequirements?: CustomRequirementModel[],
    rewards?: ComponentModel[],
    accountWide?: boolean,
    mainStory?: boolean
}
