import { GameText } from './gameText';

export interface DreamUpgradeModel {
    name: GameText,
    upgrade: GameText,
    x1: number,
    x2?: number
}
