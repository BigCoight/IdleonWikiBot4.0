import { GameText } from './gameText';

export interface GambitBonusModel {
    index: number,
    value: number,
    growsWithPoints: boolean,
    note?: string,
    description: GameText,
    choosable?: boolean
}
