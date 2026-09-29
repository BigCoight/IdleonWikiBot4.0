import { GameText } from './gameText';

export interface SummoningBattleModel {
    index: number,
    enemyId: string,
    pictureXOffset: number,
    pictureYOffset: number,
    name: GameText,
    winBonus: number,
    winBonusValue: number,
    difficulty?: number
}
