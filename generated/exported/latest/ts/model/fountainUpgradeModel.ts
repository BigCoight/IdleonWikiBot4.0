import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface FountainUpgradeModel {
    bonusCurve?: LevelCurveModel,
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
