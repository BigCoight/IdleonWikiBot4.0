import { CardPullModel } from './cardPullModel';
import { PlayerStateChanceModel } from './playerStateChanceModel';

export interface CardPackOddsModel {
    item: string,
    category: string,
    chance: number,
    pulls: CardPullModel[],
    playerStates?: PlayerStateChanceModel[],
    pack: string,
    roll: number,
    passes: number[],
    borders: number[],
    readsCards?: string[],
    readsSlots?: number[]
}
