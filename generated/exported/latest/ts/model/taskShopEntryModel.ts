import { GameText } from './gameText';

export interface TaskShopEntryModel {
    description1: GameText,
    description2: GameText,
    requiresTask: number,
    requiredTask: number,
    requiredTaskCount: number,
    maxLevel: number,
    cost: GameText,
    levelText: GameText,
    reward: string,
    bonusPerLevel: number,
    shop?: number,
    monsters?: string[],
    recipes?: string[]
}
