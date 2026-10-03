import { GameText } from './gameText';

export interface TaskModel {
    name: GameText,
    description: GameText,
    levelText: GameText,
    pointsBase: number,
    secondLine: GameText,
    thresholds?: number[],
    group?: number,
    targets?: string[]
}
