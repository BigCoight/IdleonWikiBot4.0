import { GameText } from './gameText';

export interface ResourceFundBonusLineModel {
    fund: number,
    line: number,
    text: GameText,
    skill?: string
}
