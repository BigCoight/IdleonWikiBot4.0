import { GameText } from './gameText';

export interface CompassUpgradeModel {
    name: GameText,
    baseCost: number,
    costScaling: number,
    dustType: number,
    maxLevel: number,
    bonusValue: number,
    x1: number,
    x2: number,
    x3: number,
    x4: number,
    x5: number,
    description: GameText,
    group?: string
}
