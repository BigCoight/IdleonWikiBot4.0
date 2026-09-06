import { GameText } from './gameText';

export interface BubbaUpgradeModel {
    name: GameText,
    x0: number,
    costExponent: number,
    bonus: number,
    maxLevel: number,
    x2: number,
    x3: number,
    description: GameText
}
