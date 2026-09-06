import { GameText } from './gameText';

export interface SpelunkingDiscoveryModel {
    tunnel: number,
    name: GameText,
    chance: number,
    x1: number,
    value: number,
    x2: number,
    x3: number,
    x4: number,
    x5?: number
}
