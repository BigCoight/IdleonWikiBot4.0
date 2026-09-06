import { GameText } from './gameText';

export interface ConstellationModel {
    name: string,
    mapIndex: number,
    x1: number,
    x: number,
    y: number,
    x2: number,
    x3: number,
    starChartPoints: number,
    requirement: GameText,
    kind: number
}
