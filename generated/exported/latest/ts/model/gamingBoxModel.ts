import { GameText } from './gameText';

export interface GamingBoxModel {
    name: GameText,
    costA: number,
    costB: number,
    drawX: number,
    drawY: number,
    clickWidth: number,
    clickHeight: number,
    clipboardWidth: number,
    clipboardHeight: number,
    desc: GameText,
    itemX: number,
    itemY: number,
    backgroundX: number,
    backgroundY: number
}
