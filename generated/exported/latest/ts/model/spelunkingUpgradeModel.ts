import { GameText } from './gameText';

export interface SpelunkingUpgradeModel {
    name: GameText,
    costBase: number,
    costIncrement: number,
    maxLevel: number,
    bonusPerLevel: number,
    unreadColumn5: number,
    unlockedBy: number,
    column: number,
    tier: number,
    maxLevelUnrounded: number,
    dash1: GameText,
    dash2: GameText,
    description: GameText,
    dash3: GameText
}
