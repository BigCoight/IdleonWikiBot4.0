import { GameText } from './gameText';

export interface HarpStringModel {
    index: number,
    strumEffect: GameText,
    levelBonus: GameText,
    levelBonusPerLevel: number
}
