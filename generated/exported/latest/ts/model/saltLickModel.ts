import { GameText } from './gameText';

export interface SaltLickModel {
    item: GameText,
    desc: GameText,
    baseCost: number,
    baseBonus: number,
    maxLevel: number,
    costInc: number,
    displayName?: string
}
