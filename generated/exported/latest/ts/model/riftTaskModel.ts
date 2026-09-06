import { GameText } from './gameText';

export interface RiftTaskModel {
    id: number,
    description: GameText,
    requirement: number,
    levels: number[]
}
