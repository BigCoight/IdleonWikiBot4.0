import { GameText } from './gameText';

export interface FountainUpgradeModel {
    group: number,
    index: number,
    canMarbleize?: boolean,
    name: GameText,
    unlockedBy: number,
    position: string,
    currency: number,
    baseCost: number,
    costMultiplier: number,
    bonusPerLevel: number,
    description: GameText
}
