import { GameText } from './gameText';

export interface JadeEmporiumUpgradeRowModel {
    name: GameText,
    cost: number,
    costMultiplier: number,
    imageId: number,
    bonus: GameText,
    position?: number,
    price?: number
}
