import { GameText } from './gameText';
import { RulePriceModel } from './rulePriceModel';

export interface LampRowModel {
    index: number,
    name: GameText,
    baseCost: number,
    costIncrement: number,
    unreadColumn3: number,
    desc: GameText,
    bonuses?: RulePriceModel[]
}
