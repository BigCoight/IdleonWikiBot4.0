import { EventMinigamePrizeItemModel } from './eventMinigamePrizeItemModel';

export interface EventMinigamePrizeModel {
    index: number,
    minigame?: number,
    live: boolean,
    method: string,
    trigger?: string,
    tier: number,
    test?: string,
    row?: number,
    accountSlots?: Record<string, number>,
    items?: EventMinigamePrizeItemModel[],
    ribbons?: number[],
    computed?: string[],
    chanceShown?: string,
    chance?: number
}
