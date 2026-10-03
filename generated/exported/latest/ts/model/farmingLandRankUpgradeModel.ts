import { GameText } from './gameText';

export interface FarmingLandRankUpgradeModel {
    index: number,
    name: GameText,
    description: GameText,
    value: number,
    rankRequired: number,
    curveMost?: number,
    curveHalf?: number
}
