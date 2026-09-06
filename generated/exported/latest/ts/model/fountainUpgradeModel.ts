import { GameText } from './gameText';

export interface FountainUpgradeModel {
    group: number,
    index: number,
    name: GameText,
    unlockedBy: number,
    x1: string,
    currency: number,
    baseCost: number,
    costMultiplier: number,
    bonusPerLevel: number,
    description: GameText
}
