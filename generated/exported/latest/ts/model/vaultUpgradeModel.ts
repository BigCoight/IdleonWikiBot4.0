import { GameText } from './gameText';

export interface VaultUpgradeModel {
    name: GameText,
    baseCost: number,
    costScaling: number,
    x1: number,
    maxLevel: number,
    value: number,
    unlockRequirement: number,
    x2: number,
    x3: number,
    description: GameText,
    hasTooltip?: boolean,
    description2: GameText
}
