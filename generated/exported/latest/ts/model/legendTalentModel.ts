import { GameText } from './gameText';

export interface LegendTalentModel {
    name: GameText,
    maxLevel: number,
    bonusValue?: number,
    x3: GameText,
    bonus: GameText,
    description: GameText
}
