import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface WorshipPrayerModel {
    bonusCurve?: LevelCurveModel,
    name: GameText,
    id: number,
    bonus: GameText,
    curse: GameText,
    baseQuantity: number,
    curseQuantityPerLevel: number,
    soul: string,
    costMult: number,
    unlockZone: string,
    unlockWave: number,
    maxLevel: number,
    curseCurve?: LevelCurveModel
}
