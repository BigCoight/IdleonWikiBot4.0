import { GameText } from './gameText';

export interface JusticeCaseModel {
    index: number,
    npcIndex: number,
    text: GameText,
    approveEffects: string,
    rejectEffects: string,
    scaledCurrencies: string,
    approveCheck: string
}
