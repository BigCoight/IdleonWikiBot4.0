import { ComponentModel } from './componentModel';
import { GameText } from './gameText';
import { NpcCustomRequirementModel } from './npcCustomRequirementModel';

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
    levelRequirement?: number,
    levelType?: number,
    customRequirements?: NpcCustomRequirementModel[],
    rewards?: ComponentModel[],
    accountWide?: boolean,
    mainStory?: boolean
}
