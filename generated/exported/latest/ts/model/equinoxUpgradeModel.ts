import { GameText } from './gameText';

export interface EquinoxUpgradeModel {
    name: GameText,
    upgrade: GameText,
    maxLevel: number,
    bonusPerLevel?: number,
    maxClouds?: number[][],
    maxWinBonus?: number,
    maxSuperBit?: number[]
}
