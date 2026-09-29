import { GameText } from './gameText';

export interface ArmoryUpgradeModel {
    name: GameText,
    baseCost: number,
    costScaling: number,
    maxLevel: number,
    value: number,
    unlockRequirement: number,
    description: GameText,
    hasTooltip?: boolean,
    costType: number,
    filler1: number,
    filler2: number,
    shelf?: number,
    shelfCostType?: number,
    shelfRequires?: number
}
