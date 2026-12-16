import { GameText } from './gameText';

export interface CompanionModel {
    id: string,
    desc: GameText,
    bonus: number,
    spriteOffsetY: number,
    largeSpriteOffsetY: number,
    spriteOffsetX: number,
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
    released?: boolean,
    displayName?: string
}
