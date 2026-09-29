import { GameText } from './gameText';

export interface JadeEmporiumUpgradeModel {
    name: GameText,
    cost: number,
    costMultiplier: number,
    imageId: number,
    bonus: GameText
}
