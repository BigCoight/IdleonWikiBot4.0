import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface ArmoryUpgradeModel {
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
    filler2: number,
    dollarCurve?: LevelCurveModel,
    shelf?: number,
    shelfCostType?: number,
    shelfRequires?: number,
    read?: boolean,
    shopRead?: number
}
