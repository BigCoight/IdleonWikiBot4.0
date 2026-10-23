import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface LegendTalentModel {
    bonusCurve?: LevelCurveModel,
    name: GameText,
    maxLevel: number,
    bonusValue?: number,
    unreadColumn3: GameText,
    bonus: GameText,
    description: GameText,
    position?: number,
    menagerieUnlock?: number,
    dollarCurve?: LevelCurveModel
}
