import { ComponentModel } from './componentModel';
import { GameText } from './gameText';

export interface BuildingModel {
    name: GameText,
    description: GameText,
    bonus: GameText,
    levelUpReq?: ComponentModel[],
    maxLevel: number,
    costIncrement: number,
    bonusIncrement?: number[],
    misc: number
}
