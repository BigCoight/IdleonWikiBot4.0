import { GameText } from './gameText';

export interface BellMethodModel {
    index: number,
    description: GameText,
    baseCost: number,
    buildingMultiplier: number
}
