import { GameText } from './gameText';

export interface SpelunkingUpgradeModel {
    name: GameText,
    costBase: number,
    costIncrement: number,
    maxLevel: number,
    bonusPerLevel: number,
    x1: number,
    requiredUpgrades: number,
    column: number,
    x2: number,
    x3: number,
    dash1: GameText,
    dash2: GameText,
    description: GameText,
    dash3: GameText
}
