import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface ClamworksScurgeUpgradeRowModel {
    index: number,
    name?: string,
    description: GameText,
    bonusPerLevel: number,
    cost: number,
    levelRequired: number,
    curve?: LevelCurveModel,
    shows?: string,
    formula?: string
}
