import { GameText } from './gameText';

export interface LegendTalentModel {
    name: GameText,
    maxLevel: number,
    bonusValue?: number,
    unreadColumn3: GameText,
    bonus: GameText,
    description: GameText,
    position?: number
}
