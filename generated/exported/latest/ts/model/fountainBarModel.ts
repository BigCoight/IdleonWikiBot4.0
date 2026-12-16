import { GameText } from './gameText';
import { StatBonusGrantModel } from './statBonusGrantModel';

export interface FountainBarModel {
    bar: number,
    water: number,
    index: number,
    name: GameText,
    sources?: StatBonusGrantModel[]
}
