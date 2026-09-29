import { GameText } from './gameText';

export interface WorshipPrayerModel {
    name: GameText,
    id: number,
    bonus: GameText,
    curse: GameText,
    baseQuantity: number,
    curseQuantityPerLevel: number,
    soul: string,
    costMult: number,
    unlockZone: string,
    unlockWave: number,
    maxLevel: number
}
