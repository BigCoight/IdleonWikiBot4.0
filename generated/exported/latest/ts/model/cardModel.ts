import { GameText } from './gameText';

export interface CardModel {
    monster: string,
    id: string,
    tierRequirement: number,
    effect: GameText,
    bonus: number,
    displayName?: string,
    category?: string,
    order?: number
}
