import { GameText } from './gameText';

export interface GrimoireUpgradeModel {
    name: GameText,
    baseCost: number,
    costScaling: number,
    maxLevel: number,
    value: number,
    unlockRequirement: number,
    description: GameText,
    hasTooltip?: boolean,
    x1: number,
    x2: number,
    x3: number
}
