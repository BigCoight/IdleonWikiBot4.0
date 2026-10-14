import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface DungeonItemModel {
    bonusCurve?: LevelCurveModel,
    name: GameText,
    bonus: string,
    increment: number,
    rarity: string,
    description: GameText,
    levelText: GameText,
    baseValue: number,
    maxLevel: number,
    unlockAchievement?: string,
    unlockWorld?: string
}
