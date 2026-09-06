import { GameText } from './gameText';

export interface SushiStationUpgradeModel {
    name: GameText,
    maxLevel: number,
    costExponent: number,
    bonusPerLevel: number,
    costMultiplier: number,
    description: GameText,
    displayOrder?: number
}
