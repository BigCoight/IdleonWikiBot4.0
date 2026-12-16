import { GameText } from './gameText';

export interface OrbletOfferModel {
    index: number,
    position: number,
    name: GameText,
    kind: string,
    description: GameText,
    bonusPerLevel: number,
    maxLevel?: number,
    levels: number,
    price?: number,
    shownPrice?: number,
    offer?: string,
    glorified?: string,
    noOutpost?: string
}
