import { DialogueLineModel } from './dialogueLineModel';
import { NpcHeadModel } from './npcHeadModel';
import { QuestModel } from './questModel';

export interface NpcModel {
    internalName: string,
    name: string,
    head?: NpcHeadModel,
    dialogue?: DialogueLineModel[],
    quests?: QuestModel[]
}
