import { GameText } from './gameText';

export interface ShrineModel {
    name: GameText,
    desc: GameText,
    baseBonus: number,
    increment: number,
    misc: number
}
