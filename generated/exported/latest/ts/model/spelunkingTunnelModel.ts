import { GameText } from './gameText';

export interface SpelunkingTunnelModel {
    index: number,
    name: GameText,
    bossDepth: number,
    loreBonus?: GameText,
    discoveries?: string[]
}
