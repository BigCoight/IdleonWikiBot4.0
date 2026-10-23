import { GameText } from './gameText';

export interface RiftBonusRowModel {
    index: number,
    x: number,
    y: number,
    name: GameText,
    opensAt?: number,
    description?: string
}
