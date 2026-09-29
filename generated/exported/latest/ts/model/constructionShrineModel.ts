import { GameText } from './gameText';

export interface ConstructionShrineModel {
    name: GameText,
    desc: GameText,
    baseBonus: number,
    increment: number,
    misc: number
}
