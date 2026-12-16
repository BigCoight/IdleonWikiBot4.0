import { DartsStreakModel } from './dartsStreakModel';

export interface DartsPlayModel {
    every: number,
    newWindChance: number,
    streaks: DartsStreakModel[]
}
