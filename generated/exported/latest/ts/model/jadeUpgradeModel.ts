import { GameText } from './gameText';

export interface JadeUpgradeModel {
    name: GameText,
    cost: number,
    costMultiplier: number,
    imageId: number,
    bonus: GameText
}
