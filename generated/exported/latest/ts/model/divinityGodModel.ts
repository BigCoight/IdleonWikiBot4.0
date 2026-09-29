import { GameText } from './gameText';

export interface DivinityGodModel {
    name: GameText,
    majorBonus: GameText,
    passiveBonus: GameText,
    passiveMax: number,
    blessingBaseCost: number,
    blessingIncrement: number,
    blessingBonus: GameText,
    preUnlockMessage: GameText,
    x: number,
    y: number,
    linkX: number,
    linkY: number,
    hueAdjust: number,
    bonusIndex: number,
    blessingPerLevel: number
}
