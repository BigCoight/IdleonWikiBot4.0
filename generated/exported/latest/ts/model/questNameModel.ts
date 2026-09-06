import { GameText } from './gameText';

export interface QuestNameModel {
    npc: string,
    dialogueIndex: number,
    internalName?: string,
    reclaimable?: boolean,
    name: GameText,
    difficulty: number
}
