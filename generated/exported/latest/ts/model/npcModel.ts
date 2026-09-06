import { DialogueLineModel } from './dialogueLineModel';
import { NpcHeadModel } from './npcHeadModel';
import { NpcPlaceModel } from './npcPlaceModel';
import { QuestModel } from './questModel';

export interface NpcModel {
    internalName: string,
    name: string,
    head?: NpcHeadModel,
    dialogue?: DialogueLineModel[],
    quests?: QuestModel[],
    derivedMaps?: NpcPlaceModel[]
}
