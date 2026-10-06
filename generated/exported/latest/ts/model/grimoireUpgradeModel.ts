import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface GrimoireUpgradeModel {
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
    unreadColumn7: number,
    unreadColumn8: number
}
