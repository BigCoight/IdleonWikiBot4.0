import { GameText } from './gameText';

export interface BreedingUpgradeModel {
    upgradeName: GameText,
    filler: GameText,
    material: GameText,
    cost?: number,
    baseMatCost: number,
    costMatScale: number,
    baseCost: number,
    costScale: number,
    maxLevel: number,
    description: GameText,
    boostEffect: GameText,
    bonusQty: number
}
