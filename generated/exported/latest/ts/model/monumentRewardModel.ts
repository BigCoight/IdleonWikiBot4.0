import { GameText } from './gameText';

export interface MonumentRewardModel {
    monument: number,
    monumentName?: string,
    position: number,
    description: GameText,
    value: number
}
