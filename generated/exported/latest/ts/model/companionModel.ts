import { GameText } from './gameText';

export interface CompanionModel {
    id: string,
    desc: GameText,
    bonus: number,
    x1: number,
    x2: number,
    x3: number,
    recycleCrystals: number,
    tournamentPower: number,
    upgradeCost?: number,
    tournamentPowerPlus?: number,
    desc2?: string,
    bonus2?: number,
    order?: number,
    pool?: number,
    group?: string,
    band?: number,
    bundle?: string,
    chances?: number[],
    displayName?: string
}
