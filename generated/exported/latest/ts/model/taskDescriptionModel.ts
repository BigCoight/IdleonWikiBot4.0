import { GameText } from './gameText';

export interface TaskDescriptionModel {
    name: GameText,
    description: GameText,
    x1: GameText,
    x2: number,
    secondLine: GameText,
    thresholds?: number[],
    group?: number
}
