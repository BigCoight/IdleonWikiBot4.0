import { GameText } from './gameText';

export interface MonumentUnlockModel {
    monument: number,
    monumentName?: string,
    position: number,
    hoursRequired?: number,
    description: GameText
}
