import { GameText } from './gameText';

export interface HoleBuildingModel {
    name: GameText,
    x1: number,
    x2: number,
    maxLevel: number,
    x3?: number,
    description: GameText,
    displayOrder?: number
}
