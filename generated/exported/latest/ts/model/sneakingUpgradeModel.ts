import { GameText } from './gameText';

export interface SneakingUpgradeModel {
    screenX: number,
    screenY: number,
    width: number,
    height: number,
    name: GameText,
    bonusPerLevel?: number,
    bonus: GameText,
    costBase: number,
    costExponent: number,
    unlockId: number,
    iconX: number,
    iconY: number,
    coralLevelRequired?: number
}
