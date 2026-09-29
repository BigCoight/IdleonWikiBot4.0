import { GameText } from './gameText';

export interface JusticeCaseModel {
    index: number,
    npcIndex: number,
    npc?: string,
    text: GameText,
    approveEffects: string,
    rejectEffects: string,
    scaledCurrencies: string,
    approveCheck: string
}
