import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface ResearchGridBonusModel {
    bonusCurve?: LevelCurveModel,
    square: number,
    name: GameText,
    maxLevel: number,
    bonusPerLevel: number,
    unreadColumn3: number,
    unreadColumn4: number,
    bonus: GameText
}
