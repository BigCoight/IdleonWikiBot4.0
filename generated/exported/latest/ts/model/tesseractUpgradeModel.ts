import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface TesseractUpgradeModel {
    bonusCurve?: LevelCurveModel,
    name: GameText,
    baseCost: number,
    costScaling: number,
    maxLevel: number,
    value: number,
    unlockRequirement: number,
    description: GameText,
    hasTooltip?: boolean,
    costType: number,
    filler1: number,
    filler2: number
}
