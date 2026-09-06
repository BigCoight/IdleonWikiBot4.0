import { GameText } from './gameText';

export interface PrayerModel {
    name: GameText,
    id: number,
    bonus: GameText,
    curse: GameText,
    x1: number,
    x2: number,
    soul: string,
    costMult: number,
    unlockZone: string,
    unlockWave: number,
    maxLevel: number
}
