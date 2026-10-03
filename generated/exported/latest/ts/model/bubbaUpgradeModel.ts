import { GameText } from './gameText';

export interface BubbaUpgradeModel {
    name: GameText,
    costMultiplier: number,
    costExponent: number,
    bonus: number,
    maxLevel: number,
    unreadColumn5: number,
    unreadColumn6: number,
    description: GameText,
    discount?: boolean
}
