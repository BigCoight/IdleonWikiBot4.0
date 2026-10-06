import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface DancingCoralUpgradeModel {
    bonusCurve?: LevelCurveModel,
    index: number,
    cost: number,
    bonus: GameText,
    bonusPerLevel: number,
    shrine: GameText
}
