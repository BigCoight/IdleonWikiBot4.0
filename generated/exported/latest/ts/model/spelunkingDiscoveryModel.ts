import { GameText } from './gameText';

export interface SpelunkingDiscoveryModel {
    tunnel: number,
    name: GameText,
    powBase: number,
    health: number,
    amberMultiplier: number,
    infinitePowScaling: number,
    powMulti: number,
    minimumDepth: number,
    tunnelPowFactor?: number
}
