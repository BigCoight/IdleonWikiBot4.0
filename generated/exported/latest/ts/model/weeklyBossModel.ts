import { GameText } from './gameText';

export interface WeeklyBossModel {
    name: GameText,
    taskIndices?: number[],
    health: number,
    healthMultiplier: number,
    x: number,
    y: number,
    xOffset: number
}
