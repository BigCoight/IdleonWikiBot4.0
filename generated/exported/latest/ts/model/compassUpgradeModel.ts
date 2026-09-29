import { GameText } from './gameText';

export interface CompassUpgradeModel {
    name: GameText,
    baseCost: number,
    costScaling: number,
    dustType: number,
    maxLevel: number,
    bonusValue: number,
    unreadColumn6: number,
    mapX: number,
    mapY: number,
    circleShaped: number,
    path: number,
    description: GameText,
    group?: string
}
