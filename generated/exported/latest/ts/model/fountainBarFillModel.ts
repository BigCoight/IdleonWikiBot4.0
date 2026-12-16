import { GameText } from './gameText';
import { StatBonusGrantModel } from './statBonusGrantModel';

export interface FountainBarFillModel {
    bar: number,
    water: number,
    index: number,
    name: GameText,
    sources?: StatBonusGrantModel[],
    needs?: number,
    perSecond?: number
}
