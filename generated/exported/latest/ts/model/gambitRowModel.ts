import { GameText } from './gameText';
import { RulePriceModel } from './rulePriceModel';

export interface GambitRowModel {
    index: number,
    value: number,
    growsWithPoints: boolean,
    note?: string,
    description: GameText,
    choosable?: boolean,
    points?: number,
    atPoints?: RulePriceModel
}
