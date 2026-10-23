import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface ClamworksUpgradeRowModel {
    index: number,
    name?: string,
    description: GameText,
    bonusPerLevel: number,
    costGrowth: number,
    curve?: LevelCurveModel,
    shows?: string,
    formula?: string
}
