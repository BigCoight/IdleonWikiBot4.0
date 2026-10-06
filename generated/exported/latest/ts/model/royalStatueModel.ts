import { GameText } from './gameText';
import { LevelCurveModel } from './levelCurveModel';

export interface RoyalStatueModel {
    bonusCurve?: LevelCurveModel,
    index: number,
    description: GameText,
    baseBonus: number,
    bonusPerLevel: number,
    placeholder?: boolean,
    name?: string,
    restoreItem: string,
    restoreChance: number,
    enchantItem: string,
    enchantChance: number,
    enchantRule: string,
    itemsPerTry: number
}
