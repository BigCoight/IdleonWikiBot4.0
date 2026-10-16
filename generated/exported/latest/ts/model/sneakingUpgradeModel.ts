import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface SneakingUpgradeModel {
    bonusCurve?: LevelCurveModel,
    screenX: number,
    screenY: number,
    width: number,
    height: number,
    name: GameText,
    bonusPerLevel?: number,
    bonus: GameText,
    costBase: number,
    costExponent: number,
    unlockId: number,
    iconX: number,
    iconY: number,
    coralLevelRequired?: number,
    position?: number,
    needs?: string,
    masteryRank?: number
}
