import { GameText } from './gameText';

export interface DungeonItemModel {
    name: GameText,
    bonus: string,
    increment: number,
    rarity: string,
    description: GameText,
    levelText: GameText,
    baseValue: number,
    maxLevel: number,
    unlockAchievement?: string
}
