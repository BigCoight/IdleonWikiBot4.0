import { GameText } from './gameText';

export interface StarChartConstellationModel {
    name: string,
    mapIndex: number,
    x: number,
    y: number,
    requirementMin: number,
    requirementMax: number,
    playersRequired: number,
    starChartPoints: number,
    requirement: GameText,
    kind: number
}
