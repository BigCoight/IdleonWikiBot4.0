import { GameText } from './gameText';
import { RulePriceModel } from './rulePriceModel';

export interface StudyRowModel {
    index: number,
    cavern: GameText,
    description?: string,
    bonusPerLevel?: number,
    bonus?: RulePriceModel
}
