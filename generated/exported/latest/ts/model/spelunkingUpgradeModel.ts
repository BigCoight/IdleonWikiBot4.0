import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface SpelunkingUpgradeModel {
    bonusCurve?: LevelCurveModel,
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
